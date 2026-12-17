import io
import random
from math import exp, isclose
from pathlib import Path

import pytest
import yaml
from PIL import Image, ImageDraw

from core import ad_radar, ad_test, bandit, economics as eco, funnel, novelty, priorities, product_photo
from core.policy import State, evaluate

ROOT = Path(__file__).resolve().parents[1]
POLICY = yaml.safe_load((ROOT / "config/policy.yaml").read_text(encoding="utf-8"))
AUSTRIA = eco.Offer(49, 0.20, 14, payment_fixed=2.5, ad_location_fee=0.05)


# --- economics -------------------------------------------------------------
def test_austria_example_after_missing_costs():
    assert isclose(eco.contribution_before_ads(AUSTRIA), 21.31, abs_tol=0.01)
    assert isclose(eco.breakeven_cpa(AUSTRIA), 20.30, abs_tol=0.01)
    assert isclose(eco.profit_per_order(AUSTRIA, 15), 5.56, abs_tol=0.01)
    assert isclose(eco.breakeven_roas(AUSTRIA), 2.41, abs_tol=0.01)


def test_cheap_product_is_blocked():
    cheap = eco.Offer(30, 0.20, 10, payment_fixed=1.5, ad_location_fee=0.05)
    assert not eco.gate(cheap, expected_cpa=15, min_profit=0)[0]


def test_monthly_profit_matches_per_order():
    m = eco.monthly_profit(AUSTRIA, 1500, 15, 170)
    assert isclose(m["profit"], 100 * eco.profit_per_order(AUSTRIA, 15) - 170, abs_tol=0.01)
    assert isclose(m["supplier_cash"], 1400)


def test_second_item_in_cart_beats_next_order_discount():
    o = eco.Offer(49, 0.22, 14, payment_pct=0.05, refund_rate=0.03, ad_location_fee=0.03)
    same_cart = eco.extra_item_contribution(o, discount=0.30, extra_cost=9)
    next_order = eco.extra_item_contribution(o, discount=0.20, extra_cost=14)
    assert isclose(same_cart, 15.87, abs_tol=0.01)
    assert isclose(next_order, 14.42, abs_tol=0.02)
    # 25% take the second item now, 8% come back later
    assert 0.25 * same_cart > 3 * 0.08 * next_order


def test_refill_pack_needs_a_29_euro_list_price():
    low, ok = (eco.Offer(p, 0.22, 10, payment_pct=0.05, refund_rate=0.03) for p in (20, 29.5))
    floor = POLICY["economics"]["min_contribution_of_discounted_item"]
    assert eco.extra_item_contribution(low, 0.15, 10) < floor
    assert eco.extra_item_contribution(ok, 0.15, 10) >= floor


# --- paid test verdicts ----------------------------------------------------
def test_old_rule_killed_good_products():
    assert isclose(exp(-14 / 15), 0.39, abs_tol=0.005)


def test_zero_sales_waits_for_twice_breakeven():
    assert ad_test.verdict(30, 0, 20)[0] == "keep"
    assert ad_test.verdict(40, 0, 20)[0] == "stop"


def test_scale_needs_volume_and_margin():
    assert ad_test.verdict(60, 5, 20)[0] == "keep"
    assert ad_test.verdict(130, 12, 20)[0] == "propose_scale"
    assert ad_test.verdict(200, 4, 20)[0] == "stop"


def test_losing_offer_never_tested():
    assert ad_test.verdict(0, 0, -3)[0] == "stop"


# --- novelty ---------------------------------------------------------------
def genome(i, **kw):
    g = {"id": i, "hook": f"h{i}", "format": f"f{i}", "law": f"l{i}", "setting": f"s{i}",
         "emotion": f"e{i}", "proof": f"p{i}", "language": "de", "script": f"eins {i} zwei {i} drei {i}"}
    return {**g, **kw}


def test_novelty_accepts_fresh_and_rejects_twin():
    past = [genome(i) for i in range(5)]
    assert novelty.check(genome(99), past)[0]
    assert not novelty.check({**past[-1], "id": "copy"}, past)[0]


def test_same_hook_and_format_with_new_props_is_still_too_close():
    old = genome(1)
    near = genome(2, hook="h1", format="f1", law="l1")
    assert not novelty.check(near, [old])[0]


def test_repeated_script_is_caught_in_non_latin_text():
    s = "αυτό το μικρό εργαλείο έλυσε ένα πρόβλημα που είχα χρόνια στην κουζίνα"
    old = genome(1, language="el", script=s)
    assert not novelty.check(genome(2, language="el", script=s + " μου"), [old])[0]


