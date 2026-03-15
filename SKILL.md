---
name: skill-stats
description: >
  Track and analyze OpenClaw skill usage statistics. Use when:
  - User asks about skill usage
  - User wants to know which skills are most used
  - User wants to see usage trends over time
  - Tracking adoption of newly installed skills
---

# Skill Stats Tracker

This skill tracks and analyzes OpenClaw skill usage.

## Usage

```bash
# View all skill usage stats
skill-stats

# View specific skill usage
skill-stats <skill-name>

# View usage for specific period
skill-stats --days 7
skill-stats --days 30
```

## How It Works

The skill tracks skill usage by monitoring:
- Tool invocations (exec, web_search, browser, etc.)
- Skill-specific CLI commands
- Skill activation triggers

## Output Format

Shows:
- Total invocations per skill
- Usage trends (daily/weekly/monthly)
- Most used skills ranking
- Time since last use

## Data Storage

Usage data is stored in:
`~/.openclaw/.skill-usage/stats.json`

Update the stats file after each skill use by appending to the JSON.
