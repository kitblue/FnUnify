"""官方应用排除判定测试：同名 fnos-apps fork 不得连坐整组合并条目。

运行：python -m unittest discover -s scripts/tests -p "test_*.py"
"""
import os
import sys
import unittest

SCRIPTS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, SCRIPTS_DIR)

import aggregate  # noqa: E402


class OfficialExcludeTest(unittest.TestCase):
    def test_single_official_mirror_is_excluded(self):
        self.assertTrue(aggregate._all_src_fnos_apps_like("conversun/fnos-apps"))
        self.assertTrue(aggregate._all_src_fnos_apps_like(["latte03/fnos-apps"]))

    def test_mixed_sources_are_not_excluded(self):
        # RustFS 事故回归：镜像 fork 与普通第三方源合并后不得整组剔除
        mixed = ["latte03/fnos-apps", "shuangji66/FnDepot", "tnnevol/fn-os-apps"]
        self.assertFalse(aggregate._all_src_fnos_apps_like(mixed))
        # 原 any 语义保持不变（用于去重加权）
        self.assertTrue(aggregate._is_fnos_apps_like(mixed))

    def test_plain_third_party_not_excluded(self):
        self.assertFalse(aggregate._all_src_fnos_apps_like(["shuangji66/FnDepot"]))
        self.assertFalse(aggregate._all_src_fnos_apps_like(""))
        self.assertFalse(aggregate._all_src_fnos_apps_like([]))

    def test_builtin_source_keeps_entry(self):
        self.assertFalse(aggregate._all_src_fnos_apps_like(["kitblue/fnthird", "conversun/fnos-apps"]))


if __name__ == "__main__":
    unittest.main()
