"""验证「去重前强制校正显示名」不会让不同应用被误合并（octop / octop-native 事故回归）。

背景：aaiuh/fnos-apps 的 octop-native 条目 display_name 误写为 Octop，
去重时与独立的 octop（JaxSupero/FnDepot）被归并成一条，Octop 本地版从产物中消失。
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import aggregate as A  # noqa: E402


def _entry(appname, display_name, src, maintainer=None):
    e = {"appname": appname, "display_name": display_name, "_src": src, "_direct": True}
    if maintainer:
        e["maintainer"] = maintainer
    return e


class TestForceDisplayName(unittest.TestCase):
    def test_force_override_rewrites_wrong_name(self):
        apps = {"octop-native": _entry("octop-native", "Octop", "aaiuh/fnos-apps")}
        fixed = A.apply_name_overrides(apps)
        self.assertIn("octop-native", fixed)
        self.assertEqual(apps["octop-native"]["display_name"], "Octop 本地版")

    def test_force_override_idempotent(self):
        apps = {"octop-native": _entry("octop-native", "Octop 本地版", "JaxSupero/FnDepot")}
        self.assertEqual(A.apply_name_overrides(apps), [])
        self.assertEqual(apps["octop-native"]["display_name"], "Octop 本地版")

    def test_no_override_entry_untouched(self):
        apps = {"something-else": _entry("something-else", "Upstream Name", "x/y")}
        self.assertEqual(A.apply_name_overrides(apps), [])
        self.assertEqual(apps["something-else"]["display_name"], "Upstream Name")


class TestNoFalseMerge(unittest.TestCase):
    def test_octop_and_native_stay_separate(self):
        apps = {
            "octop": _entry("octop", "Octop", "JaxSupero/FnDepot", maintainer="TencentCloud"),
            "octop-native": _entry("octop-native", "Octop", "aaiuh/fnos-apps"),
            "fn-octop": _entry("fn-octop", "Octop", "tnnevol/fn-os-apps"),
        }
        A.apply_name_overrides(apps)
        out = A.dedup_apps(apps)
        self.assertIn("octop-native", out, f"octop-native 被误合并，产物键: {sorted(out)}")
        self.assertIn("octop", out)
        self.assertEqual(out["octop-native"]["display_name"], "Octop 本地版")

    def test_without_override_merge_reproduces_bug(self):
        """对照：不做强制校正时，本用例应复现合并（说明修复确有作用）。"""
        saved = dict(A._APP_OVERRIDES)
        try:
            A._APP_OVERRIDES.pop("octop-native", None)
            apps = {
                "octop": _entry("octop", "Octop", "JaxSupero/FnDepot", maintainer="TencentCloud"),
                "octop-native": _entry("octop-native", "Octop", "aaiuh/fnos-apps"),
            }
            A.apply_name_overrides(apps)
            out = A.dedup_apps(apps)
            self.assertNotIn("octop-native", out)
        finally:
            A._APP_OVERRIDES.clear()
            A._APP_OVERRIDES.update(saved)


if __name__ == "__main__":
    unittest.main(verbosity=2)
