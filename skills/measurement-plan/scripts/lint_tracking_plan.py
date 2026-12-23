#!/usr/bin/env python3
"""Check a tracking plan CSV against GA4 event naming rules and collection limits.

Usage
    python lint_tracking_plan.py plan.csv
    python lint_tracking_plan.py --names "Quote Form Submit" signup phone_click

The CSV needs a column named "event". Optional columns are "parameters"
(names split by a space, comma, semicolon or pipe) and "key_event" (yes or no).
With --names the event names are typed in and no file is needed.
Standard library only. Limits are those of a standard GA4 property.
"""
import csv
import re
import sys

MAX_NAME = 40
MAX_PARAMS = 25
MAX_KEY_EVENTS = 30
MAX_EVENT_DIMENSIONS = 50

# Names GA4 keeps for itself on web streams. Enhanced measurement sends most of them.
AUTOMATIC = {
    "ad_impression", "app_remove", "app_store_refund", "app_store_subscription_cancel",
    "app_store_subscription_renew", "click", "error", "file_download", "first_open",
    "first_visit", "form_start", "form_submit", "in_app_purchase", "page_view", "scroll",
    "session_start", "user_engagement", "view_complete", "video_progress", "video_start",
    "view_search_results",
}
RECOMMENDED = {
    "add_payment_info", "add_shipping_info", "add_to_cart", "add_to_wishlist", "begin_checkout",
    "close_convert_lead", "close_unconvert_lead", "disqualify_lead", "earn_virtual_currency",
    "generate_lead", "join_group", "level_end", "level_start", "level_up", "login", "post_score",
    "purchase", "qualify_lead", "refund", "remove_from_cart", "search", "select_content",
    "select_item", "select_promotion", "share", "sign_up", "spend_virtual_currency",
    "tutorial_begin", "tutorial_complete", "unlock_achievement", "view_cart", "view_item",
    "view_item_list", "view_promotion", "working_lead",
}
NEAR_MISS = {
    "signup": "sign_up", "signed_up": "sign_up", "register": "sign_up", "registration": "sign_up",
    "log_in": "login", "logged_in": "login", "lead": "generate_lead", "lead_generated": "generate_lead",
    "addtocart": "add_to_cart", "add_cart": "add_to_cart", "added_to_cart": "add_to_cart",
    "checkout": "begin_checkout", "checkout_started": "begin_checkout", "start_checkout": "begin_checkout",
    "order": "purchase", "order_completed": "purchase", "order_placed": "purchase",
    "purchase_complete": "purchase", "purchase_completed": "purchase", "transaction": "purchase",
    "product_view": "view_item", "view_product": "view_item", "product_viewed": "view_item",
    "site_search": "search", "view_basket": "view_cart", "viewcart": "view_cart",
}
RESERVED_PREFIXES = ("_", "firebase_", "ga_", "google_", "gtag.")
RESERVED_PARAMS = {
    "cid", "customer_id", "customerid", "dclid", "gclid", "session_id", "sessionid",
    "sfmc_id", "sid", "srsltid", "uid", "user_id", "userid",
}
# Parameters GA4 already reports on, so they need no custom dimension.
STANDARD_PARAMS = {
    "value", "currency", "transaction_id", "items", "coupon", "tax", "shipping", "shipping_tier",
    "payment_type", "item_list_id", "item_list_name", "method", "search_term", "content_type",
    "content_id", "group_id", "page_location", "page_title", "page_referrer", "language",
    "link_url", "link_text", "link_domain", "link_classes", "link_id", "outbound", "file_name",
    "file_extension", "video_title", "video_url", "video_provider", "video_percent",
    "percent_scrolled", "promotion_id", "promotion_name", "creative_name", "creative_slot",
}
NAME_OK = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")


