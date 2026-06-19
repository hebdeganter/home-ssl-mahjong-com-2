from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

# 示例数据：相关 URL 与关键词（仅用于演示）
SAMPLE_URL = "https://home-ssl-mahjong.com"
SAMPLE_KEYWORDS = ["麻将胡了", "麻将技巧", "胡牌规则", "日本麻将"]

@dataclass
class KeywordNote:
    """表示一条关键词笔记的数据结构"""
    keyword: str
    note: str
    url: Optional[str] = None
    tags: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)

    def formatted_entry(self) -> str:
        """生成格式化的笔记条目文本"""
        lines = [
            f"关键词：{self.keyword}",
            f"笔记  ：{self.note}",
        ]
        if self.url:
            lines.append(f"链接  ：{self.url}")
        if self.tags:
            tags_str = ", ".join(self.tags)
            lines.append(f"标签  ：{tags_str}")
        lines.append(f"时间  ：{self.created_at.strftime('%Y-%m-%d %H:%M')}")
        return "\n".join(lines)

    def short_summary(self, max_note_length: int = 30) -> str:
        """返回简短摘要，笔记超长则截断"""
        truncated_note = self.note if len(self.note) <= max_note_length else self.note[:max_note_length] + "…"
        return f"[{self.keyword}] {truncated_note}"


def display_notes(notes: List[KeywordNote], title: str = "关键词笔记列表") -> None:
    """打印所有笔记的完整信息"""
    print(f"\n{'=' * 40}")
    print(f"  {title}")
    print(f"{'=' * 40}")
    for idx, note in enumerate(notes, start=1):
        print(f"\n--- 笔记 {idx} ---")
        print(note.formatted_entry())


def get_summaries(notes: List[KeywordNote]) -> List[str]:
    """返回所有笔记的摘要列表"""
    return [note.short_summary() for note in notes]


def main():
    """主函数：创建示例笔记并演示输出"""
    notes = [
        KeywordNote(
            keyword="麻将胡了",
            note="研究麻将胡牌的各种可能性，包括清一色、混一色等常见胡牌模式。",
            url=SAMPLE_URL,
            tags=["麻将", "胡牌", "规则"]
        ),
        KeywordNote(
            keyword="麻将技巧",
            note="舍牌策略与听牌选择，提高胡牌概率。",
            url=SAMPLE_URL,
            tags=["策略", "进阶"]
        ),
        KeywordNote(
            keyword="胡牌规则",
            note="标准日本麻将中的胡牌条件：必须有一组雀头，其余为面子。",
            url=SAMPLE_URL,
            tags=["规则", "日本麻将"]
        ),
        KeywordNote(
            keyword="日本麻将",
            note="日本麻将的番种计算方式以及役满判定。",
            tags=["日本", "番种"]
        ),
    ]

    # 完整展示所有笔记
    display_notes(notes, "麻将学习笔记")

    # 打印简短摘要
    print("\n" + "=" * 40)
    print("  笔记摘要")
    print("=" * 40)
    for summary in get_summaries(notes):
        print(f"  • {summary}")


if __name__ == "__main__":
    main()