def test_overused_hook_is_blocked():
    past = [genome(i, hook="same" if i % 3 == 0 else f"h{i}") for i in range(12)]
    ok, why = novelty.check(genome(50, hook="same"), past)
    assert not ok and any("of recent work" in w for w in why)


def test_missing_gene_is_rejected():
    assert not novelty.check({"hook": "x"}, [])[0]


# --- bandit ----------------------------------------------------------------
def test_bandit_prefers_winner_but_keeps_exploring():
    rng = random.Random(7)
    arms = list("abcde")
    stats = {"a": (18, 24), "b": (6, 24), "c": (6, 24), "d": (5, 24), "e": (1, 3)}
    picks = [bandit.choose(arms, stats, [], rng, cooldown=0)[0] for _ in range(2000)]
    assert picks.count("a") > 1000
    assert picks.count("e") > 200


def test_bandit_respects_cooldown():
    rng = random.Random(1)
    assert all(bandit.choose(["a", "b"], {}, ["a"], rng, cooldown=1)[0] == "b" for _ in range(50))


# --- policy gateway --------------------------------------------------------
FULL = {i: True for i in POLICY["sell_checklist"]}
GOOD_POST = dict(kind="publish_post", novelty_passed=True, compliance_passed=True, ai_disclosure_set=True)


def result(action, approved=False, **state):
    return evaluate(action, State(**state), POLICY, approved).result


def test_unknown_action_denied():
    assert result({"kind": "wire_money"}, approved=True) == "deny"


def test_post_needs_every_check():
    assert result(GOOD_POST, market_stage="test") == "approve"
    assert result(GOOD_POST, approved=True, market_stage="test") == "allow"
    assert result({**GOOD_POST, "novelty_passed": False}, approved=True, market_stage="test") == "deny"
    assert result(GOOD_POST, market_stage="scan") == "deny"


def test_approval_never_beats_a_cap():
    ad = {"kind": "create_ad", "daily_budget_increase": 20, "presenter": "none"}
    assert result(ad, market_stage="sell") == "approve"
    assert result(ad, approved=True, market_stage="sell") == "allow"
    assert result(ad, approved=True, market_stage="sell", ad_spend_today=45) == "deny"
    assert result({"kind": "create_ad"}, approved=True, market_stage="sell") == "deny"
    assert result(ad, approved=True, market_stage="sell", active_paid_tests=2) == "deny"


def test_selling_needs_full_checklist():
    page = {"kind": "publish_page_buy", "compliance_passed": True}
    assert result(page, approved=True, market_stage="sell") == "deny"
    assert result(page, approved=True, market_stage="sell", sell_checklist=FULL) == "allow"


def test_kill_switch_stops_spend_but_not_refunds_or_pauses():
    assert result(GOOD_POST, market_stage="test", kill_switch=True) == "deny"
    assert result({"kind": "pause_ad"}, kill_switch=True) == "allow"
    assert result({"kind": "refund", "amount": 30}, kill_switch=True) == "allow"


def test_large_or_unstated_refund_asks():
    assert result({"kind": "refund", "amount": 80}) == "approve"
    assert result({"kind": "refund"}) == "approve"


def test_supplier_claims_run_alone_but_large_ones_ask():
    assert result({"kind": "open_supplier_claim", "amount": 14}) == "allow"
    assert result({"kind": "open_supplier_claim", "amount": 14}, kill_switch=True) == "allow"
    assert result({"kind": "open_supplier_claim", "amount": 200}) == "approve"


def test_budget_step_limit():
    up = {"kind": "raise_ad_budget", "daily_budget_increase": 5, "increase_pct": 50}
    assert result(up, approved=True, market_stage="sell") == "deny"


def test_media_without_a_price_is_denied():
    assert result({"kind": "generate_media"}) == "deny"
    assert result({"kind": "generate_media", "credits": 20}) == "allow"