def split_params(text):
    return [p for p in re.split(r"[\s,;|]+", (text or "").strip()) if p]


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        return 2
    if argv[1] == "--names":
        rows = [{"event": name} for name in argv[2:]]
    else:
        try:
            with open(argv[1], encoding="utf-8-sig", newline="") as fh:
                rows = list(csv.DictReader(fh))
        except OSError as err:
            print(f"Cannot read {argv[1]}: {err}")
            return 2
    if not rows or "event" not in {(k or "").strip().lower() for k in rows[0]}:
        print('The CSV needs a header row with a column named "event".')
        return 2

    findings = []  # (level, row number, event, message)
    seen = {}
    key_events = 0
    custom_params = set()
    for number, raw in enumerate(rows, start=2):
        row = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items()}
        name = row.get("event", "")
        add = lambda level, msg: findings.append((level, number, name or "(empty)", msg))
        if not name:
            add("ERROR", "Event name is empty.")
            continue
        if name in seen:
            add("ERROR", f"Same event as row {seen[name]}. List each event once.")
        seen.setdefault(name, number)
        if len(name) > MAX_NAME:
            add("ERROR", f"Name is {len(name)} characters. GA4 allows {MAX_NAME}.")
        if not NAME_OK.match(name):
            add("ERROR", "Name must start with a letter and use only letters, numbers and underscores.")
        elif name != name.lower():
            add("WARN", f"Names are case sensitive. Use lowercase, {name.lower()}.")
        low = name.lower()
        if low.startswith(RESERVED_PREFIXES):
            add("ERROR", "Name starts with a prefix GA4 reserves.")
        if low in AUTOMATIC:
            add("NOTE", "GA4 collects this one itself. Keep it in the plan as automatic and do not send your own.")
        elif low in NEAR_MISS:
            add("WARN", f"GA4 has a recommended event for this, {NEAR_MISS[low]}. Use it so built in reports fill in.")
        elif low.replace("_", "") in {r.replace("_", "") for r in RECOMMENDED} and low not in RECOMMENDED:
            match = next(r for r in RECOMMENDED if r.replace("_", "") == low.replace("_", ""))
            add("WARN", f"Close to the recommended event {match}. Use the exact name.")
        if row.get("key_event", "").lower() in ("yes", "y", "true", "1"):
            key_events += 1
        params = split_params(row.get("parameters", ""))
        if len(params) > MAX_PARAMS:
            add("ERROR", f"{len(params)} parameters. GA4 keeps {MAX_PARAMS} for each event.")
        for p in params:
            if len(p) > MAX_NAME:
                add("ERROR", f"Parameter {p} is {len(p)} characters. GA4 allows {MAX_NAME}.")
            if p.lower().startswith(RESERVED_PREFIXES):
                add("ERROR", f"Parameter {p} starts with a prefix GA4 reserves.")
            elif not NAME_OK.match(p):
                add("ERROR", f"Parameter {p} must start with a letter and use only letters, numbers and underscores.")
            elif p != p.lower():
                add("WARN", f"Parameter {p} should be lowercase, {p.lower()}.")
            if p.lower() in RESERVED_PARAMS:
                add("WARN", f"Parameter {p} is a name GA4 reserves. Send it under another name.")
            if p.lower() not in STANDARD_PARAMS:
                custom_params.add(p.lower())

    print(f"{'Level':6} {'Row':>4}  {'Event':28} Finding")
    for level, number, name, msg in findings:
        print(f"{level:6} {number:>4}  {name[:28]:28} {msg}")
    if not findings:
        print("       No findings.")
    errors = sum(1 for f in findings if f[0] == "ERROR")
    warns = sum(1 for f in findings if f[0] == "WARN")
    print()
    print(f"Events in the plan         {len(rows)}")
    print(f"Key events                 {key_events} of {MAX_KEY_EVENTS} allowed")
    print(f"Custom parameters          {len(custom_params)} need a custom dimension, {MAX_EVENT_DIMENSIONS} event scoped slots allowed")
    print(f"Errors and warnings        {errors} and {warns}")
    if key_events > MAX_KEY_EVENTS:
        print("Verdict                    Too many key events. Keep the ones that mean money.")
        return 1
    if len(custom_params) > MAX_EVENT_DIMENSIONS:
        print("Verdict                    More custom parameters than dimension slots. Cut or merge some.")
        return 1
    if errors:
        print("Verdict                    Fix the errors before anyone builds from this plan.")
        return 1
    print("Verdict                    The names fit GA4. Review the warnings, then hand it over." if warns
          else "Verdict                    The names fit GA4. Ready to hand over.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
