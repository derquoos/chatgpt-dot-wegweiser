# Python demo: detect new Markdown files

[Guide](../../README.en.md) · [Deutsch](README.md)

A small example of a background job you can first run **manually**. The script reports newly added Markdown filenames in a demo folder you provide. It does not read their contents, scan subdirectories, follow symlinks or use the network. It writes nothing by default. Only `--save` stores a filename list in the demo folder as the baseline for the next run.

## Try it

1. Use Python 3.9 or later and create a **new, empty demo folder**. Add a fictional file such as `one.md`. Don't use real work files.
2. In a terminal at the repo root, run `python3 beispiele/python-ordnercheck/ordnercheck.py /path/to/demo-folder`. Expect `baseline: true`, `state_saved: false` and no modifications.
3. Repeat with `--save`. This creates `.dot-demo-state.json` in the demo folder without marking existing files as new.
4. Add `two.md`, then repeat **without** `--save`. Expect `new_files` to include `two.md`. If that's correct, repeat with `--save` to accept the new baseline. The list is then empty until something else is added.

The check tracks filenames, not content. A rename counts as a new name. A file returning after a saved snapshot without it counts as new again. On some systems the Python command is `python` rather than `python3`.

## From demo to background job

Give Codex on your computer the demo folder and script. Ask it to explain the read and write boundaries and show a dry run. Set a schedule **only after you review the test**, with one run at the intended time, a log, and a clear way to turn it off. This demo installs no scheduler and sends nothing. A local job needs its computer available when it runs; a cloud job needs an expressly accessible cloud source rather than an inaccessible local folder.

Start with a harmless finding rather than attaching production folders, email or side effects.
