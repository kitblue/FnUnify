"""write_changelog 行为测试：手工段不得被覆盖、同日聚合段替换、跨日累积、段落上限。

运行：python -m unittest discover -s scripts/tests -p "test_*.py"
"""
import os
import sys
import tempfile
import unittest

SCRIPTS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, SCRIPTS_DIR)

import aggregate  # noqa: E402


class WriteChangelogTest(unittest.TestCase):
    def setUp(self):
        self._orig = aggregate.CHANGELOG
        self.tmpdir = tempfile.mkdtemp()
        aggregate.CHANGELOG = os.path.join(self.tmpdir, "CHANGELOG.md")

    def tearDown(self):
        aggregate.CHANGELOG = self._orig

    def _read(self):
        with open(aggregate.CHANGELOG, encoding="utf-8") as f:
            return f.read()

    def _write(self, text):
        with open(aggregate.CHANGELOG, "w", encoding="utf-8") as f:
            f.write(text)

    def test_first_write(self):
        aggregate.write_changelog(["## 2026-12-07 聚合更新", "- 应用总数: 414 -> 415"])
        self.assertIn("414 -> 415", self._read())

    def test_manual_block_preserved(self):
        self._write(
            "## 2026-12-07 手工记录\n- 手工条目A\n\n"
            "## 2026-12-07 聚合更新\n- 应用总数: 414 -> 415\n"
        )
        aggregate.write_changelog(["## 2026-12-07 聚合更新", "- 应用总数: 415 -> 416"])
        text = self._read()
        self.assertIn("手工条目A", text, "手工段被覆盖")
        self.assertIn("415 -> 416", text, "新聚合段未写入")
        self.assertNotIn("414 -> 415", text, "同日聚合段未替换")
        self.assertTrue(text.startswith("## 2026-12-07 聚合更新"), "新段未置顶")

    def test_history_across_days(self):
        self._write("## 2026-12-06 聚合更新\n- 应用总数: 413 -> 414\n")
        aggregate.write_changelog(["## 2026-12-07 聚合更新", "- 应用总数: 414 -> 415"])
        text = self._read()
        self.assertIn("2026-12-06 聚合更新", text)
        self.assertIn("414 -> 415", text)

    def test_block_limit(self):
        blocks = ["## 2026-01-%02d 聚合更新\n- x" % (i + 1) for i in range(100)]
        self._write("\n\n".join(blocks) + "\n")
        aggregate.write_changelog(["## 2026-12-07 聚合更新", "- 应用总数: 1 -> 2"])
        text = self._read()
        count = len([b for b in aggregate.split_changelog_blocks(text) if b.strip()])
        self.assertEqual(count, aggregate.CHANGELOG_MAX_BLOCKS)


if __name__ == "__main__":
    unittest.main()
