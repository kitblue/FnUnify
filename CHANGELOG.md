## 2027-01-02 聚合更新
- 应用总数: 498 -> 500
- 新增 2: hindsight, octop-native

## 2027-01-01 聚合更新
- 应用总数: 500 -> 498
- 移除 2: hindsight, octop-native

## 2026-12-31 聚合更新
- 应用总数: 500 -> 500
- 应用集合无变化（仅字段/版本更新）

## 2026-12-30 聚合更新
- 应用总数: 501 -> 501
- 应用集合无变化（仅字段/版本更新）

## 2026-12-29 聚合更新
- 应用总数: 501 -> 498
- 移除 3: fnmusic-ext, hindsight, octop-native

## 2026-12-28 聚合更新
- 应用总数: 500 -> 501
- 新增 1: haopanu

## 2026-12-27 聚合更新
- 应用总数: 500 -> 500
- 应用集合无变化（仅字段/版本更新）

## 2026-12-26 聚合更新
- 应用总数: 502 -> 502
- 应用集合无变化（仅字段/版本更新）

## 2026-12-25 聚合更新
- 应用总数: 502 -> 501
- 移除 1: fn-siyuan

## 2026-12-24 聚合更新
- 应用总数: 502 -> 502
- 应用集合无变化（仅字段/版本更新）

## 2026-12-23 聚合更新
- 应用总数: 503 -> 503
- 应用集合无变化（仅字段/版本更新）

## 2026-12-22 聚合更新
- 应用总数: 502 -> 501
- 移除 1: octop-native

## 2026-12-21 聚合更新
- 应用总数: 502 -> 502
- 应用集合无变化（仅字段/版本更新）

## 2026-12-20 聚合更新
- 应用总数: 501 -> 501
- 新增 1: nut-webgui
- 移除 1: octop-native

## 2026-12-19 聚合更新
- 应用总数: 500 -> 500
- 应用集合无变化（仅字段/版本更新）

## 2026-12-18 聚合更新
- 应用总数: 500 -> 500
- 应用集合无变化（仅字段/版本更新）

## 2026-12-17 聚合更新
- 应用总数: 500 -> 500
- 应用集合无变化（仅字段/版本更新）

## 2026-12-16 聚合更新
- 应用总数: 500 -> 500
- 应用集合无变化（仅字段/版本更新）

## 2026-12-15 聚合更新
- 应用总数: 497 -> 501
- 新增 4: fnmedia-ext, hindsight, octop-native, zram-manager

## 2026-12-14 聚合更新
- 应用总数: 500 -> 501
- 新增 1: opc-agent

## 2026-12-13 聚合更新
- 应用总数: 499 -> 498
- 移除 1: octop-native

## 2026-12-12 聚合更新
- 应用总数: 504 -> 504
- 应用集合无变化（仅字段/版本更新）

## 2026-12-11 聚合更新
- 应用总数: 502 -> 502
- 新增 1: dailycost
- 移除 1: octop-native

## 2026-12-10 聚合更新
- 应用总数: 502 -> 501
- 移除 1: octop-native

## 2026-12-09 聚合更新
- 应用总数: 501 -> 502
- 新增 1: octop-native

## 2026-12-08 聚合更新
- 应用总数: 502 -> 501
- 移除 1: octop-native

## 2026-12-07 聚合更新
- 应用总数: 503 -> 503
- 应用集合无变化（仅字段/版本更新）

## 2026-12-08 必填字段兜底与去重前显示名校正
- 新增 `scripts/app_overrides.json` 人工校正表：补齐上游缺 `display_name` 的 10 条条目（`nodejs_v22/v24/v26`、`openlist-beta`、`clouddrive`、`yarr`、`adguard`、`tomato`、`golang`、`ech0`，均来自 `Hxido-RXM/FnDepot`）与同类新增条目 `bunjs`，含准确显示名、中文描述与分类
- `aggregate.py` 新增 `ensure_required_fields()`：聚合输出前补全 `display_name` / `desc` / `categories`，修复 FnDepot 客户端「缺少必填字段 xxx.display_name」导致的整条拒收
- `aggregate.py` 新增 `apply_name_overrides()`：去重前按 `force_display_name` 强制校正上游错误显示名，修复 `aaiuh/fnos-apps` 把 `octop-native` 写成 `Octop`、导致「Octop 本地版」与 `octop` 误合并而消失的问题
- 本地聚合结果：503 个应用，`display_name` / `desc` / `version` / `download_url` / `icon_url` / `categories` 覆盖率均 100%
- 单元测试：`scripts/tests/test_required_fields.py`、`scripts/tests/test_name_override_dedup.py`

## 2026-12-07 聚合源扩充：18 → 65（GitHub 搜录 47 个新源）
- `repo_list.txt`：新增 47 个自带 `fnpack.json` 且 schema 可用的第三方源（含 1 个 175 条目的聚合源、若干单应用源）
- 剔除镜像与自身来源：`rockchild2332/fnos-apps-fndepot`（conversun/fnos-apps 镜像）、`kitblue/FnUnify`
- 本地聚合结果：解析成功 65/65 个源，全量条目 921 个，去重后 500 个应用（原 415）

## 2026-12-07 内置条目巡检改为早中晚三次
- `.github/workflows/builtin-update.yml`：schedule 由每日 UTC 00:00 一次改为 UTC 00:00 / 04:00 / 12:00 三次（北京时间 08:00 / 12:00 / 20:00），`workflow_dispatch` 手动触发保留
- 巡检逻辑不变，仍执行 `check_builtin_updates.py --push`；聚合（11:00）、构建发布（15:00）流水线不受影响

## 2026-12-07 aggregate.py 不再覆盖 CHANGELOG 历史
- 原实现以 `open(CHANGELOG, "w")` 整体覆盖，每次聚合都会清空此前所有记录（含手工段）；改为 `write_changelog()`：本次聚合段插入顶部，既有段落全部保留
- 同日聚合段以最新内容替换，不重复堆积；历史段落上限 60 段，防止无限增长
- 单元测试覆盖：手工段保留、同日替换、跨日累积、段落截断

## 2026-12-07 kitblue/fnthird 合并入 FnUnify
- 新增内置源：`builtin_apps.json`（65 条，原 fnthird 子源条目，保留 `_src` 上游溯源）+ `manifests/`（19 个原生 manifest 快照）
- `repo_list.txt`：移除 `kitblue/fnthird`（19 源 → 18 外部源 + 内置条目），不再依赖外部子源
- `aggregate.py`：新增 `load_builtin()`，内置条目与外部源同池去重；移除 fnthird 并发兜底重拉逻辑；fnos-apps 官方镜像豁免扩展至 `kitblue/FnUnify`
- 新增 `scripts/check_builtin_updates.py` 与 `.github/workflows/builtin-update.yml`（检查内置条目上游 Release，追加版本、保留历史）
- 收录口径：有 `fnpack.json` 的自带源直接收录；无自带源的项目经内置条目收录，规则与合并前一致
