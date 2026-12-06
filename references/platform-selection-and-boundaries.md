# ERP 平台选型与边界

> 选型的本质是权衡"谁维护、改得动多少、锁多深"，不是比功能清单长短。

## 适用技能

本文为 `erp-platform-engineer` 库内决策层 playbook，供 odoo-module-development、netsuite-suitescript、
sap-fiori-development、erp-integration-migration 四个子技能在开工前共读。

## 三平台定位矩阵

| 维度 | Odoo | NetSuite | SAP（S/4HANA + BTP + Fiori） |
|------|------|----------|------------------------------|
| 部署形态 | 开源自托管 / Odoo SaaS | 纯云多租户 | 本地 / 云 / 混合 |
| 扩展语言 | Python + XML + OWL | SuiteScript 2.x（JS 模块） | ABAP / RAP / CAP / UI5 |
| 定制单元 | addon 模块 | SDF 项目 + SuiteApp | 传输请求 + 扩展层 |
| 权限模型 | 用户组 + 记录规则 | Role + 权限 + 记录访问 | 角色 + 授权对象 |
| 主要成本 | 实施与运维人力 | 许可证 + 定制订阅 | 许可证 + 实施生态 |
| 迁移手段 | 模块升级脚本 | SDF 部署 + SuiteQL 对账 | 传输层 + 数据迁移对象 |

## 选型决策树

```
谁是这个系统的主人 / 谁维护？
├─ 小团队、要自托管与完全可控、Python 栈 → Odoo
├─ 中型、要云上开箱 + 财务/订单一体化、无运维意愿 → NetSuite
└─ 大型集团、多组织多币种、已有 SAP 生态与实施伙伴 → SAP

是否需要深度行业套件（制造/零售/医药合规）？
├─ 是且已有 SAP → 留在 SAP，做 Fiori/RAP 扩展
├─ 是但轻量 → Odoo 行业 addon 评估
└─ 否 → 按维护能力选，不按品牌选

是否要与既有仓库协作？
├─ 商品/订单/店铺运营 → ecommerce-master（本库不管运营）
├─ 通用前端组件 → ai-fullstack-engineer / design-studio
└─ 数据库设计 → database-engineer
```

## 锁定风险清单

- **数据锁定**：主从数据 ID 映射必须可导出；禁止把业务逻辑写进平台私有脚本不可迁移的部分。
- **口径锁定**：多公司/多币种汇总规则写进文档并版本化，避免换平台后口径丢失。
- **技能锁定**：ABI/API 调用按工具优先级封装（标准报表 → 保存搜索 → 记录 → 自定义查询），降低对单一接口的依赖。
- **实施锁定**：定制单元（模块 / SDF 项目 / 传输请求）必须可代码化、可评审、可重放。

## 边界红线

- 本库覆盖"企业应用平台的开发与集成工程"，不覆盖业务决策（哪个财务口径正确、是否合规）。
- 商品/订单/支付/店铺运营归 `skills-repo/ecommerce-master`，即便底层跑在 Odoo / NetSuite 上。
- 通用前端与设计系统归 `skills-repo/ai-fullstack-engineer`、`skills-repo/design-studio`。
- 无障碍审计归 `skills-repo/accessibility-engineer`；安全编码基线归 `skills-repo/security-guardian`。
- 脚本只做字段级门禁与候选发现，不连生产实例、不执行割接、不给财务或合规结论。

## 评审清单

- [ ] 选型理由按"维护主体 / 定制深度 / 锁定风险"三项写清，而非功能清单
- [ ] 数据、口径、技能、实施四类锁定风险均有对策
- [ ] 已确认协作仓库边界，本库不越界做运营/合规决策
- [ ] 目标平台版本与目标环境（本地/云/混合）已明确
