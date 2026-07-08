# Workspace

This is where the actual site content/code would live — pages, data, assets. The agent system in
`agents/` and `.claude/skills/` operates on whatever's in here; it's kept separate from the
system itself so the system can be reused or version-controlled independently of the content.

`example-content/rules-fouls-sample.md` shows one example of content the system is designed to
produce and check — see it alongside the eval cases in `evals/` to see the pipeline end to end.
