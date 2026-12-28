import unittest

from trendradar.notification.splitter import split_content_into_batches


class TelegramAiFirstTests(unittest.TestCase):
    ORDER = ["ai_analysis", "rss", "hotlist"]

    def split(self, rss, channel="telegram", ai="<b>AI</b> summary"):
        report = {"stats": [], "new_titles": [], "failed_ids": []}
        return split_content_into_batches(
            report, channel, ai_content=ai, rss_items=rss, region_order=self.ORDER, max_bytes=3900)

    def rss(self):
        title = {"title": "Headline", "source_name": "Feed", "url": "", "mobile_url": "",
                 "ranks": [], "rank_threshold": 3, "time_display": "", "count": 1}
        return [{"word": "Topic", "count": 1, "titles": [title]}]

    def test_summary_is_alone_in_first_message(self):
        batches = self.split(self.rss())
        self.assertEqual(len(batches), 2)
        self.assertIn("summary", batches[0])
        self.assertNotIn("Headline", batches[0])
        self.assertIn("Headline", batches[1])
        self.assertNotIn("summary", batches[1])

    def test_no_empty_message_when_there_is_no_news(self):
        self.assertEqual(len(self.split(None)), 1)

    def test_no_empty_message_without_summary(self):
        self.assertEqual(len(self.split(self.rss(), ai=None)), 1)

    def test_other_channels_unchanged(self):
        self.assertEqual(len(self.split(self.rss(), channel="slack")), 1)


if __name__ == "__main__":
    unittest.main()
