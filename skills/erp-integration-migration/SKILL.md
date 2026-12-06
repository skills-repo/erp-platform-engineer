---
name: erp-integration-migration
description: >-
  ERP 跨平台集成与迁移工程：数据源工具选择顺序、多公司/多币种口径、SuiteQL/OData 查询护栏、
  记录与字段映射、幂等与对账、割接与回滚、交付证据门禁；覆盖 Odoo ↔ NetSuite ↔ SAP 的
  数据搬迁与接口集成，把"直接写 SQL 拉数"升级为有工具优先级、有口径、有对账、可回退的工程。
  触发词："ERP 集成"、"ERP 迁移"、"SuiteQL"、"OData"、"多公司"、"多币种"、"映射表"、"对账"、"割接"。
source:
  type: derived
  repo: oracle/netsuite-suitecloud-sdk
  path: packages/agent-skills/netsuite-ai-connector-instructions/SKILL.md
  version: 1.0.0
  updated: 2026-12-05
  upstream: https://github.com/oracle/netsuite-suitecloud-sdk/blob/master/packages/agent-skills/netsuite-ai-connector-instructions/SKILL.md
  derives_from: "改编自 oracle/netsuite-suitecloud-sdk 官方 net-suite-ai-connector-instructions（UPL-1.0，2026-12-05 活跃）与 netsuite-sdf-project-documentation（954 installs）：保留标准报表>保存搜索>记录操作>自定义 SuiteQL 的强制工具顺序、多公司与多币种口径、SuiteQL 安全清单、文档分析不执行仓库命令的约束；本地化重写并扩展到 Odoo/NetSuite/SAP 三平台的映射-对账-割接通用流程。"
metadata:
  author: skills-repo
  category: 企业应用工程
  difficulty: 进阶
  version: 1.0.0
---

# ERP 跨平台集成与迁移工程

> ERP 取数默认走标准报表和保存搜索，自定义查询是最后手段——直接 SQL 拉数会绕开权限与口径，出问题无法对账。

## 何时使用

- 在 Odoo / NetSuite / SAP 之间做数据迁移、字段映射与主数据对齐
- 为 AI/集成层设计工具调用顺序，避免一上来就自定义查询
- 处理多公司、多币种、多子公司口径的查询与汇总
- 编写 SuiteQL / OData 查询并做注入与性能护栏
- 规划割接、对账、回滚与交付证据

## 核心原则（来自上游，本地化表述）

1. **工具优先级**：标准报表 → 保存搜索 → 记录操作 → 自定义查询，逐级降级，不越级。
2. **口径先行**：多公司/多币种先明确合并规则与汇率日期，再取数；口径不一致的报表不可对账。
3. **只读默认**：集成与查询默认只读；创建/更新需明确授权与幂等键。
4. **查询护栏**：自定义查询最后手段，须带行上限/分页与参数化，禁止拼接不可信输入。
5. **静态分析优先**：文档与映射生成只读取项目文件，不执行仓库来源的命令或脚本。

## 工具选择决策树

```
要取数 / 改数？
├─ 有标准报表能回答？→ 用标准报表，停止
├─ 有保存搜索能回答？→ 用保存搜索，停止
├─ 是记录查询 / 创建 / 更新？
│    ├─ 先取记录类型元数据 → 确认字段与权限
│    └─ 再执行记录操作；写操作带幂等键
└─ 以上都不够 → 自定义查询（SuiteQL / OData）
         ├─ 用户是否确认允许自定义查询？→ 否：先询问，不擅自跑
         ├─ 是否带行上限 / 分页（如 ROWNUM / $top）？→ 无则补
         └─ 参数是否绑定？→ 禁止字符串拼接不可信输入
```

## 关键落点

- **多公司 / 多币种**：查询前声明是公司隔离还是合并视图；跨币种汇总固定汇率日期与来源，结果标注币种，禁止不同币种直接相加。
- **映射表**：源/目标字段逐项列出，含转换规则、默认值、跳过理由；一对一之外的合并/拆分需单独记录。
- **对账**：迁移前后数量、金额合计、关键字段抽样三方比对；差额必须可解释，禁止"看起来差不多"。
- **幂等**：写操作带业务幂等键（外部 ID + 来源系统），重跑不产生重复记录。
- **割接与回滚**：先只读影子运行，再小批量灰度，最后全量；每阶段保留回滚开关与快照。
- **交付证据**：工具优先级遵循记录、口径声明、映射表、对账报告、回滚方案、三层验证（结构/回读/真实环境固定数据）。

## 评审清单

- [ ] 取数路径按工具优先级逐级尝试并留痕，自定义查询有用户确认
- [ ] 多公司/多币种口径已声明，汇率日期与来源固定，结果带币种
- [ ] 自定义查询带行上限/分页且参数绑定，无字符串拼接
- [ ] 映射表覆盖全部字段，合并/拆分与跳过理由明确
- [ ] 写操作有幂等键，重跑验证不重复
- [ ] 对账报告数量/金额/抽样三方一致，差额可解释
- [ ] 割接有影子运行→灰度→全量三阶段与回滚方案

## 坑与边界

- 标准报表能回答却用自定义查询，既绕开权限口径又难对账；这是上游明令禁止的越级。
- NetSuite 自定义 SuiteQL 需行限制（如 ROWNUM），无上限的查询在大数据集上会拖垮账户。
- 本技能只做集成/迁移的方法论与门禁，不连真实 ERP 账户、不执行写入/割接、不给财务或合规结论。
- 具体平台脚本 → `netsuite-suitescript` / `odoo-module-development` / `sap-fiori-development`。

## 与其他技能协作

- NetSuite 脚本与 SDF → `netsuite-suitescript`
- Odoo 模块 → `odoo-module-development`
- SAP Fiori 前端 → `sap-fiori-development`
- 数据管道通用方法 → `skills-repo/data-scientist`
- 确定性与交付门禁 → 本库 [scripts/erp_delivery_gate.py](../../scripts/erp_delivery_gate.py)、[scripts/migration_gate.py](../../scripts/migration_gate.py)
