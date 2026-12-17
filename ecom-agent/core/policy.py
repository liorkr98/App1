"""The action gateway's rule book. Every side effect passes through `evaluate`.

Verdicts:
  allow    run now
  approve  create a decision card and wait for Lior
  deny     never run, even when approved; a person must change policy.yaml first
"""
from dataclasses import dataclass, field


@dataclass
class State:
    kill_switch: bool = False
    market_stage: str = "scan"                # scan | test | sell | paused
    sell_checklist: dict = field(default_factory=dict)
    ad_spend_today: float = 0.0               # committed daily budgets included
    ad_spend_month: float = 0.0
    active_paid_tests: int = 0
    generation_credits_today: float = 0.0
    posts_today_on_account: int = 0
    pages_published_this_week: int = 0
    outreach_today: int = 0


@dataclass(frozen=True)
class Verdict:
    result: str
    reasons: tuple


STAGE_FOR = {"publish_page_waitlist": {"test", "sell"}, "publish_post": {"test", "sell"},
             "publish_page_buy": {"sell"}, "forward_order": {"sell"},
             "create_ad": {"test", "sell"}, "raise_ad_budget": {"test", "sell"}}


def evaluate(action: dict, state: State, policy: dict, approved: bool = False) -> Verdict:
    kind = action.get("kind", "")
    rules = policy["actions"].get(kind)
    caps = policy["caps"]
    deny, ask = [], []

    if rules is None:
        return Verdict("deny", (f"unknown action '{kind}'",))
    if state.kill_switch and not rules.get("allowed_when_stopped"):
        deny.append("kill switch is on")
    if kind in STAGE_FOR and state.market_stage not in STAGE_FOR[kind]:
        deny.append(f"market stage is '{state.market_stage}'")

    if kind in ("publish_page_buy", "forward_order"):
        open_items = [i for i in policy["sell_checklist"] if not state.sell_checklist.get(i)]
        if open_items:
            deny.append("sell checklist open: " + ", ".join(open_items))

    if kind in ("create_ad", "raise_ad_budget"):
        daily = action.get("daily_budget_increase")
        if daily is None or daily < 0:
            deny.append("daily_budget_increase is required")
        else:
            if state.ad_spend_today + daily > caps["ad_spend_per_day"]:
                deny.append("daily ad cap")
            if state.ad_spend_month + daily > caps["ad_spend_per_month"]:
                deny.append("monthly ad cap")
        if kind == "create_ad" and state.active_paid_tests >= caps["active_paid_tests"]:
            deny.append("too many paid tests at once")
        if kind == "create_ad":
            if action.get("source_ad_id") and not action.get("remix_passed"):
                deny.append("remix_passed is missing")
            if action.get("presenter", "unstated") not in ("none", "ai", "creator"):
                deny.append("presenter must be none, ai or creator")
            elif action["presenter"] != "none" and not action.get("presenter_label_set"):
                deny.append("presenter_label_set is missing")
            if action.get("presenter") == "creator" and not action.get("rights_valid"):
                deny.append("rights_valid is missing")
        if kind == "raise_ad_budget" and action.get("increase_pct", 1) > caps["budget_step_pct"]:
            deny.append("budget step too large")

    if kind == "generate_media" and (
        state.generation_credits_today + action.get("credits", float("inf"))
        > caps["generation_credits_per_day"]
    ):
        deny.append("daily generation cap")
    if kind == "publish_post":
        if state.posts_today_on_account >= caps["posts_per_account_per_day"]:
            deny.append("daily post cap")
        for check in ("novelty_passed", "compliance_passed", "ai_disclosure_set"):
            if not action.get(check):
                deny.append(f"{check} is missing")
    if kind in ("publish_page_waitlist", "publish_page_buy"):
        if state.pages_published_this_week >= caps["pages_per_week"]:
            deny.append("weekly page cap")
        if not action.get("compliance_passed"):
            deny.append("compliance_passed is missing")

    if kind == "publish_photo" and action.get("shows_product") is not False:
        if not action.get("fidelity_passed"):
            deny.append("fidelity_passed is missing")
    if kind == "send_private_reply":
        if not action.get("person_asked"):
            deny.append("the person did not ask for anything")
        if action.get("already_replied", True):
            deny.append("this comment already had its one private reply")
        if action.get("comment_age_days", float("inf")) > caps["private_reply_max_age_days"]:
            deny.append("comment is too old")
    if kind == "send_dm" and (
        action.get("hours_since_their_message", float("inf")) >= caps["dm_window_hours"]
    ):
        deny.append("outside the messaging window")
    if kind == "send_outreach":
        if state.outreach_today >= caps["outreach_per_day"]:
            deny.append("daily outreach cap")
        if not action.get("personal_reason"):
            deny.append("personal_reason is missing")
        if action.get("previous_messages", 2) > 1 or action.get("opted_out", True):
            deny.append("already contacted twice, or opted out")
    if kind == "send_marketing_email":
        if not action.get("all_consented"):
            deny.append("all_consented is missing")
        if action.get("max_sent_this_week", float("inf")) >= caps["emails_per_person_per_week"]:
            deny.append("weekly email cap")

    limit = rules.get("auto_up_to")
    if rules["mode"] == "ask":
        ask.append("this action always needs approval")
    elif limit is not None and action.get("amount", float("inf")) > limit:
        ask.append(f"amount is above the automatic limit of {limit}")

    if deny:
        return Verdict("deny", tuple(deny))
    if ask and not approved:
        return Verdict("approve", tuple(ask))
    return Verdict("allow", ())
