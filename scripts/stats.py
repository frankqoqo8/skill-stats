#!/usr/bin/env python3
"""
Skill Stats Tracker
Tracks and analyzes OpenClaw skill usage
"""

import json
import os
from datetime import datetime, timedelta
from pathlib import Path

STATS_FILE = Path.home() / ".openclaw" / ".skill-usage" / "stats.json"

# Tool to skill mapping
TOOL_TO_SKILL = {
    "exec": "shell",
    "web_search": "search",
    "web_fetch": "web",
    "browser": "browser",
    "read": "file",
    "write": "file",
    "edit": "file",
    "message": "messaging",
    "pdf": "document",
    "tts": "tts",
    "nodes": "device",
    "canvas": "canvas",
    "memory_search": "memory",
    "memory_get": "memory",
}

def load_stats():
    """Load existing stats"""
    STATS_FILE.parent.mkdir(parents=True, exist_ok=True)
    if STATS_FILE.exists():
        with open(STATS_FILE) as f:
            return json.load(f)
    return {"skills": {}, "last_updated": None}

def save_stats(stats):
    """Save stats to file"""
    stats["last_updated"] = datetime.now().isoformat()
    with open(STATS_FILE, "w") as f:
        json.dump(stats, f, indent=2)

def track_usage(skill_name: str):
    """Track a skill usage"""
    stats = load_stats()
    if skill_name not in stats["skills"]:
        stats["skills"][skill_name] = {"count": 0, "first_used": None, "last_used": None}
    
    stats["skills"][skill_name]["count"] += 1
    now = datetime.now().isoformat()
    if not stats["skills"][skill_name]["first_used"]:
        stats["skills"][skill_name]["first_used"] = now
    stats["skills"][skill_name]["last_used"] = now
    
    save_stats(stats)
    print(f"✓ Tracked: {skill_name}")

def show_stats(days: int = None, skill_name: str = None):
    """Show usage statistics"""
    stats = load_stats()
    
    if skill_name:
        if skill_name in stats["skills"]:
            s = stats["skills"][skill_name]
            print(f"\n📊 {skill_name} 使用统计")
            print(f"   使用次数: {s['count']}")
            print(f"   首次使用: {s.get('first_used', 'N/A')}")
            print(f"   最后使用: {s.get('last_used', 'N/A')}")
        else:
            print(f"未找到技能: {skill_name}")
        return
    
    # Show all stats
    print("\n📊 Skill 使用统计")
    print("-" * 50)
    
    sorted_skills = sorted(
        stats["skills"].items(),
        key=lambda x: x[1]["count"],
        reverse=True
    )
    
    for name, data in sorted_skills:
        print(f"  {data['count']:4d}x  {name}")
    
    print("-" * 50)
    print(f"总计: {sum(s['count'] for _, s in stats['skills'].items())} 次")

def main():
    import sys
    args = sys.argv[1:]
    
    if not args or args[0] in ["--help", "-h"]:
        print("Usage: skill-stats [skill-name] [--days N]")
        print("  skill-name: 查看特定技能统计")
        print("  --days N:   显示最近N天统计")
        return
    
    if args[0] == "--days":
        show_stats(days=int(args[1]))
    else:
        show_stats(skill_name=args[0] if args else None)

if __name__ == "__main__":
    main()
