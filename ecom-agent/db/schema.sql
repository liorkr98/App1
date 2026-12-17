-- SQLite. One file, local. All timestamps are UTC ISO-8601 text.
PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;

CREATE TABLE settings (key TEXT PRIMARY KEY, value TEXT NOT NULL);
INSERT INTO settings VALUES ('kill_switch', 'off');

CREATE TABLE markets (
  code TEXT PRIMARY KEY, language TEXT NOT NULL, currency TEXT NOT NULL,
  stage TEXT NOT NULL CHECK (stage IN ('scan','test','sell','paused')),
  sell_checklist_json TEXT NOT NULL DEFAULT '{}'
);

CREATE TABLE stores (
  id TEXT PRIMARY KEY, brand_name TEXT, shopify_domain TEXT, launch_order INTEGER NOT NULL
);

-- Discovery --------------------------------------------------------------
CREATE TABLE products (
  id INTEGER PRIMARY KEY, store_id TEXT NOT NULL REFERENCES stores(id),
  name_en TEXT NOT NULL, category TEXT,
  status TEXT NOT NULL DEFAULT 'candidate'
    CHECK (status IN ('candidate','rejected','testing','selling','stopped')),
  reject_reason TEXT, created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
-- Every claim about a product points at evidence. No evidence, no claim.
CREATE TABLE evidence (
  id INTEGER PRIMARY KEY, product_id INTEGER NOT NULL REFERENCES products(id),
  market TEXT REFERENCES markets(code),
  kind TEXT NOT NULL,            -- demand, competitor, review_quote, supplier, price, trend
  source_url TEXT NOT NULL, value_json TEXT NOT NULL,
  trust TEXT NOT NULL CHECK (trust IN ('official','measured','third_party','guess')),
  captured_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE suppliers (
  id INTEGER PRIMARY KEY, product_id INTEGER NOT NULL REFERENCES products(id),
  name TEXT NOT NULL, ships_from TEXT, transit_days_quoted REAL, transit_days_measured REAL,
  unit_cost REAL, currency TEXT, media_rights_proof TEXT, gpsr_contact TEXT,
  claim_route TEXT, claim_window_days INTEGER, checked_at TEXT
);
CREATE TABLE offers (
  id INTEGER PRIMARY KEY, product_id INTEGER NOT NULL REFERENCES products(id),
  market TEXT NOT NULL REFERENCES markets(code), price_gross REAL NOT NULL,
  landed_cost REAL NOT NULL, contribution REAL NOT NULL, breakeven_cpa REAL NOT NULL,
  inputs_json TEXT NOT NULL, computed_at TEXT NOT NULL DEFAULT (datetime('now'))
);

-- Output -----------------------------------------------------------------
CREATE TABLE pages (
  id INTEGER PRIMARY KEY, product_id INTEGER NOT NULL REFERENCES products(id),
  market TEXT NOT NULL REFERENCES markets(code),
  mode TEXT NOT NULL CHECK (mode IN ('waitlist','buy','guide')),
  status TEXT NOT NULL DEFAULT 'draft' CHECK (status IN ('draft','live','unpublished')),
  indexable INTEGER NOT NULL DEFAULT 0, unique_value_notes TEXT,
  shopify_gid TEXT, url TEXT, published_at TEXT
);
CREATE TABLE creatives (
  id INTEGER PRIMARY KEY, product_id INTEGER NOT NULL REFERENCES products(id),
  market TEXT NOT NULL REFERENCES markets(code), language TEXT NOT NULL,
  hook TEXT NOT NULL, format TEXT NOT NULL, law TEXT NOT NULL,
  setting TEXT NOT NULL, emotion TEXT NOT NULL, proof TEXT NOT NULL,
  pick_reason TEXT,               -- explore or exploit, from core/bandit.py
  hypothesis TEXT NOT NULL,       -- what this video tests, written before publishing
  script TEXT NOT NULL, payoff_second REAL, length_s REAL,
  ai_generated INTEGER NOT NULL, media_path TEXT, credits REAL NOT NULL DEFAULT 0,
  status TEXT NOT NULL DEFAULT 'draft'
    CHECK (status IN ('draft','rejected','ready','published','retired')),
  reject_reason TEXT, created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE posts (
  id INTEGER PRIMARY KEY, creative_id INTEGER NOT NULL REFERENCES creatives(id),
  platform TEXT NOT NULL, account TEXT NOT NULL, external_id TEXT, url TEXT,
  status TEXT NOT NULL, published_at TEXT, UNIQUE (creative_id, platform, account)
);

-- Measurement ------------------------------------------------------------
CREATE TABLE post_metrics (
  post_id INTEGER NOT NULL REFERENCES posts(id), age_hours INTEGER NOT NULL,
  reach INTEGER, views INTEGER, hold_3s REAL, avg_watch_pct REAL, completion REAL,
  shares INTEGER, saves INTEGER, comments INTEGER, clicks INTEGER, top_country TEXT,
  target_country_share REAL, captured_at TEXT NOT NULL DEFAULT (datetime('now')),
  PRIMARY KEY (post_id, age_hours)
);
CREATE TABLE page_metrics (
  page_id INTEGER NOT NULL REFERENCES pages(id), day TEXT NOT NULL, source TEXT NOT NULL,
  sessions INTEGER, signups INTEGER, add_to_cart INTEGER, orders INTEGER, revenue REAL,
  search_impressions INTEGER, search_clicks INTEGER, search_position REAL,
  PRIMARY KEY (page_id, day, source)
);
CREATE TABLE ads (
  id INTEGER PRIMARY KEY, creative_id INTEGER NOT NULL REFERENCES creatives(id),
  external_id TEXT, daily_budget REAL NOT NULL, status TEXT NOT NULL, started_at TEXT
);
CREATE TABLE ad_metrics (
  ad_id INTEGER NOT NULL REFERENCES ads(id), day TEXT NOT NULL,
  spend REAL NOT NULL, fees REAL NOT NULL DEFAULT 0, impressions INTEGER, clicks INTEGER,
  purchases INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (ad_id, day)
);
CREATE TABLE orders (
  id INTEGER PRIMARY KEY, external_id TEXT NOT NULL UNIQUE, product_id INTEGER REFERENCES products(id),
  market TEXT REFERENCES markets(code), source TEXT, gross REAL NOT NULL, vat REAL NOT NULL,
  landed_cost REAL, fees REAL, status TEXT NOT NULL, ordered_at TEXT NOT NULL,
  shipped_at TEXT, delivered_at TEXT, refunded REAL NOT NULL DEFAULT 0, disputed INTEGER NOT NULL DEFAULT 0
);
-- Customer side and supplier side are tracked separately on purpose.
CREATE TABLE claims (
  id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL REFERENCES orders(id),
  supplier_id INTEGER REFERENCES suppliers(id),
  reason TEXT NOT NULL CHECK (reason IN
    ('changed_mind','damaged','wrong_item','not_as_described','not_arrived','safety')),
  photo_status TEXT NOT NULL DEFAULT 'not_needed'
    CHECK (photo_status IN ('not_needed','requested','clear','unclear','mismatch','none_sent')),
  photo_paths_json TEXT NOT NULL DEFAULT '[]',
  customer_status TEXT NOT NULL DEFAULT 'open'
    CHECK (customer_status IN ('open','refunded','resent','with_lior')),
  customer_amount REAL NOT NULL DEFAULT 0, customer_settled_at TEXT,
  supplier_status TEXT NOT NULL DEFAULT 'none'
    CHECK (supplier_status IN ('none','opened','reminded','escalated','paid','refused','dropped')),
  supplier_claim_ref TEXT, amount_claimed REAL NOT NULL DEFAULT 0,
  amount_recovered REAL NOT NULL DEFAULT 0, claim_deadline TEXT,
  opened_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE costs (               -- subscriptions, credits, samples, professionals
  id INTEGER PRIMARY KEY, day TEXT NOT NULL, bucket TEXT NOT NULL, amount_eur REAL NOT NULL, note TEXT
);

-- Marketing --------------------------------------------------------------
CREATE TABLE competitor_ads (
  id INTEGER PRIMARY KEY, platform TEXT NOT NULL, external_id TEXT NOT NULL, advertiser TEXT NOT NULL,
  market TEXT REFERENCES markets(code), store_id TEXT REFERENCES stores(id),
  first_seen TEXT NOT NULL, last_seen TEXT NOT NULL, eu_reach INTEGER, variants INTEGER NOT NULL DEFAULT 1,
  snapshot_url TEXT NOT NULL, score REAL, teardown_json TEXT, UNIQUE (platform, external_id)
);
CREATE TABLE photos (
  id INTEGER PRIMARY KEY, product_id INTEGER NOT NULL REFERENCES products(id),
  kind TEXT NOT NULL CHECK (kind IN ('source','packshot','scene','scale','detail','mood')),
  method TEXT NOT NULL CHECK (method IN ('camera','composite','generated')),
  source_photo_id INTEGER REFERENCES photos(id), path TEXT NOT NULL,
  fidelity_changed_share REAL, fidelity_passed INTEGER, alt_text_json TEXT NOT NULL DEFAULT '{}',
  credits REAL NOT NULL DEFAULT 0, created_at TEXT NOT NULL DEFAULT (datetime('now')),
  CHECK (kind = 'mood' OR method <> 'generated')   -- a generated image never shows the product
);
CREATE TABLE creators (
  id INTEGER PRIMARY KEY, handle TEXT NOT NULL, platform TEXT NOT NULL, language TEXT NOT NULL,
  store_id TEXT NOT NULL REFERENCES stores(id), contact_route TEXT, why_them TEXT NOT NULL,
  median_views INTEGER, target_country_share REAL,
  status TEXT NOT NULL DEFAULT 'found'
    CHECK (status IN ('found','approved','contacted','talking','agreed','delivered','ended','opted_out')),
  messages_sent INTEGER NOT NULL DEFAULT 0, UNIQUE (platform, handle)
);
CREATE TABLE creator_deals (
  id INTEGER PRIMARY KEY, creator_id INTEGER NOT NULL REFERENCES creators(id),
  product_id INTEGER NOT NULL REFERENCES products(id), fee REAL NOT NULL DEFAULT 0, currency TEXT,
  deliverables TEXT NOT NULL, disclosure_text TEXT NOT NULL,
  rights_channels TEXT NOT NULL, rights_until TEXT NOT NULL, ad_code TEXT, signed_at TEXT
);
CREATE TABLE leads (
  id INTEGER PRIMARY KEY, store_id TEXT NOT NULL REFERENCES stores(id),
  market TEXT NOT NULL REFERENCES markets(code), email TEXT, platform_user_id TEXT,
  source TEXT NOT NULL, campaign_id INTEGER, problem TEXT, stage TEXT NOT NULL DEFAULT 'new'
    CHECK (stage IN ('new','engaged','ready','customer','quiet','removed')),
  consent_text TEXT, consent_at TEXT, consent_proof TEXT, unsubscribed_at TEXT,
  delete_after TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE campaigns (
  id INTEGER PRIMARY KEY, name TEXT NOT NULL, store_id TEXT NOT NULL REFERENCES stores(id),
  market TEXT NOT NULL REFERENCES markets(code), objective TEXT NOT NULL, promise TEXT NOT NULL,
  starts_on TEXT, ends_on TEXT, budget REAL NOT NULL DEFAULT 0, success_rule TEXT NOT NULL,
  stop_rule TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'draft', result TEXT
);
CREATE TABLE moves (                -- the marketer's weekly options, ranked by core/priorities.py
  id INTEGER PRIMARY KEY, week TEXT NOT NULL, name TEXT NOT NULL, channel TEXT NOT NULL,
  chance REAL NOT NULL, low REAL NOT NULL, high REAL NOT NULL, cost REAL NOT NULL,
  lior_minutes INTEGER NOT NULL, learning INTEGER NOT NULL DEFAULT 0, basis TEXT NOT NULL,
  chosen INTEGER NOT NULL DEFAULT 0, actual_gain REAL, judged_at TEXT
);

-- Control ----------------------------------------------------------------
CREATE TABLE decisions (
  id INTEGER PRIMARY KEY, kind TEXT NOT NULL, title TEXT NOT NULL,
  recommendation TEXT NOT NULL CHECK (recommendation IN ('yes','no','unsure')),
  confidence REAL NOT NULL CHECK (confidence BETWEEN 0 AND 1),
  why TEXT NOT NULL, against TEXT NOT NULL, flip_if TEXT NOT NULL,
  options_json TEXT NOT NULL,     -- includes 'do nothing' and one different path
  cost_eur REAL NOT NULL DEFAULT 0, reversible INTEGER NOT NULL,
  payload_json TEXT NOT NULL, expires_at TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'open'
    CHECK (status IN ('open','approved','declined','expired','changed')),
  chosen_option TEXT, lior_note TEXT, created_at TEXT NOT NULL DEFAULT (datetime('now')), decided_at TEXT
);
CREATE TABLE actions (             -- outbox: the only way to cause a side effect
  id INTEGER PRIMARY KEY, decision_id INTEGER REFERENCES decisions(id),
  idempotency_key TEXT NOT NULL UNIQUE, kind TEXT NOT NULL, payload_json TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'queued'
    CHECK (status IN ('queued','running','done','failed','denied','unknown')),
  attempts INTEGER NOT NULL DEFAULT 0, result_json TEXT, created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE learnings (
  id INTEGER PRIMARY KEY, statement TEXT NOT NULL, scope TEXT NOT NULL,
  n_with INTEGER NOT NULL, n_without INTEGER NOT NULL, products INTEGER NOT NULL,
  effect REAL, low REAL, high REAL,
  status TEXT NOT NULL CHECK (status IN ('hypothesis','supported','adopted','retired')),
  review_by TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE audit (
  id INTEGER PRIMARY KEY, at TEXT NOT NULL DEFAULT (datetime('now')),
  actor TEXT NOT NULL, event TEXT NOT NULL, ref TEXT, detail_json TEXT
);
CREATE TRIGGER audit_no_update BEFORE UPDATE ON audit
BEGIN SELECT RAISE(ABORT, 'audit log is append-only'); END;
CREATE TRIGGER audit_no_delete BEFORE DELETE ON audit
BEGIN SELECT RAISE(ABORT, 'audit log is append-only'); END;

CREATE INDEX idx_evidence_product ON evidence(product_id, market);
CREATE INDEX idx_creatives_recent ON creatives(language, created_at);
CREATE INDEX idx_decisions_open ON decisions(status, expires_at);
CREATE INDEX idx_actions_queue ON actions(status, created_at);
