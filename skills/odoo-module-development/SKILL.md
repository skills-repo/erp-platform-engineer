---
name: odoo-module-development
description: >-
  Odoo ERP 模块工程：模型与 ORM 字段、@api 装饰器、XML 视图继承（xpath）、ACL 与记录规则、
  QWeb 报表、OWL 组件、N+1 与计算字段性能治理、模块迁移脚本；把"能跑起来的模块"升级为
  结构清晰、权限闭合、可升级、可测试的 Odoo addon。
  触发词："Odoo"、"odoo 模块"、"__manifest__.py"、"ORM"、"xpath 继承"、"ir.model.access"、"QWeb"、"OWL"。
source:
  type: derived
  repo: mindrally/skills
  path: odoo-development/SKILL.md
  version: 1.0.0
  updated: 2026-10-08
  upstream: https://github.com/Mindrally/skills/blob/main/odoo-development/SKILL.md
  derives_from: "改编自 mindrally/skills 的 odoo-development（skills.sh odoo-development 2524 / python-odoo-cursor-rules 856 installs，Apache-2.0，2026-10-08 活跃）与 unclecatvn/agent-skills 的 odoo-19.0（2144 installs，MIT，2026-10-22 活跃，含 18 篇版本指南的索引与 v19 装饰器/迁移约定）：保留 ORM/装饰器/视图继承/权限/国际化/性能分层与 v19 版本要点，本地化重写并补模块骨架决策树、升级钩子检查清单与评审清单。"
metadata:
  author: skills-repo
  category: 企业应用工程
  difficulty: 进阶
  version: 1.0.0
---

# Odoo 模块工程

> 好模块的边界在 `__manifest__.py` 就定下了：依赖、数据文件、权限、升级钩子写清楚，后面才不会靠控制台手点补洞。

## 何时使用

- 新建 Odoo addon，规划 models / views / controllers / data / security / i18n 分层
- 定义模型字段、计算字段与 `@api.depends` / `@api.constrains` / `@api.onchange`
- 用 `<xpath>` 继承既有视图，或排查继承定位失败
- 配置 `ir.model.access.csv` 与记录规则，审计越权读写
- 编写 QWeb 报表、自动动作、定时任务，或引入 OWL 组件
- 模块跨大版本升级，编写 pre / post / end 迁移脚本

## 核心原则（来自上游，本地化表述）

1. **约定优于配置**：目录、命名、XML ID 遵循 Odoo 惯例，减少样板与意外。
2. **关注点分离**：模型、视图、控制器、数据、权限各归其位，不把逻辑塞进视图。
3. **权限贯穿各层**：ACL 与记录规则不是上线前补的补丁，而是模块结构的一部分。
4. **升级友好**：一切结构变更通过迁移脚本表达，禁止要求客户手工改库。
5. **版本敏感**：v19 用 `models.Constraint` / `models.Index` 替代旧 `_sql_constraints` / `_index` 写法，先查目标版本再落笔。

## 模块骨架决策树

```
这次变更是否需要新增 addon？
├─ 只是配置/数据 → 用 data XML + 现有模块，不建新 addon
└─ 需要新模型/视图/逻辑 → 建 addon
         ├─ 依赖哪些模块？→ __manifest__.py depends 显式列出，不靠隐式加载顺序
         ├─ 需要新数据表？→ models/ 定义，字段类型按语义选（Monetary 不用 Float 装钱）
         ├─ 需要权限？→ security/ir.model.access.csv + 记录规则 XML，缺一不可
         ├─ 需要初始数据？→ data/*.xml，一次性数据加 noupdate="1"
         └─ 大版本升级？→ migrations/<ver>/pre-*.py / post-*.py / end-*.py
```

## 关键落点

- **模型 / ORM**：`models.Model`；`@api.model`（模型级）、`@api.depends`（计算字段）、`@api.constrains`（约束）、`@api.onchange`（UI 联动）。常见反模式：多个 `@api.multi` 冗余、计算字段漏 `store` 又参与搜索。
- **视图继承**：`<record id="..." model="ir.ui.view"><field name="inherit_id" ref="base.view_form"/><field name="arch" type="xml"><xpath expr="//field[@name='x']" position="after">…`。先确认 `inherit_id` 的外部 ID 真实存在，再写 xpath。
- **ACL**：`ir.model.access.csv` 按组给 create/read/write/unlink 四位；记录规则用 `ir.rule` domain 限制行级可见性。管理员可绕过不代表普通组能用。
- **性能**：domain 前置过滤、只读需要的字段、批量 `search_read` 替代逐条 `browse`；避免循环内触发计算字段导致 N+1；重任务放 `@api.model` 定时任务。
- **国际化**：面向用户的字符串用 `_()` 包裹；导出的 PO 文件随模块交付。
- **测试**：`TransactionCase` 断言业务不变量，`HttpCase` 覆盖控制器；升级场景补 query count 断言防回归。

## 评审清单

- [ ] `__manifest__.py` 的 name/version/depends/license/data 齐全且版本与目标 Odoo 系列一致
- [ ] 新模型有对应 ACL，权限组语义清晰，无 `access_rights` 全 1 的偷懒行
- [ ] xpath 继承的 `inherit_id` 已实测存在，升级后不断链
- [ ] 计算字段 `@api.depends` 覆盖全部输入，store/compute 取舍有理由
- [ ] 升级脚本按 pre/post/end 分阶段，数据迁移可重放且不直接跑 SQL 改结构
- [ ] 用户可见字符串已 `_()`，报表 QWeb 用 `t-out` 而非原始输出
- [ ] 至少 1 个 TransactionCase 覆盖核心不变量

## 坑与边界

- 上游 v19 索引/约束写法已变更：套用旧教程的 `_sql_constraints` / `_index` 前先核对目标版本，否则升级静默失效。
- `noupdate=1` 的数据不会随模块升级刷新，"改了 XML 却没生效"先查这个位。
- 本技能只做模块工程与代码评审，不替用户连接生产实例、不执行升级、不拍版业务模型归属。
- 具体 CLI/部署与多平台集成 → 本库 `erp-integration-migration`；SAP 前端 → `sap-fiori-development`。

## 与其他技能协作

- 模块部署与跨系统割接 → `erp-integration-migration`
- NetSuite 脚本与 SDF → `netsuite-suitescript`
- SAP Fiori 前端 → `sap-fiori-development`
- 数据库层通用设计 → `skills-repo/database-engineer`
- 确定性与交付门禁 → 本库 [scripts/erp_delivery_gate.py](../../scripts/erp_delivery_gate.py)
