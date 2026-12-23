#!/usr/bin/env python3
"""Build and check campaign URLs with UTM parameters.

Usage
    python utm.py build --url https://example.com/offer --source newsletter --medium email --campaign spring_sale
    python utm.py lint links.txt
    python utm.py lint --url "https://example.com/?utm_source=x" --url "https://example.com/?utm_medium=y"

lint reads one URL on each line, or a CSV with a column named "url". Add a
column named "found_on" with the page that carries each link and it also
catches UTM parameters on links inside your own site.
The channel shown is a likely match to the GA4 default channel group, worked out
from the source and medium. Standard library only.
"""
import argparse
import csv
import re
import sys
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

KNOWN = ["utm_source", "utm_medium", "utm_campaign", "utm_id", "utm_term", "utm_content",
         "utm_source_platform", "utm_creative_format", "utm_marketing_tactic"]
REQUIRED = KNOWN[:3]
SEARCH = {"google", "bing", "yahoo", "duckduckgo", "baidu", "yandex", "ecosia", "brave", "naver"}
SOCIAL = {"facebook", "fb", "instagram", "ig", "meta", "linkedin", "twitter", "x", "t.co", "tiktok",
          "pinterest", "reddit", "threads", "snapchat", "quora", "whatsapp", "telegram", "bluesky", "mastodon"}
VIDEO = {"youtube", "vimeo", "twitch", "dailymotion"}
SHOPPING = {"amazon", "ebay", "etsy", "walmart", "shopping", "google_shopping"}
PAID = re.compile(r"^(.*cp.*|ppc|retargeting|paid.*)$")
EMAIL = {"email", "e-mail", "e_mail", "e mail"}


def base(source):
    s = source.lower()
    s = re.sub(r"^(www\.|m\.|l\.|lm\.)", "", s)
    return re.sub(r"\.(com|org|net|co|io|ai)$", "", s)


def channel(source, medium):
    s, m = base(source), medium.lower()
    if PAID.match(m):
        if s in SHOPPING or "shop" in m:
            return "Paid Shopping"
        if s in SEARCH:
            return "Paid Search"
        if s in SOCIAL:
            return "Paid Social"
        if s in VIDEO:
            return "Paid Video"
        return "Paid Other"
    if m in ("display", "banner", "expandable", "interstitial", "cpm"):
        return "Display"
    if s in SHOPPING:
        return "Organic Shopping"
    if s in SOCIAL or m in ("social", "social-network", "social-media", "sm", "social network", "social media"):
        return "Organic Social"
    if s in VIDEO or "video" in m:
        return "Organic Video"
    if s in SEARCH or m == "organic":
        return "Organic Search"
    if m in ("referral", "app", "link"):
        return "Referral"
    if s in EMAIL or m in EMAIL:
        return "Email"
    if m == "affiliate":
        return "Affiliates"
    if m == "audio":
        return "Audio"
    if s == "sms" or m == "sms":
        return "SMS"
    if m.endswith("push") or "mobile" in m or "notification" in m or s == "firebase":
        return "Mobile Push Notifications"
    return "Unassigned"


def clean(value):
    v = value.strip().lower()
    v = re.sub(r"[\s+]+", "_", v)
    return re.sub(r"[^a-z0-9_.\-]", "", v)


def cmd_build(args):
    parts = urlsplit(args.url)
    if parts.scheme not in ("http", "https") or not parts.netloc:
        print("The URL must start with http or https and include the domain.")
        return 2
    given = {"utm_source": args.source, "utm_medium": args.medium, "utm_campaign": args.campaign,
             "utm_id": args.id, "utm_term": args.term, "utm_content": args.content}
    notes = []
    kept = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True) if not k.lower().startswith("utm_")]
    if len(kept) != len(parse_qsl(parts.query, keep_blank_values=True)):
        notes.append("The URL already had UTM parameters. They were replaced.")
    for key, value in given.items():
        if value is None:
            continue
        fixed = clean(value)
        if not fixed:
            print(f"{key} is empty after cleaning. Give it a value.")
            return 2
        if fixed != value:
            notes.append(f"{key} changed from {value!r} to {fixed!r}. Lowercase, no spaces.")
        kept.append((key, fixed))
    final = dict(kept)
    url = urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(kept), parts.fragment))
    guess = channel(final["utm_source"], final["utm_medium"])
    print(f"Tagged URL        {url}")
    print(f"Source and medium {final['utm_source']} / {final['utm_medium']}")
    print(f"Likely channel    {guess}")
    if guess == "Unassigned":
        notes.append("GA4 will most likely file this under Unassigned. Pick a medium from the convention.")
    for n in notes:
        print(f"Note              {n}")
    return 0