# --- product photos --------------------------------------------------------
def brush():
    img = Image.new("RGBA", (800, 1200), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((120, 80, 680, 1120), 80, fill=(210, 60, 50, 255))
    d.rectangle((300, 560, 500, 600), fill=(255, 255, 255, 255))
    return img


def test_real_product_survives_composition_and_jpeg():
    photo, ref = product_photo.compose(brush(), Image.new("RGB", (900, 1200), (190, 200, 205)), (200, 300, 700, 1000))
    assert product_photo.verify(photo, ref) == (True, 0.0)
    buf = io.BytesIO()
    photo.save(buf, "JPEG", quality=92, subsampling=0)
    assert product_photo.verify(Image.open(buf), ref)[0]


def test_redrawn_product_is_caught():
    photo, ref = product_photo.compose(brush(), Image.new("RGB", (900, 1200), "white"), (200, 300, 700, 1000))
    ImageDraw.Draw(photo).rectangle((400, 600, 470, 640), fill=(60, 60, 200))   # a new "logo"
    assert not product_photo.verify(photo, ref)[0]
    assert not product_photo.verify(photo.resize((450, 600)), ref)[0]


def test_small_source_photo_is_refused():
    with pytest.raises(ValueError):
        product_photo.compose(brush(), Image.new("RGB", (3000, 3000)), (0, 0, 3000, 3000))


# --- competitor ads --------------------------------------------------------
def test_radar_prefers_ads_that_lasted():
    young = {"days_active": 5, "eu_reach": 900000, "variants": 9}
    old = {"days_active": 80, "eu_reach": 200000, "variants": 4}
    assert ad_radar.score(young) == 0
    assert ad_radar.score(old) > 50
    assert ad_radar.score({**old, "eu_reach": None}) > 50


def test_remix_keeps_the_lesson_not_the_ad():
    theirs = genome(1, script="questo guanto toglie i peli dal divano in un minuto")
    copy = genome(2, hook="h1", format="f1", emotion="e1", script=theirs["script"], own_media=["a.mp4"])
    ok, why = ad_radar.remix_allowed(copy, theirs)
    assert not ok and len(why) == 2
    fresh = genome(3, hook="h1", script="il gatto sceglie la poltrona pulita", own_media=["b.mp4"])
    assert ad_radar.remix_allowed(fresh, theirs)[0]
    assert not ad_radar.remix_allowed({**fresh, "own_media": []}, theirs)[0]


# --- the marketer's plan ---------------------------------------------------
def move(name, **kw):
    return {"name": name, "channel": "email", "chance": 0.5, "low": 50, "high": 200, "cost": 10,
            "lior_minutes": 10, **kw}


def test_plan_stays_inside_time_and_money_and_keeps_a_lesson():
    moves = [move("a"), move("b"), move("c"), move("big", channel="ads", cost=900, high=9000),
             move("lesson", channel="seo", low=0, high=40, chance=0.2, learning=True),
             move("loser", channel="ads", low=0, high=10)]
    p = priorities.plan(moves, minutes=60, budget=100)
    names = [m["name"] for m in p["chosen"]]
    assert names[0] == "lesson" and len([n for n in names if n in "abc"]) == 2
    why = dict(p["dropped"])
    assert "money" in why["loser"] and "fit" in why["big"] and "channel" in why["c"]


def test_impossible_estimate_is_rejected():
    with pytest.raises(ValueError):
        priorities.cautious_gain(move("x", chance=1.4))
    with pytest.raises(ValueError):
        priorities.cautious_gain(move("x", chance=0.5, basis="guess"))


def test_funnel_ranks_leaks_by_money_not_by_people():
    counts = [("page", 1000), ("cart", 40), ("checkout", 14), ("paid", 12)]
    usual = {"cart": 0.06, "checkout": 0.6, "paid": 0.7}
    found = funnel.leaks(counts, usual, profit_per_order=10)
    assert [f["step"] for f in found] == ["cart", "checkout"]
    assert isclose(found[0]["cost"], 20 * 0.6 * 0.7 * 10)
    assert isclose(found[1]["cost"], 10 * 0.7 * 10)


def test_ab_test_size_is_realistic():
    n = funnel.visitors_needed(0.016, 0.02)
    assert 17000 < n < 18000          # a 25% lift at 1.6% conversion: far beyond a small shop
    assert funnel.visitors_needed(0.05, 0.10) < 500


# --- marketing actions -----------------------------------------------------
def test_ads_need_honest_presenters_and_passed_remixes():
    ad = {"kind": "create_ad", "daily_budget_increase": 10, "presenter": "none"}
    run = lambda **kw: result({**ad, **kw}, approved=True, market_stage="sell")
    assert run() == "allow"
    assert run(presenter="ai") == "deny"
    assert run(presenter="ai", presenter_label_set=True) == "allow"
    assert run(presenter="creator", presenter_label_set=True) == "deny"
    assert run(presenter="creator", presenter_label_set=True, rights_valid=True) == "allow"
    assert run(source_ad_id="123") == "deny"
    assert run(source_ad_id="123", remix_passed=True) == "allow"
    assert result({"kind": "create_ad", "daily_budget_increase": 10}, approved=True, market_stage="sell") == "deny"


def test_we_only_message_people_who_asked():
    ok = dict(kind="send_private_reply", person_asked=True, already_replied=False, comment_age_days=2)
    assert result(ok, approved=True) == "allow"
    for bad in ({"person_asked": False}, {"already_replied": True}, {"comment_age_days": 8}):
        assert result({**ok, **bad}, approved=True) == "deny"
    assert result({"kind": "send_private_reply"}, approved=True) == "deny"
    assert result({"kind": "send_dm", "hours_since_their_message": 30}, approved=True) == "deny"
    assert result({"kind": "send_dm", "hours_since_their_message": 3}, approved=True) == "allow"


def test_outreach_is_personal_capped_and_approved():
    ok = dict(kind="send_outreach", personal_reason="her video on shedding", previous_messages=0, opted_out=False)
    assert result(ok) == "approve"
    assert result(ok, approved=True) == "allow"
    assert result(ok, approved=True, outreach_today=5) == "deny"
    assert result({**ok, "previous_messages": 2}, approved=True) == "deny"
    assert result({**ok, "personal_reason": ""}, approved=True) == "deny"


def test_marketing_email_needs_consent():
    ok = dict(kind="send_marketing_email", all_consented=True, max_sent_this_week=0)
    assert result(ok, approved=True) == "allow"
    assert result({**ok, "all_consented": False}, approved=True) == "deny"
    assert result({**ok, "max_sent_this_week": 2}, approved=True) == "deny"


def test_photo_needs_fidelity_unless_it_shows_no_product():
    assert result({"kind": "publish_photo"}, approved=True) == "deny"
    assert result({"kind": "publish_photo", "fidelity_passed": True}, approved=True) == "allow"
    assert result({"kind": "publish_photo", "shows_product": False}, approved=True) == "allow"


# --- config and schema -----------------------------------------------------
def test_market_stages_are_valid():
    m = yaml.safe_load((ROOT / "config/markets.yaml").read_text(encoding="utf-8"))["markets"]
    assert {v["stage"] for v in m.values()} <= {"scan", "test", "sell", "paused"}
    assert len(m) == 10


def test_stores_do_not_share_a_launch_slot():
    s = yaml.safe_load((ROOT / "config/stores.yaml").read_text(encoding="utf-8"))["stores"]
    assert list(s) == ["pets", "cleaning"]
    assert sorted(v["launch_order"] for v in s.values()) == [1, 2]


def test_schema_loads_and_audit_log_is_append_only():
    import sqlite3
    db = sqlite3.connect(":memory:")
    db.executescript((ROOT / "db/schema.sql").read_text(encoding="utf-8"))
    db.execute("INSERT INTO audit(actor,event,ref) VALUES('agent','test','x')")
    for sql in ("UPDATE audit SET event='y'", "DELETE FROM audit"):
        try:
            db.execute(sql)
            raise AssertionError("audit log was changed")
        except sqlite3.IntegrityError:
            pass
    db.execute("INSERT INTO actions(idempotency_key,kind,payload_json) VALUES('k','refund','{}')")
    try:
        db.execute("INSERT INTO actions(idempotency_key,kind,payload_json) VALUES('k','refund','{}')")
        raise AssertionError("duplicate action accepted")
    except sqlite3.IntegrityError:
        pass


def test_generated_image_cannot_be_stored_as_a_product_photo():
    import sqlite3
    db = sqlite3.connect(":memory:")
    db.executescript((ROOT / "db/schema.sql").read_text(encoding="utf-8"))
    db.execute("INSERT INTO stores VALUES('pets',NULL,NULL,1)")
    db.execute("INSERT INTO products(id,store_id,name_en) VALUES(1,'pets','brush')")
    add = "INSERT INTO photos(product_id,kind,method,path) VALUES(1,?,?,'x')"
    db.execute(add, ("mood", "generated"))
    db.execute(add, ("scene", "composite"))
    with pytest.raises(sqlite3.IntegrityError):
        db.execute(add, ("packshot", "generated"))


def test_decks_are_complete_and_unique():
    for name, least in (("hooks", 24), ("formats", 18), ("laws", 36)):
        deck = yaml.safe_load((ROOT / f"creative/{name}.yaml").read_text(encoding="utf-8"))[name]
        ids = [c["id"] for c in deck]
        assert len(ids) >= least, name
        assert len(ids) == len(set(ids)), name
