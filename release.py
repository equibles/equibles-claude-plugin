"""Checks that stand between a change of the plugin and its release.

Run from a checkout of this branch, with the plugin's own checkout (the commit to release) as PLUGIN:

  python3 -I release.py lint PLUGIN      no tool name the server lacks, and the card rules as the server states them
  python3 -I release.py sync PLUGIN      write the server's card rules into the plugin's contract file
  python3 -I release.py record PLUGIN RESULT.json
                                         record a passing run of every test case for the plugin's commit
  python3 -I release.py check PLUGIN     everything a release needs: lint, one version in both packages, a recorded run

It makes no paid call and publishes nothing.
"""

import datetime
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
CONTRACT = "skills/equibles/references/mcp-contract.md"
CARD_HEADING = "## The server's card rules"
MANIFESTS = [".claude-plugin/plugin.json", ".codex-plugin/plugin.json"]
# The shipped text a model reads, and the test cases, which grade the calls it should make.
SHIPPED = ("skills/**/*.md", "skills/**/*.yaml", "docs/*.md", "README.md", *MANIFESTS)
CASES = ("evals/**/*.md", "evals/**/*.yaml")


class Refused(Exception):
    pass


def git(folder, *args):
    result = subprocess.run(["git", "-C", str(folder), *args], capture_output=True, text=True)
    if result.returncode:
        raise Refused(f"git {' '.join(args)} in {folder}: {result.stderr.strip()}")
    return result.stdout.strip()


def server():
    return json.loads((HERE / "mcp-contract.json").read_text(encoding="utf-8"))


def unknown_names(text, contract):
    """Names written like a tool that the server does not have, each with the tool that replaced a retired one."""
    tools, retired = set(contract["tools"]), contract["retiredTools"]
    verbs = sorted({re.match("[A-Z][a-z]+", name).group() for name in [*tools, *retired]})
    # A client's prefix (mcp__plugin_equibles_equibles__GetX) joins with underscores, which \b does not split.
    found = re.findall(rf"(?<![A-Za-z0-9])(?:{'|'.join(verbs)})[A-Z][A-Za-z0-9]*", text)
    return [f"{name} (now {retired[name]})" if name in retired else name
            for name in dict.fromkeys(found) if name not in tools]


def card_section(text):
    """Where the section under CARD_HEADING starts and ends, without its heading."""
    if text.count(CARD_HEADING + "\n") != 1:
        raise Refused(f"{CONTRACT}: '{CARD_HEADING}' must stand there once")
    start = text.index(CARD_HEADING + "\n") + len(CARD_HEADING) + 1
    end = text.find("\n## ", start)
    return start, len(text) if end < 0 else end


def lint(plugin):
    contract, problems = server(), []
    for folder, patterns in ((plugin, SHIPPED), (HERE, CASES)):
        files = sorted({path for pattern in patterns for path in folder.glob(pattern)})
        if not files:
            raise Refused(f"no text to check in {folder}")
        for path in files:
            for name in unknown_names(path.read_text(encoding="utf-8"), contract):
                problems.append(f"{path.relative_to(folder)}: {name} is not a tool the server has")
    text = (plugin / CONTRACT).read_text(encoding="utf-8")
    start, end = card_section(text)
    if text[start:end].strip() != contract["cardInstructions"].strip():
        problems.append(f"{CONTRACT}: the card rules differ from the server's; run `release.py sync`")
    return problems


def sync(plugin):
    path = plugin / CONTRACT
    text = path.read_text(encoding="utf-8")
    start, end = card_section(text)
    path.write_text(f"{text[:start]}\n{server()['cardInstructions'].strip()}\n{text[end:]}", encoding="utf-8")


def versions(plugin):
    found = {path: json.loads((plugin / path).read_text(encoding="utf-8"))["version"] for path in MANIFESTS}
    if len(set(found.values())) == 1:
        return []
    return ["the packages carry different versions: " + ", ".join(f"{path} {version}" for path, version in found.items())]


def released_tree(plugin):
    """The committed content to release. A squash merge gives it another commit but the same tree, so a run stays valid."""
    if git(plugin, "status", "--porcelain"):
        raise Refused(f"{plugin} has uncommitted changes; a run or a release is of a commit")
    return git(plugin, "rev-parse", "HEAD^{tree}")


def case_names():
    names = sorted(path.parent.name for path in (HERE / "evals").glob("*/case.yaml"))
    if not names:
        raise Refused("no test cases beside release.py")
    return names


def cases_tree():
    if git(HERE, "status", "--porcelain", "--", "evals"):
        raise Refused("the test cases have uncommitted changes")
    return git(HERE, "rev-parse", "HEAD:evals")


def failures(result, expected):
    """Why a result of `claude plugin eval` is no passing run of every case; empty when it is one."""
    if result.get("schemaVersion") != 1:
        return [f"result format {result.get('schemaVersion')} is not the one this script reads"]
    problems = []
    if result.get("partial"):
        problems.append(f"the run stopped early ({result.get('partialReason')})")
    cases = {case["name"]: case for case in result.get("cases", [])}
    if missing := sorted(set(expected) - set(cases)):
        problems.append(f"{len(missing)} cases were not run: {', '.join(missing)}")
    for name in sorted(set(cases) & set(expected)):
        runs = cases[name].get("arms", {}).get("with") or []
        if not runs or any(run.get("error") for run in runs):
            problems.append(f"{name}: a run did not finish")
        elif cases[name].get("aggregates", {}).get("score", 0) < 1:
            problems.append(f"{name}: scored {cases[name].get('aggregates', {}).get('score')}, not 1")
    return problems


def record(plugin, result_file):
    tree, cases = released_tree(plugin), cases_tree()
    result = json.loads(pathlib.Path(result_file).read_text(encoding="utf-8"))
    if problems := failures(result, case_names()):
        raise Refused("not a passing run:\n" + "\n".join(problems))
    run = {
        "commit": git(plugin, "rev-parse", "HEAD"),
        "tree": tree,
        "casesTree": cases,
        "cases": len(case_names()),
        "recordedAt": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "claudeVersion": result.get("claudeVersion"),
        "costUsd": result.get("costUsd"),
    }
    path = HERE / "runs" / f"{tree}.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(run, indent=2) + "\n", encoding="utf-8")
    return path


def recorded_run(plugin):
    tree = released_tree(plugin)
    path = HERE / "runs" / f"{tree}.json"
    commit = git(plugin, "rev-parse", "HEAD")
    if not path.exists():
        return [f"no passing test run is recorded for {commit[:10]}"]
    if json.loads(path.read_text(encoding="utf-8"))["casesTree"] != cases_tree():
        return [f"the test cases changed after the run recorded for {commit[:10]}"]
    return []


def main(argv):
    if len(argv) < 2 or argv[0] not in ("lint", "sync", "record", "check") or len(argv) != (3 if argv[0] == "record" else 2):
        raise Refused(__doc__)
    command, plugin = argv[0], pathlib.Path(argv[1]).resolve()
    if command == "sync":
        sync(plugin)
        return
    if command == "record":
        print(f"recorded in {record(plugin, argv[2]).relative_to(HERE)}; commit it to this branch")
        return
    problems = lint(plugin)
    if command == "check":
        problems += versions(plugin) + recorded_run(plugin)
    if problems:
        raise Refused("\n".join(problems))
    print("lint passed" if command == "lint" else "ready to release")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except Refused as refusal:
        raise SystemExit(str(refusal))
