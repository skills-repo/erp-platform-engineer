# ERP 企业应用工程师（erp-platform-engineer）

> Odoo / NetSuite / SAP 企业应用的模块开发、脚本工程、企业 UX 与跨平台迁移交付技能库（superpower Level A）。

把 AI 助手变成企业应用工程搭档：先选对平台、查证字段与口径，再让每次定制与迁移都带映射表、
对账报告与三层验证证据。四个子技能均改编自平台官方/社区 agent skills，全部 `derived`。

## 安装

```bash
# 整库安装（推荐）：拿到路由层 + 全部 references/scripts/assets
npx skills add skills-repo/erp-platform-engineer

# 单技能安装：只要某一个细粒度能力
npx skills add skills-repo/erp-platform-engineer@odoo-module-development
npx skills add skills-repo/erp-platform-engineer@netsuite-suitescript
npx skills add skills-repo/erp-platform-engineer@sap-fiori-development
npx skills add skills-repo/erp-platform-engineer@erp-integration-migration
```

## 技能清单

| 子技能 | 覆盖 | 来源 |
|--------|------|------|
| `odoo-module-development` | Odoo 模块：模型/ORM 字段、@api 装饰器、xpath 继承、ACL、QWeb/OWL、升级钩子 | derived ← mindrally/skills（2.5K installs，Apache-2.0）+ unclecatvn/agent-skills（2.1K，MIT） |
| `netsuite-suitescript` | NetSuite SuiteScript：记录字段查证、N/record、SDF 文档、SuiteQL 护栏、OWASP | derived ← oracle/netsuite-suitecloud-sdk 官方（1.2K installs，UPL-1.0） |
| `sap-fiori-development` | SAP Fiori：五原则、floorplan 与技术选型、控件规范、Joule、OPA5 | derived ← sap/ai-skills-library 官方（1.7K installs，Apache-2.0）+ sap/open-ux-tools |
| `erp-integration-migration` | 跨平台集成与迁移：工具优先级、映射、多币种口径、对账、割接、幂等 | derived ← oracle/netsuite-suitecloud-sdk 官方（UPL-1.0，连接器与 SDF 文档技能） |

## 架构（superpower Level A）

```
SKILL.md          L1 路由层（唯一入口）
references/       L2 深层 playbook（4 篇，按需加载）
skills/           L3 细粒度子技能（4 个，可单独安装）
scripts/          L4 确定性门禁脚本（2 个，带 --selfcheck）
assets/           L5 可复用模板（2 个 JSON 清单）
```

四篇 references 主题：平台选型与边界、跨平台集成与迁移 playbook、模块生命周期与升级、交付与验证框架。

## 确定性脚本

```bash
python3 scripts/migration_gate.py --help
python3 scripts/migration_gate.py --input assets/migration-manifest.example.json --strict --json
python3 scripts/migration_gate.py --selfcheck --json
python3 scripts/erp_delivery_gate.py --input assets/delivery-checklist.example.json --strict --json
python3 scripts/erp_delivery_gate.py --selfcheck --json
```

脚本只做字段级门禁与候选发现，不连 ERP 实例、不替用户执行割接，也不替代真实环境验证。

## 边界

- 商品/订单/支付/店铺运营 → `skills-repo/ecommerce-master`（即使底层是 Odoo / NetSuite）
- 通用前端与设计系统 → `skills-repo/ai-fullstack-engineer`、`skills-repo/design-studio`
- 数据库设计与查询优化 → `skills-repo/database-engineer`
- 无障碍与安全编码 → `skills-repo/accessibility-engineer`、`skills-repo/security-guardian`

## 来源与授权

子技能全部改编自平台官方与社区 agent skills，来源 URL 与上游路径见各子技能 `source` 字段；
上游路径已用 `gh api repos/<o>/<r>/git/trees/HEAD?recursive=1` 实测。采用 MIT 许可证。
改编遵循上游许可（Apache-2.0 / MIT / UPL-1.0）：本地化重写方法论、保留来源标注，未复制大数据文件。
