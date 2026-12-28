# coding=utf-8
"""English labels for Telegram messages.

The message builder writes its fixed labels in Chinese. This swaps them for
English just before sending. No replacement is longer (in bytes) than the
original, so batches stay within Telegram's size limit.
"""

import re

# Order matters: longer labels come before labels they contain.
_LABELS = [
    ("数据获取失败的平台：", "Failed sources:"),
    ("增量模式下暂无新增匹配的热点词汇", "No new matching headlines"),
    ("当前榜单模式下暂无匹配的热点词汇", "No matching headlines"),
    ("暂无匹配的热点词汇", "No matching headlines"),
    ("本次新增热点新闻", "New headlines"),
    ("独立展示区", "Other sources"),
    ("独立展示：", "Other:"),
    ("（热榜 ", " (hotlist "),
    ("热点词汇统计", "Hot topics"),
    ("热点新闻统计", "Hot topics"),
    ("RSS 订阅统计", "News by topic"),
    ("RSS 本次新增", "New from RSS"),
    ("更新时间：", "Updated:"),
    ("最热话题：", "Top topics:"),
    ("总新闻：", "Headlines:"),
    ("热榜：", "Hotlist:"),
    ("RSS：", "RSS:"),
    ("AI 分析：", "AI used:"),
    ("类型：", "Type:"),
    ("时间：", "Time:"),
    ("全天汇总", "Daily digest"),
    ("当前榜单", "Current"),
    ("增量分析", "New only"),
    ("（新增 ", " (new "),
    ("（平台 ", " (from "),
    ("（源 ", " (src "),
    ("）", ")"),
    ("发现新版本", "update"),
    ("，当前", ", now"),
]


def to_english_labels(text: str) -> str:
    """Translate fixed labels; lines holding a linked headline keep their text."""
    lines = []
    for line in text.split("\n"):
        line = re.sub(r"<code>\((\d+)次\)</code>", r"<code>(\1x)</code>", line)
        if "<a href=" not in line:
            line = re.sub(r"\[第 (\d+/\d+) 批次\]", r"[Part \1]", line)
            line = re.sub(r"\(共 (\d+) 条\)", r"(\1)", line)
            line = re.sub(r"(\d) 条", r"\1", line)
            for chinese, english in _LABELS:
                line = line.replace(chinese, english)
        lines.append(line)
    return "\n".join(lines)
