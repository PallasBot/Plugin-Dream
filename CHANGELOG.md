# 更新日志

本文件依据 git tag 历史整理，版本号遵循[语义化版本](https://semver.org/lang/zh-CN/)。
新提交合入后请在 `## [Unreleased]` 下记录，发布时随版本 tag 归档。

## [4.0.23] - 2026-12-18

- 声明最低支持 Pallas-Bot 4.5.0。

## [4.0.22] - 2026-12-15

- fix(deps): 将 anyio/msgpack/multidict 运行时安全下限写入发布依赖 metadata
- 未做梦时醒梦补充简短提示，帮助与 README 去掉复读/派对插件等实现说明

## [4.0.21] - 2026-09-08

- 帮助菜单中的做梦功能按梦境控制、梦境内容与梦库管理分组显示

## [4.0.20] - 2026-08-14

- refactor(log): 梦库清理运维日志改中文，漂流投递补日志

## [4.0.19] - 2026-08-11

- feat(logging): 补充启动 ready 日志

## [4.0.18] - 2026-08-11

- feat(logging): 统一漂流投递事件文案

## [4.0.17] - 2026-08-11

- feat(logging): 补充做梦会话、漂流投递与梦库清理业务事件日志

## [4.0.16] - 2026-07-26

- feat(llm_tools): 为口令工具补充口语 hints

## [4.0.15] - 2026-07-26

- feat(config): WebUI 配置字段增加 ui_group 分组与 ui_order 排序


## [4.0.14] - 2026-07-26

- fix: 将 handler 用到的 `Bot` / `T_State` 改为运行时导入，避免 NoneBot 依赖注入解析失败导致插件无法加载

## [4.0.13] - 2026-07-25

- feat: 声明群口令 `llm_tools`，供闲聊 selective 工具调用
## [4.0.12] - 2026-07-25

- feat: PluginMetadata.extra 增加 `help_tag`（帮助图分组）

## [4.0.10] - 2026-06-27
- docs(readme): 命令权限默认等级改用中文展示

## [4.0.9] - 2026-06-27
- docs(readme): 「怎么使用」口令统一加行内代码标记

## [4.0.8] - 2026-06-25
- feat(metadata): 补充梦库清理命令冷却声明

## [4.0.7] - 2026-06-24
- feat(knowledge): 声明 knowledge_sources FAQ 供 LLM 注入

## [4.0.6] - 2026-06-19
- docs(assets): 更新头像资源并改用 PyPI 版本徽章
- chore(assets): 更新品牌头像为睡觉场景插画

## [4.0.5] - 2026-06-18
- docs(readme): 统一官方插件卡片模板

## [4.0.4] - 2026-06-18
- docs(readme): 更新官方扩展安装命令

## [4.0.3] - 2026-06-18
- migrate: src.* → pallas.api.* / pallas.product.* / pallas.core.*
- release: bump to 4.0.3 for pallas import migration

## [4.0.2] - 2026-06-18
- docs(readme): 添加 Pallas-Bot hero 图
- chore(release): 4.0.2 同步 README 进 PyPI 包

## [4.0.1] - 2026-06-17
- feat: Pallas-Bot 4.0 官方扩展首包
- fix(build): 修正 hatch wheel 的 src 包路径
- feat(release): PyPI 发版 workflow 与 4.0.1
