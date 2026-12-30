# Understand it and build your own

[Start map](../START-HERE.en.md) · [Deutsch](../anleitungen/selber-bauen.md)

This guide offers **Markdown instructions, questions, prompts and acceptance criteria**. It is not a plugin catalog. You do not need to clone a repo or install somebody else's hooks, plugins, skills or executable files. A simple Dot workflow is often enough. If you genuinely need code, use your Dot to define the task and ask Codex or Claude Code to design a small solution **for your own purpose**.

## Do I need an extension at all?

- **One-off task?** Try it in chat first. A checklist or daily log needs neither code nor a plugin.
- **Recurring task?** First see whether an existing feature is enough. A weekly check is not a reason to build a new “Jarvis” stack.
- **A real gap?** Name it in one sentence. For any one extension, ask who maintains it, why it needs the permissions it requests, where the data goes, what it actually costs, and how to remove it. If you cannot answer those questions, do not install it yet.
- **A bundle offers more than you need?** Skip it. A sales page will not tell you everything you need to know about the purpose, access and upkeep of every component. “Private” or “secure” marketing is not a substitute for review.

## If you decide to build something yourself

1. **Describe the problem, not the tool.** What goes in, what should come out, and when should nothing happen?
2. **Limit access.** Which files may it read? Does it need a network, credentials, write access or any side effects? Start without them.
3. **Start with test data.** Ask for an explanation of the draft and each dependency. Review affected files, commands and permissions before running anything.
4. **Verify before expanding.** Test dry-run behavior, a normal case, an error and how to stop it. Do not silently enable background work. If you later decide to use a hook or plugin, review its exact trigger, access and off switch.

Code you generate yourself is not automatically safe. Do not blindly adopt unknown dependencies or instructions found in files and websites. The safest first version has minimal permissions and works with fictional data.

**Optional workshop:** [Build your own Python folder check](../beispiele/python-ordnercheck/README.en.md). It gives you a brief and test cases, not a ready-made script. You do not need it for a basic Dot workflow.

**For recurring workflows:** [Develop your own skills](../methoden/README.en.md#develop-your-own-skills).
