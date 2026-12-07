# FnUnify

面向飞牛 fnOS 的第三方应用聚合源与定制版应用商店。聚合 65 个第三方源，并内置原生 manifest / 独立应用条目（原自有子源 `kitblue/fnthird` 已合并入本仓库），去重后收录 **500** 个应用（默认排除 fnOS 官方商店已收录应用）。

## 这是什么

- **聚合源（数据层）**：维护 `repo_list.txt` 源清单，每日抓取各源 `fnpack.json`，去重、校验、归一化后合并为一份符合 FnDepot 外部应用源 V2 规范的 `fnpack.json`。
- **定制版商店（应用层）**：基于开源 [Blue-Mink/FnDepot](https://github.com/Blue-Mink/FnDepot) 定制构建的 `fndepot` 应用包，安装后自动预置聚合源，开箱即用。

## 快速开始

**方式一：安装定制版（推荐）**

1. 从 [Releases](https://github.com/kitblue/FnUnify/releases) 下载最新 `fndepot_unify_*.fpk`。
2. 在飞牛 fnOS 应用中心以"手动安装"方式上传安装。
3. 首次启动自动同步聚合源，即可浏览全部应用。

**方式二：手动添加聚合源**

适用于支持 V2 的 FnDepot 客户端（v0.0.7 以上）：

- 源地址：`https://raw.githubusercontent.com/kitblue/FnUnify/main/fnpack.json`
- 触发一次源同步即可加载。

## 聚合源清单（repo_list.txt · 65 个）

`shuangji66/FnDepot`、`RROrg/fn-apps`、`Brian099/FnDepot`、`yuexps/FnDepot`、`cmbya/FnDepot`、`magiccode1412/FnDepot`、`Kasbuky-sudo/FnDepot`、`conversun/fnos-apps`（官方源）、`EWEDLCM/FnDepot`、`tnnevol/fn-os-apps`、`hbestm/FnDepot`、`jiankujidu/Store`、`IMGZCQ/FnDepot`、`MisiteQ/FnDepot`、`moxyis/FnDepot`，以及自有项目源 `kitblue/FanControlServerApp`、`kitblue/cloudlink-finder`、`kitblue/onesite`。

> 原自有子源 `kitblue/fnthird` 已合并入本仓库，不再作为独立外部源列出，其 65 条应用条目转为内置条目（见下节）。

> 本批（2026-12-07）由 GitHub 全量搜录新增 **47 个源**（原 18 源扩充至 65 源），完整清单以 `repo_list.txt` 为准；聚合后应用数由 415 增至 500。

## 内置条目（原 fnthird 已合并）

原 `kitblue/fnthird` 子源职责整体并入本仓库，用于承接两类**没有自带源**的飞牛应用，使其仍能被第三方应用商店收录：

| 类型 | 判定 | 落地方式 |
|---|---|---|
| 原生 manifest 应用 | 上游项目只有 `manifest`，无 `fnpack.json` | manifest 快照存 `manifests/<owner>-<repo>/manifest.json`，条目本体写入 `builtin_apps.json` |
| 独立应用索引条目 | 已发布 fpk 但无自带源仓库 | 直接写 `builtin_apps.json`，条目保留 `_src` 指向上游仓库 |

- 内置条目与外部源条目同池去重，`_src` 溯源一律指向上游真实仓库，不改变原仓库本体。
- 版本更新由 `.github/workflows/builtin-update.yml` 每日检查上游 Release，新版本**追加**到 `releases`，历史版本永久保留。
- 收录标准：已发布到飞牛 fnOS 第三方应用中心；原生 manifest 项目需有可读取 manifest；独立应用需有完整下载信息（`download_url` / `sha256` / `size`）；项目活跃、非僵尸仓库。

**新增一个无自带源的项目**：

1. 原生 manifest 应用：把上游 manifest 存到 `manifests/<owner>-<repo>/manifest.json`，并在 `builtin_apps.json` 的 `apps` 中加入条目（含 releases 下载信息）。
2. 独立应用：直接在 `builtin_apps.json` 的 `apps` 中加入完整条目，保留 `_src`。
3. 提交推送；下次聚合自动并入 `fnpack.json`。

## 主要能力

- **大规模聚合**：18 个源 + 内置条目统一归一化为 FnDepot V2 格式（兼容 V1 与 `apps.json` 包装层）。
- **去重与溯源**：按应用显示名去重并保留数据最完整条目，同名不同源以 `_fork_of` 标记、`_src` 保留多来源。
- **官方不重复**：默认排除 fnOS 官方商店已收录应用。
- **独立应用承接**：FanControlServerApp 等自有项目由聚合源直引；无自带 `fnpack.json` 的原生 manifest 项目与独立应用，由本仓库内置条目（`builtin_apps.json` + `manifests/`）收录。
- **全自动发布**：GitHub Actions 每日聚合、构建并发布定制版；上游发新版本自动提醒。

## 自动化与发版

- **每日流水线**（北京时间）：11:00 聚合源（`aggregate.py`，有变化自动提交）；15:00 构建并发布定制版（`sync_fndepot.py --publish`）。
- **内置条目更新**（北京时间 08:00 / 12:00 / 20:00，早中晚各一次）：`check_builtin_updates.py --push` 检查内置条目上游 Release，追加新版本（历史版本保留）。
- **上游检查**：每日检查上游 Blue-Mink/FnDepot 新版本并创建提醒 Issue。
- **发版策略**：定制版采用"上游版本 - 1"策略（如 `0.6.6 → 0.6.5`），保证客户端总能验证升级路径；同名 release 已存在时先删后建，幂等发布。

## 文件速览

| 路径 | 作用 |
|---|---|
| `repo_list.txt` | 第三方源清单 |
| `official_apps.txt` | 官方应用排除清单 |
| `fnpack.json` | 聚合产物（FnDepot V2 源清单） |
| `builtin_apps.json` | 内置应用条目（原 fnthird 收录的无自带源项目） |
| `manifests/` | 内置条目对应的上游原生 manifest 快照 |
| `assets/app-placeholder.png` | 图标缺失占位图 |
| `scripts/aggregate.py` | 聚合主脚本 |
| `scripts/sync_fndepot.py` | 定制版同步/构建/发布脚本 |
| `scripts/transform_to_v2.py` | V1 → V2 转换器 |
| `scripts/update_official_apps.py` | 官方排除清单同步 |
| `scripts/check_builtin_updates.py` | 内置条目上游 Release 更新检查（追加新版本并推送） |
| `build_work/src/` | 定制版应用包源码（manifest、回调、i18n） |
| `.github/workflows/` | CI 流水线 |

## 注意事项

- 聚合源为 FnDepot V2 格式，需客户端 v0.0.7 以上。
- `seed_fnunify.sh` 仅新增/更新应用，绝不删除用户手动添加的源。
- 聚合按应用显示名去重，不会因去重丢失可用版本。
- 聚合或构建失败时，CI 自动创建 `[CI失败]` Issue。

## 贡献

欢迎通过 Pull Request 补充第三方源（追加到 `repo_list.txt`）或改进聚合逻辑。

## 免责声明

本项目仅聚合第三方来源的应用元数据，所有应用版权归各自作者所有；聚合不修改任何上游代码，安装与使用第三方应用的风险由用户自行承担。
