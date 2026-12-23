#!/usr/bin/env python3
"""Check that this repo is sound before a release.

Usage
    python scripts/validate.py

It checks that every skill and agent has valid frontmatter and a name that matches its
folder or file, that every file a skill mentions exists, that links between files work,
that the JSON files parse, and that every script example shown in the docs still prints
exactly what the docs say. Run from the repo root. Standard library only.
"""
import glob
import json
import os
import re
import subprocess
import sys

problems = []


def problem(*parts):
    problems.append(" ".join(str(p) for p in parts))


def slash(path):
    return path.replace("\\", "/")


def frontmatter(path):
    text = open(path, encoding="utf-8").read()
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        problem(path, "has no frontmatter")
        return text, None, None
    name = re.search(r"^name: (.+)$", match.group(1), re.M)
    desc = re.search(r"^description: (.+)$", match.group(1), re.M)
    return text, name and name.group(1).strip(), desc and desc.group(1).strip()


def check_docs():
    names = set()
    for path in sorted(glob.glob("skills/*/SKILL.md")):
        path = slash(path)
        folder = path.split("/")[1]
        names.add(folder)
        text, name, desc = frontmatter(path)
        if name != folder:
            problem(path, "name does not match its folder")
        if not desc:
            problem(path, "has no description")
        elif len(desc) > 1024:
            problem(path, "description is over 1024 characters")
        elif "Use when" not in desc and "Use for" not in desc:
            problem(path, "description does not say when to use it")
        for found in re.findall(r"`((?:scripts|assets|references)/[A-Za-z0-9_./-]+)`", text):
            if not os.path.exists(f"skills/{folder}/{found}"):
                problem(path, "mentions a missing file,", found)
        for need in ("evals/evals.json", "evals/triggers.json"):
            if not os.path.exists(f"skills/{folder}/{need}"):
                problem(path, "has no", need)
    agents = set()
    for path in sorted(glob.glob("agents/*.md")):
        path = slash(path)
        text, name, desc = frontmatter(path)
        agents.add(os.path.basename(path)[:-3])
        if name != os.path.basename(path)[:-3]:
            problem(path, "name does not match its file")
        if not desc:
            problem(path, "has no description")
    docs = ["README.md"] + glob.glob("docs/*.md") + glob.glob("docs/examples/*.md") \
        + glob.glob("skills/*/SKILL.md") + glob.glob("skills/*/references/*.md") + glob.glob("agents/*.md")
    for path in map(slash, docs):
        text = open(path, encoding="utf-8").read()
        prose = re.sub(r"```.*?```", "", text, flags=re.S)
        for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", prose):
            if not target.startswith("http") and not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(path), target))):
                problem(path, "has a broken link,", target)
        for word in re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`", prose):
            if path != "README.md" and word not in names and word not in agents and word not in ("measured-analytics", "ai-assistant"):
                problem(path, "names a skill or agent that does not exist,", word)
    for path in glob.glob("skills/*/evals/*.json") + glob.glob(".claude-plugin/*.json"):
        try:
            json.load(open(path, encoding="utf-8"))
        except ValueError as err:
            problem(slash(path), "is not valid JSON,", err)
    return len(names), len(agents)


def check_examples():
    """Run every `$ python scripts/...` example in a code block and compare the output."""
    ran = 0
    for path in ["README.md"] + sorted(glob.glob("skills/*/SKILL.md")):
        path = slash(path)
        where = os.path.dirname(path) or "."
        text = open(path, encoding="utf-8").read()
        for block in re.findall(r"```\n(\$ python .*?)```", text, re.S):
            first, _, expected = block.partition("\n")
            command = first[2:].strip()
            cwd = where
            if path == "README.md":
                script = re.search(r"python (skills/[a-z0-9-]+)/(scripts/\S+)", command)
                cwd = script.group(1)
                command = command.replace(script.group(1) + "/", "")
            parts = re.findall(r'"[^"]*"|\S+', command)
            args = [sys.executable] + [p.strip('"') for p in parts[1:]]
            done = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8")
            got = [line.rstrip() for line in done.stdout.strip().splitlines()]
            want = [line.rstrip() for line in expected.strip().splitlines()]
            ran += 1
            if got != want:
                problem(path, "shows output that the script no longer prints,", command[:70])
    return ran


def main():
    if not os.path.exists(".claude-plugin/plugin.json"):
        print("Run this from the repo root.")
        return 2
    skills, agents = check_docs()
    examples = check_examples()
    for p in problems:
        print("Problem  ", p)
    print(f"Skills {skills}, agents {agents}, script examples run {examples}, problems {len(problems)}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
