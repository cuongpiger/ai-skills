# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Purpose

This repo is a learning/demo project exploring the Claude Code skills system — reusable slash-command prompts that guide Claude's behavior for specific tasks.

## Skills System

Skills live in `.claude/skills/<skill-name>/SKILL.md` (project-level) or `~/.claude/skills/` (global). Each skill is a Markdown file with a YAML frontmatter block:

```yaml
---
name: skill-name
description: When to trigger this skill
---
```

Trigger a skill in Claude Code with `/skill-name` or via the `Skill` tool.

## Available Project Skills

| Skill         | Path                                  | Purpose                                        |
| ------------- | ------------------------------------- | ---------------------------------------------- |
| `review-code` | `.claude/skills/review-code/SKILL.md` | Code review: bugs, performance, best practices |
| `debug-code`  | `.claude/skills/debug-code/SKILL.md`  | Systematic debugging workflow                  |

## Adding New Skills

1. Create `.claude/skills/<name>/SKILL.md`
2. Add YAML frontmatter with `name` and `description`
3. Write the skill prompt body in Markdown
4. Trigger with `/name` in Claude Code

## Running the Demo File

```bash
python review_code_test.py
```

`review_code_test.py` is a standalone BST implementation used as a test subject for the review-code and debug-code skills.
