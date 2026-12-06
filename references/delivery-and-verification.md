# 交付与验证框架

> 交付不是"代码推上去了"，是五件套齐全 + 三层验证通过 + 证据可回溯。

## 适用技能

全库四个子技能共读，是所有 ERP 变更的最终收口层。

## 交付五件套

| 工件 | 内容 | 门禁关注 |
|------|------|----------|
| 变更说明 | 改了什么、为什么、影响面 | 非空、与映射一致 |
| 映射表 | 字段/对象逐项对应与规则 | 无空跳过理由、无重复源 ID |
| 回滚方案 | 回滚步骤、快照、开关 | 存在且可执行 |
| 已知未知 | 已知限制与未验证项 | 显式列出，不隐瞒 |
| 验证证据 | 结构/回读/真实环境三层 | ready 态必须真实环境证据 |

## 三层验证

```
L1 结构校验：字段、类型、必填、引用锚点存在
L2 回读验证：写入后读回比对，ID/金额/状态/日期一致
L3 真实环境：固定数据集在目标环境跑核心业务路径
```

- 草稿态：L1 即可。
- ready / delivered 态：必须 L1+L2+L3 全部通过，并有时间戳与环境标识。
- 脚本只校验字段级与证据存在性，不伪造验证结论。

## 确定性门禁脚本

本库提供两个门禁脚本，均支持 `--help` / `--strict` / `--json` / `--selfcheck`：

- [scripts/migration_gate.py](../scripts/migration_gate.py) — 校验映射与对账工件：必填字段、跳过理由、源 ID 重复、数量差额可解释、ready/done 态的验证证据/回滚/重定向。
- [scripts/erp_delivery_gate.py](../scripts/erp_delivery_gate.py) — 校验交付五件套与三层验证，ready/delivered 态强制真实环境测试证据。

## 门禁使用顺序

```bash
python3 scripts/migration_gate.py --input assets/migration-manifest.example.json --strict --json
python3 scripts/erp_delivery_gate.py --input assets/delivery-checklist.example.json --strict --json
# 上线前再跑一次 --selfcheck 确认门禁本身未失效
python3 scripts/erp_delivery_gate.py --selfcheck --json
```

## 评审清单

- [ ] 交付五件套齐全，已知未知不为空洞
- [ ] 三层验证按态要求完成，证据含环境标识与时间戳
- [ ] 门禁 strict 模式退出码 0，selfcheck 自证有效
- [ ] 回滚方案经过预演，不是纸面文字
- [ ] 所有结论可回溯到具体工件，无"凭感觉"判断

## 坑与边界

- 只过结构校验就标 ready 是最常见假绿：脚本会拦，但人要理解为什么。
- 证据里的"真实环境测试"必须带环境标识，本地 mock 不算。
- 门禁只做字段级检查，不连 ERP、不执行割接、不给合规结论。
