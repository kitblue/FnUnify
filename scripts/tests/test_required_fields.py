"""必填字段兜底测试：上游残缺条目必须补齐 display_name/desc，避免客户端整条拒收。

事故背景：Hxido-RXM/FnDepot 把应用名只写在 apps 键名上、条目内仅有 releases，
聚合后 display_name 为空，FnDepot 客户端报「缺少必填字段 <key>.display_name」拒收，
该源同步数从 495 掉到 485。

运行：python -m unittest discover -s scripts/tests -p "test_*.py"
"""
import os
import sys
import unittest

SCRIPTS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, SCRIPTS_DIR)

import aggregate  # noqa: E402


class RequiredFieldsTest(unittest.TestCase):
    def test_fallback_from_download_filename_keeps_case(self):
        entry = {"download_url": "https://github.com/Hxido-RXM/FnDepot/releases/download/"
                                 "CloudDrive-1.0.261020/CloudDrive-1.0.261020-x86.fpk"}
        self.assertEqual(aggregate.fallback_display_name("clouddrive", entry), "CloudDrive")

    def test_fallback_from_key_when_no_download(self):
        self.assertEqual(aggregate.fallback_display_name("openlist-beta", {}), "Openlist Beta")

    def test_missing_display_name_and_desc_are_filled(self):
        apps = {
            "nodejs_v26": {"_src": "Hxido-RXM/FnDepot", "appname": "nodejs_v26",
                           "download_url": "https://example.com/x/nodejs_v26-1.0.261022-x86.fpk"},
            "yarr": {"_src": "Hxido-RXM/FnDepot", "appname": "yarr",
                     "download_url": "https://example.com/x/Yarr-1.0.261026-x86.fpk"},
        }
        stats = aggregate.ensure_required_fields(apps)
        self.assertIn("nodejs_v26", stats["display_name"])
        self.assertEqual(apps["yarr"]["display_name"], "Yarr")
        for k, e in apps.items():
            self.assertTrue(str(e.get("display_name") or "").strip(), k)
            self.assertTrue(str(e.get("desc") or "").strip(), k)

    def test_overrides_applied(self):
        apps = {"adguard": {"_src": "Hxido-RXM/FnDepot", "appname": "adguard",
                            "categories": ["系统工具"]}}
        aggregate.ensure_required_fields(apps)
        # 覆盖表存在该键时，名称取人工校正值
        self.assertEqual(apps["adguard"]["display_name"], "AdGuard Home")
        self.assertTrue(apps["adguard"]["desc"])

    def test_existing_display_name_not_overwritten(self):
        apps = {"foo": {"_src": "x/y", "appname": "foo", "display_name": "Foo 原名",
                        "desc": "已有描述"}}
        stats = aggregate.ensure_required_fields(apps)
        self.assertEqual(apps["foo"]["display_name"], "Foo 原名")
        self.assertEqual(apps["foo"]["desc"], "已有描述")
        self.assertNotIn("foo", stats["display_name"])


if __name__ == "__main__":
    unittest.main()
