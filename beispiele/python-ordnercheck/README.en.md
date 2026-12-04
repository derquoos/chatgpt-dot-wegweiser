# Workshop: build your own Python folder check

[Guide](../../README.en.md) · [Deutsch](README.md)

No download or installation: use this brief to design your own solution in Codex or Claude Code. Use a dedicated test folder with fictional files.

> Design a small local folder check using Python's standard library. Report new Markdown filenames compared with a named test list. Read names directly inside the demo folder I select, not file contents, subdirectories or symlinks. No network. Write nothing by default. Show me the draft and tests before creating anything or running code. No schedule, installation or messages.

| Test | Expected result |
| --- | --- |
| The list contains `old.md`; the folder has `old.md` and `new.MD` | Only `new.MD` is reported as new. |
| A subdirectory, symlink or non-Markdown file is added | No new match; none is followed. |
| The folder is missing or unreadable | A clear error and no file changes. |
| Preview with no write approval | Files remain unchanged, including on a repeat run. |

After a successful manual trial, decide whether an explicitly approved saved baseline or schedule is even useful. See [build your own](../../guides/build-your-own.md).
