# skill-stats

Track OpenClaw skill usage statistics.

## 安装

```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/frankqoqo8/skill-stats.git
```

## 使用方法

```bash
# 查看所有统计
python3 skill-stats/scripts/stats.py

# 查看特定技能
python3 skill-stats/scripts/stats.py web_search
```

## 功能

- 统计技能使用次数
- 记录首次/最后使用时间
- 按使用频率排序

## 示例输出

```
📊 Skill 使用统计
----------------------------------------
    15x  web_search
    12x  exec
     8x  github
     5x  browser
     3x  tts
----------------------------------------
总计: 43 次
```

## 技术栈

- Python 3
- JSON 数据存储

## 许可证

MIT
