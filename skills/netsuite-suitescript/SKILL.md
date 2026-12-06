---
name: netsuite-suitescript
description: >-
  NetSuite SuiteScript 与 SDF 工程：记录字段 ID/类型/可脚本性查证、N/record 与 N/search 操作、
  SuiteQL 与部署配置、SDF 项目文档生成、OWASP 安全编码与升级；把"凭记忆写字段 ID"升级为
  有权威记录参考、有 SDF 结构、有部署与敏感数据处理规范的 NetSuite 定制工程。
  触发词："NetSuite"、"SuiteScript"、"SuiteCloud"、"SDF"、"N/record"、"SuiteQL"、"suitescript"、"manifest.xml"。
source:
  type: derived
  repo: oracle/netsuite-suitecloud-sdk
  path: packages/agent-skills/netsuite-suitescript-records-reference/SKILL.md
  version: 1.0.0
  updated: 2026-12-05
  upstream: https://github.com/oracle/netsuite-suitecloud-sdk/blob/master/packages/agent-skills/netsuite-suitescript-records-reference/SKILL.md
  derives_from: "改编自 oracle/netsuite-suitecloud-sdk 官方 agent-skills 的 netsuite-suitescript-records-reference（1178 installs，UPL-1.0，⭐390，2026-12-05 活跃）与 netsuite-sdf-project-documentation（954 installs）、netsuite-owasp-secure-coding、netsuite-suitescript-upgrade：保留 272 记录类型的脚本能力分级、字段 ID 查证流程、SDF 文档生成结构与敏感数据处理约束，本地化重写并补字段查证决策树与部署评审清单。"
metadata:
  author: skills-repo
  category: 企业应用工程
  difficulty: 进阶
  version: 1.0.0
---

# NetSuite SuiteScript 工程

> NetSuite 脚本第一步不是写代码，是查清这个记录的字段 ID、类型与脚本能力——272 种记录里，很多根本不允许 `N/record` 写。

## 何时使用

- 写 `N/record` 的 create/load/setValue/getValue，或 `N/search` 的 filter/column
- 核对字段内部 ID、类型、required、`submitFields` 能力与搜索可用性
- 做 SuiteScript 2.x 升级（1.0 → 2.x）或 API 迁移评估
- 生成 SDF 项目文档：脚本清单、对象 XML、`manifest.xml`、SuiteQL、部署表
- 审计 NetSuite 定制的 OWASP 风险（注入、越权、敏感数据）

## 核心原则（来自上游，本地化表述）

1. **先查证后编码**：字段 ID、类型、脚本能力以 SuiteScript Records Browser 为准，不凭相似记录推断。
2. **能力分级**：区分 Full / Read and Search Only / Search Only / Copy Not Supported，脚本类型选错必然运行期报错。
3. **客户端 vs 服务端分离**：`clientScriptable` 与 `serverScriptable` 是不同的标记，附件/子记录常只能经父记录访问。
4. **文档来源于代码**：SDF 文档的每条陈述必须能从脚本、对象 XML、SuiteQL 分析中得出，不臆造架构。
5. **敏感数据最小化**：默认保留 URL / 脚本 ID / 部署 ID / 完整 SQL 结构，仅遮蔽敏感字面量与账户专属标识；对外分享前再收紧。

## 字段查证决策树

```
要用某个字段 / 记录？
├─ 查 records 参考：记录 internalId 是否存在？→ 不存在即停，换记录类型
├─ scriptingLevel 是？
│    ├─ Full → N/record CRUD 可用
│    ├─ Read and Search Only → 只能读/搜，不能 create/update
│    └─ Search Only → 仅 N/search，禁止 N/record
├─ 脚本放在客户端还是服务端？
│    ├─ clientScriptable=true → 可挂 Client Script 用 currentRecord
│    └─ 否则 → 用 User Event / Scheduled / Map-Reduce 服务端脚本
└─ 字段属性：internalId / type / required / submitFields 能力逐项核对
         └─ 需 submitFields 但字段不支持 → 改用 record load/save
```

## 关键落点

- **记录参考数据**：上游以 `references/records.json` 覆盖 272 种记录类型；本技能不内置该大数据文件，查证时以 NetSuite 官方 SuiteScript Records Browser / Supported Records 文档为权威源。
- **SDF 文档产物**：`README.md` / `ARCHITECTURE.md` / `API.md` / `CHANGELOG.md`；架构图用 Mermaid 或 ASCII，脚本清单列入口点、模块依赖、部署配置。
- **SuiteQL**：保留完整 SQL 结构（表、join、filter、alias）用于审阅，仅遮蔽真实客户名、账号、令牌等字面量。
- **升级**：SuiteScript 1.0 的 `nlapi*` 全局 API 需迁到 `N/` 模块加载，升级前用脚本能力分级筛出不可直接迁移的记录操作。
- **安全**：脚本中禁止硬编码凭据；用户事件脚本校验 role 与权限；批量导入做幂等键防重复提交。

## 评审清单

- [ ] 所有字段 ID 已按记录类型查证，包含 required 与类型
- [ ] scriptingLevel 与目标脚本类型匹配，无 Search Only 记录上的 `N/record` 写
- [ ] 客户端/服务端脚本归属正确，子记录经父记录访问
- [ ] SDF `manifest.xml` 与对象 XML 已纳入文档，SuiteQL 结构完整、敏感字面量已遮蔽
- [ ] 脚本无明文凭据，角色/权限校验到位，批量操作幂等
- [ ] 文档每条结论可回溯到具体脚本或对象文件

## 坑与边界

- 子记录（subrecord）多数不支持独立 Client Script，必须在父记录上下文里访问；上游 `scriptingNotes` 会标明。
- `submitFields` 只覆盖可标记字段，越过能力边界会静默失败，改用完整 record 加载保存。
- 本技能只做字段查证流程和文档/脚本工程规范，不连真实 NetSuite 账户、不执行部署、不给合规结论。
- 跨系统集成与割接 → `erp-integration-migration`；Odoo 模块 → `odoo-module-development`。

## 与其他技能协作

- 跨系统集成与迁移割接 → `erp-integration-migration`
- Odoo 模块 → `odoo-module-development`
- SAP Fiori 前端 → `sap-fiori-development`
- SQL 与查询优化 → `skills-repo/database-engineer`
- 安全编码基线 → `skills-repo/security-guardian`
