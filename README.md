# The Prompt System That Unlocks Claude Code

Claude Code has a official way to do reusable prompts rather than keeping a prompts.md file.

There are three main pieces that matter in practice.

## 1. Skills (Slash Commands)

Skills are reusable prompts you trigger like a command.

They live in: `~/.claude/skills/`
Each skill is a `.prompt` file
You trigger it with: `/skill-name`
Example: create a review skill.`

File: `~/.claude/skills/review.prompt`

## 2. Project Specific Prompts with CLAUDE.md

`CLAUDE.md` lives in your project root and gets auto loaded when you work in that directory.

This is where you put repo rules like:

Use TypeScript
Follow ESLint rules
Keep controllers thin and move logic to services
Write tests for features
Here is a practical NestJS flavored example:

## 3. Personal Memory with MEMORY.md

There is also a persistent memory file that can carry across conversations for a specific project:

`~/.claude/projects/<project-path>/memory/MEMORY.md`

This is where you can keep notes like:

We use Prisma
We deploy on AWS
Prefer this folder structure
Do not change public endpoints without updating clients
I treat MEMORY.md like a tiny notebook that keeps Claude from forgetting how my project works.
