import re
import unittest

from trendradar.notification.english_labels import _LABELS, to_english_labels


class EnglishLabelTests(unittest.TestCase):
    def test_no_label_grows(self):
        for chinese, english in _LABELS:
            self.assertLessEqual(len(english.encode()), len(chinese.encode()), chinese)

    def test_header_is_fully_english(self):
        text = (
            "<b>[第 1/2 批次]</b>\n\n总新闻： 9 条（新增 0 + 9）\n热榜： 0/0\n"
            "RSS： 9/40（源 11/12）\nAI 分析： 0 + 9\n\n类型： 全天汇总\n时间： 2026-12-28 07:17:00\n"
            "最热话题： Crypto(2)\n\n📰 RSS 订阅统计 (共 9 条)\n\n📌 [1/3] Crypto : 2 条\n\n"
            "更新时间：2026-12-28 07:17:00\nTrendRadar 发现新版本 7.0，当前 6.13"
        )
        result = to_english_labels(text)
        self.assertIsNone(re.search(r"[\u3000-\u9fff\uff00-\uffef]", result), result)
        self.assertLessEqual(len(result.encode()), len(text.encode()))

    def test_linked_headline_is_untouched(self):
        line = '<a href="https://example.org/">时间：5 条</a>'
        self.assertEqual(to_english_labels(line + " <code>(2次)</code>"), line + " <code>(2x)</code>")


if __name__ == "__main__":
    unittest.main()
