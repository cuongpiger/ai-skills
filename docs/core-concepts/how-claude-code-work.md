Here are the main ideas from this page that are worth remembering. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)

## 1. How the agent works

- Claude follows an **agentic loop**: gather context → take action → verify results, repeating until the task is done. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- You stay in the loop: you can interrupt anytime, correct, or redirect the plan instead of starting over. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- The loop is powered by models (reasoning) plus tools (actions like reading, editing, running commands). [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)

## 2. What Claude can do and access

- Built‑in tools cover five big areas: file operations, search, execution (shell, tests, git), web, and code intelligence (jump to definitions, find references, etc.). [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- When you run `claude` in a directory, it can access your project files, terminal commands, git state, CLAUDE.md, auto memory (MEMORY.md), and any extensions like MCP, skills, subagents, or Chrome. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- This lets it work across your whole codebase (search, read, edit, run tests, even commit) instead of only seeing the current file. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)

## 3. Sessions, branches, and context

- Each conversation is a **session** tied to a directory; sessions are independent but can share long‑term knowledge via CLAUDE.md and auto memory. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- You can resume (`--continue`, `--resume`) or **fork** sessions (`--fork-session`) to try different approaches without losing history. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- The **context window** holds chat, code, outputs, skills, and instructions; when it fills up, Claude compacts automatically, so persistent rules should live in CLAUDE.md, not just in chat. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- Use `/context`, `/compact`, and `/mcp` to see and manage what’s consuming context. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)

## 4. Safety: checkpoints and permissions

- Every file edit is checkpointed; press `Esc` twice to rewind local code changes within the session. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- Checkpoints do not cover external side effects (e.g. databases, deployments), which is why Claude asks before running risky commands. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- Permission modes: Default (ask before edits/commands), Auto‑accept edits (no prompt for edits), Plan mode (read‑only, plan first). Switch with `Shift+Tab`. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- You can pre‑allow safe commands (like `npm test`) in `.claude/settings.json`. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)

## 5. How to work effectively with Claude Code

- Treat it as a **conversation**: start with a rough request, then refine and correct instead of rewriting the whole prompt. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- Be specific upfront: mention paths, constraints, and what you expect (tests first, patterns to follow, etc.) to reduce back‑and‑forth. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- Give things to verify against: tests, expected outputs, or screenshots so it can check its own work. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- For complex tasks, **explore before implementing**: use plan mode to analyze and draft a plan, then execute. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- Delegate rather than micro‑managing: describe the problem, relevant areas, and goals; let Claude decide which files to read and which commands to run. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- Use `/init`, `/agents`, and `/doctor` when you need help setting up CLAUDE.md, subagents, or diagnosing issues. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)

If you tell me what kind of work you mainly do (e.g. web backend, mobile, data), I can turn this into a tiny personal checklist for your typical workflow.