def read_urls(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        text = fh.read()
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    if lines and "," in lines[0] and "url" in [c.strip().lower() for c in lines[0].split(",")]:
        out = []
        for raw in csv.DictReader(text.splitlines()):
            row = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items()}
            out.append((row.get("url", ""), row.get("found_on", "")))
        return out
    return [(l, "") for l in lines if not l.startswith("#")]


def cmd_lint(args):
    if args.url:
        urls = [(u, "") for u in args.url]
    elif args.file:
        try:
            urls = read_urls(args.file)
        except OSError as err:
            print(f"Cannot read {args.file}: {err}")
            return 2
    else:
        print("Give a file of links or use --url.")
        return 2
    findings = []
    spellings = {}
    for number, (url, found_on) in enumerate(urls, start=1):
        add = lambda level, msg: findings.append((level, number, msg))
        parts = urlsplit(url)
        if parts.scheme not in ("http", "https") or not parts.netloc:
            add("ERROR", "Not a full URL. It needs http or https and a domain.")
            continue
        if "utm_" in parts.fragment.lower():
            add("ERROR", "UTM parameters sit after the # sign. GA4 does not read them there.")
        pairs = parse_qsl(parts.query, keep_blank_values=True)
        utm = [(k, v) for k, v in pairs if k.lower().startswith("utm_")]
        if not utm:
            if "utm_" not in parts.fragment.lower():
                add("NOTE", "No UTM parameters on this link.")
            continue
        host = parts.netloc.lower().replace("www.", "")
        keys = [k for k, _ in utm]
        for k in sorted(set(keys)):
            if keys.count(k) > 1:
                add("ERROR", f"{k} appears {keys.count(k)} times.")
            if k != k.lower():
                add("ERROR", f"{k} must be lowercase. GA4 ignores other spellings.")
            elif k not in KNOWN:
                add("ERROR", f"{k} is not a UTM parameter GA4 reads. Check the spelling.")
        values = {k.lower(): v for k, v in utm}
        for need in REQUIRED:
            if need not in values:
                add("ERROR", f"{need} is missing.")
        for k, v in utm:
            if v == "":
                add("ERROR", f"{k} has no value.")
                continue
            if v != v.lower():
                add("WARN", f"{k}={v} has capital letters. GA4 treats it as a different value from {v.lower()}.")
            if re.search(r"\s", v):
                add("WARN", f"{k}={v!r} has a space. Use an underscore.")
            elif re.search(r"[^A-Za-z0-9_.\-]", v):
                add("WARN", f"{k}={v} has characters outside letters, numbers, underscore, hyphen and dot.")
            spellings.setdefault((k.lower(), re.sub(r"[^a-z0-9]", "", v.lower())), set()).add(v)
        home = urlsplit(found_on if "//" in found_on else "//" + found_on).netloc.lower().replace("www.", "")
        if home and home == host:
            add("ERROR", "UTM on a link inside your own site. It overwrites the real source of the visit.")
        if "utm_source" in values and "utm_medium" in values and values["utm_source"] and values["utm_medium"]:
            if channel(values["utm_source"], values["utm_medium"]) == "Unassigned":
                add("WARN", f"Medium {values['utm_medium']!r} with source {values['utm_source']!r} will most likely land in Unassigned.")
    for (key, _), forms in sorted(spellings.items()):
        if len(forms) > 1:
            findings.append(("WARN", 0, f"{key} is written {len(forms)} ways, {', '.join(sorted(forms))}. Pick one."))
    print(f"{'Level':6} {'Line':>4}  Finding")
    for level, number, msg in findings:
        print(f"{level:6} {(number or 'all'):>4}  {msg}")
    if not findings:
        print("       No findings.")
    errors = sum(1 for f in findings if f[0] == "ERROR")
    warns = sum(1 for f in findings if f[0] == "WARN")
    bad_lines = len({f[1] for f in findings if f[0] in ("ERROR", "WARN") and f[1]})
    print()
    print(f"Links checked         {len(urls)}")
    print(f"Links with a problem  {bad_lines}")
    print(f"Errors and warnings   {errors} and {warns}")
    print("Verdict               " + ("Fix the errors before these links go out." if errors
          else "Clean up the warnings so reports do not split." if warns else "Ready to use."))
    return 1 if errors else 0


def main():
    parser = argparse.ArgumentParser(description="Build and check campaign URLs with UTM parameters.")
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build", help="make one tagged URL")
    b.add_argument("--url", required=True)
    b.add_argument("--source", required=True)
    b.add_argument("--medium", required=True)
    b.add_argument("--campaign", required=True)
    b.add_argument("--content")
    b.add_argument("--term")
    b.add_argument("--id")
    b.set_defaults(func=cmd_build)
    l = sub.add_parser("lint", help="check a file of URLs")
    l.add_argument("file", nargs="?")
    l.add_argument("--url", action="append", help="a link to check, in place of a file. Can be given more than once")
    l.set_defaults(func=cmd_lint)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
