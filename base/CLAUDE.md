## Compact Instructions

When the conversation context is compacted (summarized to save tokens), Claude may lose detailed session history. These practices ensure continuity and effectiveness:

- **State intent explicitly**: Open each session with a clear goal. Don't rely on Claude inferring context from prior messages that may have been compacted.
- **Repeat key constraints**: If a constraint matters (e.g., "never auto-commit", "use bun not npm"), re-state it when starting a new session or task.
- **Use CLAUDE.md for durable rules**: Anything that should survive compaction belongs in CLAUDE.md or a memory file, not just in chat. Ephemeral preferences get lost; persistent ones go in files.
- **Avoid implicit state**: Don't refer to "the file we were editing" or "the approach we discussed" without naming them explicitly. After compaction, that context is gone.
- **Keep instructions atomic**: Each instruction should be self-contained and actionable. Avoid instructions that only make sense in light of earlier conversation.
- **Prefer nouns over pronouns**: Say "edit `src/auth/login.ts`" rather than "edit that file". Pronouns lose their referent after compaction.
- **Summarize before long tasks**: Before starting a multi-step task, briefly summarize the goal and constraints. This acts as a compact-safe anchor for the entire session.
- **Use `/compact` deliberately**: Trigger manual compaction at natural breakpoints (e.g., after completing a feature), not mid-task. Compacting mid-task discards working context.
