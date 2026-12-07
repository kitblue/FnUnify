## 2026-12-07 内置条目巡检改为早中晚三次
- `.github/workflows/builtin-update.yml`：schedule 由每日 UTC 00:00 一次改为 UTC 00:00 / 04:00 / 12:00 三次（北京时间 08:00 / 12:00 / 20:00），`workflow_dispatch` 手动触发保留
- 巡检逻辑不变，仍执行 `check_builtin_updates.py --push`；外聚合/构建流水线（11:00 聚合、15:00 发布）不受影响

## 2026-12-07 kitblue/fnthird 合并入 FnUnify
- 新增内置源：`builtin_apps.json`（65 条，原 fnthird 子源条目，保留 `_src` 上游溯源）+ `manifests/`（19 个原生 manifest 快照）
- `repo_list.txt`：移除 `kitblue/fnthird`（19 源 → 18 外部源 + 内置条目），不再依赖外部子源
- `aggregate.py`：新增 `load_builtin()`，内置条目与外部源同池去重；移除 fnthird 并发兜底重拉逻辑；fnos-apps 官方镜像豁免扩展至 `kitblue/FnUnify`
- 新增 `scripts/check_builtin_updates.py` 与 `.github/workflows/builtin-update.yml`（每日 08:00 检查内置条目上游 Release，追加版本、保留历史）
- 收录口径：有 `fnpack.json` 的自带源直接收录；无自带源的项目经内置条目收录，规则与合并前一致

## 2026-12-07 聚合更新
- 应用总数: 415 -> 415
- 应用集合无变化（仅字段/版本更新）
