# Equibles plugin test cases and release checks

Test cases for the Equibles skill and the checks a release passes, kept on this branch so the published plugin on `main` holds only what it needs to run.

- `evals/`: the test cases.
- `mcp-contract.json`: the server's tool names, its retired names with the tool that answers for each, and its card rules. It is copied from the server's repository, which generates it; never edit it here.
- `release.py`: refuses a tool name the server lacks, card rules that differ from the server's, different versions in the two packages, and a commit with no recorded passing test run. `python3 -m unittest test_release` tests it.
- `runs/`: one file per recorded passing run, named after the content it ran on.

Check out `main` and this branch side by side. `<plugin>` is the `main` checkout and `<checks>` this one.

## Change the plugin's text

    python3 -I <checks>/release.py lint <plugin>

After the server's tools or card rules change, copy its new `mcp-contract.json` here, run `python3 -I <checks>/release.py sync <plugin>` to rewrite the card rules, and fix the names the lint reports.

## Release

Merging a version change to `main` releases it to the Claude directory, so finish these steps on the pull request first.

1. Set the same new version in `.claude-plugin/plugin.json` and `.codex-plugin/plugin.json`, above both current ones, and commit.
2. Run every case from that commit (`main` ignores `evals/`). Each run is a paid model call against the live tools, and by default every case runs three times with the plugin and three times without it.

       cp -r <checks>/evals <plugin>/
       cd <plugin> && claude plugin eval . --mocks off --allow-tools "mcp__plugin_equibles_equibles__*" --json /tmp/result.json

3. Record it: `python3 -I <checks>/release.py record <plugin> /tmp/result.json`, then commit `runs/` to this branch. A result that stopped early, left a case out or failed one is refused.
4. `python3 -I <checks>/release.py check <plugin>` answers `ready to release`. The pull request runs the same check.

A run belongs to the exact content it ran on: any later change of the plugin or of the test cases needs a new one, while a squash merge of the same content keeps it.
