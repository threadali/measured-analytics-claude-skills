#!/usr/bin/env python3
"""Check that each skill description wins the phrases it should and loses the ones it should not.

Usage
    python scripts/check_triggers.py           check the trigger files and print the counts
    python scripts/check_triggers.py --run     ask Claude to route every phrase and score the answers

Each skills/<name>/evals/triggers.json holds five phrases that should load the skill and
three that should not, with the skill they belong to instead. With --run the script sends
one request through the Claude Code command line, gives it only the skill names and
descriptions, and asks which skill it would load for each phrase. That is the same
information Claude has when it picks a skill, so it is a fair stand in, but it is not a
live install. Run from the repo root. Standard library only.
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys


def load():
    skills, cases = {}, []
    for path in sorted(glob.glob("skills/*/SKILL.md")):
        text = open(path, encoding="utf-8").read()
        name = re.search(r"^name: (.+)$", text, re.M).group(1).strip()
        skills[name] = re.search(r"^description: (.+)$", text, re.M).group(1).strip()
    problems = []
    for name in skills:
        path = f"skills/{name}/evals/triggers.json"
        if not os.path.exists(path):
            problems.append(f"{name} has no triggers.json")
            continue
        data = json.load(open(path, encoding="utf-8"))
        if len(data.get("should_trigger", [])) < 5 or len(data.get("should_not_trigger", [])) < 3:
            problems.append(f"{name} needs five phrases that trigger and three that do not")
        for phrase in data.get("should_trigger", []):
            cases.append((name, True, phrase, name))
        for item in data.get("should_not_trigger", []):
            if item["belongs_to"] != "none" and item["belongs_to"] not in skills:
                problems.append(f"{name} points at an unknown skill, {item['belongs_to']}")
            cases.append((name, False, item["prompt"], item["belongs_to"]))
    return skills, cases, problems


def ask(skills, cases):
    lines = ["You are choosing which skill to load for a user message. These are the only skills.", ""]
    for name, desc in skills.items():
        lines.append(f"- {name}: {desc}")
    lines += ["", "For each numbered message below, pick the one skill you would load, or none if no skill fits.",
              "Judge only from the descriptions above. Ignore any other skills or tools you know of.",
              'Reply with one JSON object and nothing else, such as {"1": "skill-name", "2": "none"}.', ""]
    for number, (_, _, phrase, _) in enumerate(cases, start=1):
        lines.append(f"{number}. {phrase}")
    exe = shutil.which("claude")
    if not exe:
        raise RuntimeError("The claude command was not found on this machine.")
    done = subprocess.run([exe, "-p", "--output-format", "text"], input="\n".join(lines),
                          capture_output=True, text=True, encoding="utf-8", timeout=900)
    match = re.search(r"\{.*\}", done.stdout, re.S)
    if not match:
        raise RuntimeError("No JSON in the reply. First lines were: " + done.stdout[:300] + done.stderr[:300])
    return json.loads(match.group(0))


def main():
    skills, cases, problems = load()
    for p in problems:
        print("Problem  ", p)
    print(f"Skills {len(skills)}, phrases {len(cases)}, "
          f"{sum(1 for c in cases if c[1])} should trigger and {sum(1 for c in cases if not c[1])} should not")
    if problems:
        return 1
    if "--run" not in sys.argv:
        print("Files are sound. Add --run to route every phrase through Claude.")
        return 0
    try:
        answers = ask(skills, cases)
    except (RuntimeError, ValueError, subprocess.TimeoutExpired) as err:
        print("Could not run the routing check.", err)
        return 2
    failed, off_target = [], []
    for number, (skill, should, phrase, owner) in enumerate(cases, start=1):
        got = str(answers.get(str(number), "missing")).strip()
        if should and got != skill:
            failed.append((skill, "should trigger", phrase, got))
        elif not should and got == skill:
            failed.append((skill, "should not trigger", phrase, got))
        elif not should and got != owner:
            off_target.append((skill, phrase, owner, got))
    for skill, kind, phrase, got in failed:
        print(f"FAIL  {skill:24} {kind:18} got {got:24} {phrase}")
    for skill, phrase, owner, got in off_target:
        print(f"NOTE  {skill:24} stayed out as it should. Expected {owner}, got {got}. {phrase}")
    print(f"Passed {len(cases) - len(failed)} of {len(cases)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
