# AGENTS.md — erp-platform-engineer 使用指引

## 目录结构（superpower Level A）

```
SKILL.md          L1 路由层：唯一入口，只做索引
references/       L2 深层 playbook：按需加载的完整方法论
skills/           L3 细粒度子技能：可单独 npx skills add 安装
scripts/          L4 确定性脚本：字段级门禁，带 --help/--strict/--json/--selfcheck
assets/           L5 模板资源：JSON 清单
```

## 加载顺序

1. 先读 `SKILL.md` 的能力索引表，判断任务属于哪一类。
2. 选型 / 口径 / 边界问题 → 读对应 `references/*.md`。
3. 具体平台动手任务 → 加载对应 `skills/<name>/SKILL.md`。
4. 可重复的字段级检查 → 调 `scripts/*.py`，先看 `--help`。
5. 产物模板 → 从 `assets/` 复制后填写。

## 子技能清单

| 子技能 | 领域 |
|--------|------|
| `odoo-module-development` | Odoo addon 与 ORM/XML 工程 |
| `netsuite-suitescript` | NetSuite SuiteScript 与 SDF |
| `sap-fiori-development` | SAP Fiori 企业 UX |
| `erp-integration-migration` | 跨平台集成与数据迁移 |

## 硬约束

- 字段 ID、类型、脚本能力、工具优先级以平台权威参考为准，不凭记忆推断。
- 多公司 / 多币种口径先固定并版本化，禁止不同币种直接相加。
- 迁移与割接写成可重放脚本；ready/delivered 态必须有三层验证证据。
- 脚本只做字段级门禁：不连生产 ERP、不执行写入 / 割接、不给财务或合规结论。
- 子技能回链用相对路径 `../../references/x.md`，不用 `references/x.md`。
- 新增子技能必须在根 `SKILL.md` 路由表登记（含 grep 关键词），否则对 Agent 不可见。

## 门禁

变更后、提交前依次跑（退出码都要为 0）：

```bash
S=../skills-repo-admin/skills/transform-superpower/scripts
python3 $S/audit_architecture.py --repo erp-platform-engineer --strict
python3 $S/audit_readme_gates.py --repo erp-platform-engineer --strict
python3 $S/audit_link_integrity.py --repo erp-platform-engineer --strict
python3 $S/audit_registry.py --strict
```

并跑 `python3 skills-repo-admin/skills/transform-superpower/scripts/linkize_d57.py erp-platform-engineer` 干跑确认为 0 处。
