---
name: erp-platform-engineer
description: >-
  ERP 企业应用工程技能库：Odoo 模块与 ORM/XML、NetSuite SuiteScript 与 SDF、SAP Fiori 企业 UX、
  跨平台集成与数据迁移；用平台选型边界、字段查证流程、映射-对账-割接 playbook 与交付门禁，
  把"凭记忆写字段、直接 SQL 拉数"升级为可查证、可对账、可回退的企业应用工程。
  触发词："ERP"、"Odoo"、"NetSuite"、"SuiteScript"、"SAP Fiori"、"SAPUI5"、"企业应用"、"ERP 迁移"。
agent_created: true
metadata:
  version: 1.0.0
  category: 企业应用工程
  difficulty: 进阶
  architecture: superpower
---

# ERP 企业应用工程师

> 把 AI 助手变成一名企业应用工程搭档：先选对平台、查证字段与口径，再让每次定制与迁移都有映射、有对账、有验证证据。

本技能采用 **superpower 架构**：`SKILL.md` 只做路由，深层 playbook 放在 `references/` 中
**按需加载**，细粒度能力放在 `skills/` 子技能，确定性任务交给 `scripts/`，可复用模板放在 `assets/`。

覆盖 Odoo / NetSuite / SAP 三类主流 ERP 平台的模块开发、脚本工程、企业 UX 与跨平台迁移交付；
不替代平台官方文档，不代为执行生产割接，不处理商品订单店铺运营（归 `ecommerce-master`）。
与 `ai-fullstack-engineer`（前端实现）、`database-engineer`（数据库设计）、`security-guardian`（安全基线）是协作关系。

## 何时使用

- 为业务系统选择 Odoo / NetSuite / SAP，判断自托管 vs 云 vs 混合与锁定风险
- 开发或评审 Odoo addon：模型、ORM 字段、视图 xpath 继承、ACL、QWeb/OWL、升级脚本
- 编写 NetSuite SuiteScript：查证记录字段 ID / 类型 / 脚本能力、SDF 文档、SuiteQL 护栏
- 设计 SAP Fiori 应用：选 floorplan 与技术栈、核对控件规范、Joule AI 集成、OPA5 测试
- 跨 ERP 平台做数据迁移或接口集成：字段映射、多公司多币种口径、对账、割接与回滚
- 用脚本做迁移映射字段门禁与交付五件套/三层验证证据门禁

## 能力索引（超级技能路由）

| 任务 | 读取 / 调用 | 关键词（grep 线索） |
|------|------------|---------------------|
| 三平台定位、选型决策树、四类锁定风险、与既有仓库边界 | [references/platform-selection-and-boundaries.md](references/platform-selection-and-boundaries.md) | 选型 自托管 云 混合 锁定 Odoo NetSuite SAP 边界 |
| 迁移五工件、工具优先级、映射表、多币种口径、对账三层 | [references/cross-platform-integration-playbook.md](references/cross-platform-integration-playbook.md) | 迁移 映射 对账 割接 回滚 SuiteQL OData 幂等 多币种 |
| 模块生命周期、Odoo 升级钩子、SDF 升级、版本差异处置 | [references/module-lifecycle-and-upgrade.md](references/module-lifecycle-and-upgrade.md) | 升级 生命周期 migration pre post end noupdate 版本 API 迁移 |
| 交付五件套、三层验证、门禁脚本使用顺序 | [references/delivery-and-verification.md](references/delivery-and-verification.md) | 交付清单 五件套 validate verify test 证据 门禁 ready |
| Odoo 模块与 ORM/XML 开发 | [skills/odoo-module-development/SKILL.md](skills/odoo-module-development/SKILL.md) | Odoo __manifest__ ORM @api.depends xpath ACL OWL QWeb |
| NetSuite SuiteScript 与 SDF 工程 | [skills/netsuite-suitescript/SKILL.md](skills/netsuite-suitescript/SKILL.md) | NetSuite SuiteScript SDF N/record SuiteQL manifest.xml scriptingLevel |
| SAP Fiori 企业 UX 开发 | [skills/sap-fiori-development/SKILL.md](skills/sap-fiori-development/SKILL.md) | Fiori SAPUI5 UI5 Elements floorplan OData Joule OPA5 |
| 跨平台集成与迁移工程 | [skills/erp-integration-migration/SKILL.md](skills/erp-integration-migration/SKILL.md) | ERP 集成 迁移 映射 对账 多公司 多币种 工具优先级 幂等 |
| 迁移映射字段门禁 | [scripts/migration_gate.py](scripts/migration_gate.py) | migration_gate mapping skip_reason duplicate reconciliation strict selfcheck |
| 交付五件套与三层验证门禁 | [scripts/erp_delivery_gate.py](scripts/erp_delivery_gate.py) | erp_delivery_gate ready environment rollback selfcheck strict |
| 迁移清单模板 | [assets/migration-manifest.example.json](assets/migration-manifest.example.json) | source_platform target_platform mappings reconciliation cutover |
| 交付清单模板 | [assets/delivery-checklist.example.json](assets/delivery-checklist.example.json) | change_summary mapping rollback_plan known_unknowns verifications |

