# [Work effectively with Claude Code](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)

## Ask Claude Code for help

- You can directly ask Claude how to use its features, like setting up hooks or structuring `CLAUDE.md`, and it will explain. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- Built‑in commands guide setup: `/init` helps create `CLAUDE.md`, `/agents` helps configure subagents, and `/doctor` checks for common installation issues. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)

## Treat it as a conversation

- You don’t need perfect prompts; start with your goal, see what Claude does, then correct or refine your request. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- If Claude’s first attempt is off, you iterate by pointing out what’s wrong instead of restarting from scratch. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)

## Interrupt and steer

- You can stop Claude at any time by typing a message; it will halt the current path and adjust based on your correction. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)

## Be specific upfront

- More precise prompts (mentioning files, constraints, and desired workflow like “write a failing test first”) reduce back‑and‑forth and often succeed on the first try. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- Vague prompts still work but require more steering from you. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)

## Give Claude something to verify against

- Claude works better when it can check its output against tests, example inputs/outputs, or screenshots of expected UI. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- You’re encouraged to provide test cases or visual references and ask Claude to run tests or compare against the design. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)

## Explore before implementing

- For complex tasks, you should separate analysis from coding, often using plan mode (Shift+Tab twice) so Claude first reads the code and proposes a plan. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- You review and refine that plan, then let Claude implement it, which leads to better, safer changes. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)

## Delegate, don’t dictate

- You should treat Claude like a capable colleague: give context, point to relevant areas (e.g., `src/payments/`), and let it decide which files to read and which commands to run. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
- You avoid micromanaging each step; instead you define the problem and constraints, and Claude handles the detailed workflow. [code.claude](https://code.claude.com/docs/en/how-claude-code-works#work-effectively-with-claude-code)