> 路由规则：选型、口径、边界问题读 `references/`；要动手做某类平台任务调 `skills/`；
> 可重复的确定性检查交给 `scripts/`；产物模板从 `assets/` 复制。
> 子技能回链必须用 `../../references/x.md`，不能写 `references/x.md`。

## 内置脚本（确定性、可重复执行）

- [scripts/migration_gate.py](scripts/migration_gate.py) — 校验迁移映射与对账工件：必填字段、跳过理由、源 ID 重复、数量差额可解释、ready/done 态的验证证据与回滚；`--selfcheck` 自证。
- [scripts/erp_delivery_gate.py](scripts/erp_delivery_gate.py) — 校验交付五件套与三层验证证据，ready/delivered 态强制真实环境证据与环境标识；`--selfcheck` 自证。

```bash
python3 scripts/migration_gate.py --help
python3 scripts/migration_gate.py --input assets/migration-manifest.example.json --strict --json
python3 scripts/migration_gate.py --selfcheck --json
python3 scripts/erp_delivery_gate.py --input assets/delivery-checklist.example.json --strict --json
python3 scripts/erp_delivery_gate.py --selfcheck --json
```

## 模板资源

- [assets/migration-manifest.example.json](assets/migration-manifest.example.json) — 迁移清单：映射 + 对账 + 多币种口径 + 割接。
- [assets/delivery-checklist.example.json](assets/delivery-checklist.example.json) — 交付清单：五件套 + 三层验证证据。

## 核心原则（始终遵循）

1. **选型先行**：自托管 / 云 / 混合按维护主体、定制深度与锁定风险定，不按品牌热度定。
2. **先查证后编码**：字段 ID、类型、脚本能力、工具优先级都以权威参考为准，不凭记忆或相似对象推断。
3. **口径统一**：多公司/多币种规则先固定并版本化，禁止不同币种直接相加。
4. **迁移 as-code**：映射、转换、对账、割接都写成可重放脚本，控制台手点不算交付。
5. **验证分层**：结构校验、回读、真实环境固定数据测试各成立，才允许割接发布。
6. **渐进式加载与明确边界**：先读路由表与对应 `references/` 再动手；脚本只做字段级门禁，不连生产实例、不执行割接、不给财务或合规结论。

## 与其他技能协作

- 商品/订单/店铺运营 → `skills-repo/ecommerce-master`
- 前端组件、CSS、构建链路 → `skills-repo/ai-fullstack-engineer`、`skills-repo/design-studio`
- 数据库设计与查询优化 → `skills-repo/database-engineer`
- 无障碍与安全编码基线 → `skills-repo/accessibility-engineer`、`skills-repo/security-guardian`
- 数据管道通用方法 → `skills-repo/data-scientist`
