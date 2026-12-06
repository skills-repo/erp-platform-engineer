---
name: sap-fiori-development
description: >-
  SAP Fiori 企业 UX 工程：Fiori 五原则与角色化 floorplan、SAPUI5/UI5 Web Components/Fiori Elements
  技术选型、按钮/表单/表格/对象页/列表报告等控件规范、Joule AI 集成、无障碍与内容密度、
  OPA5 测试与前端工具链；把"按通用 Web 习惯堆控件"升级为符合 SAP 设计系统的企业应用。
  触发词："SAP Fiori"、"SAPUI5"、"UI5"、"Fiori Elements"、"floorplan"、"OData"、"Joule"、"object page"。
source:
  type: derived
  repo: sap/ai-skills-library
  path: skills/sap-fiori-guidelines/SKILL.md
  version: 1.0.0
  updated: 2026-12-05
  upstream: https://github.com/SAP/ai-skills-library/blob/main/skills/sap-fiori-guidelines/SKILL.md
  derives_from: "改编自 sap/ai-skills-library 官方 sap-fiori-guidelines（1671 installs，Apache-2.0，⭐163，2026-12-05 活跃）与 sap/open-ux-tools 的 sap-fiori-app-development / sap-fiori-opa5-test-development（777 installs，Apache-2.0，2026-12-04 活跃）：保留五原则、三类技术选项、控件/页面类型/基础规范索引与 OPA5 测试定位，本地化重写并补技术选型决策树、控件评审清单与版本边界说明。"
metadata:
  author: skills-repo
  category: 企业应用工程
  difficulty: 进阶
  version: 1.0.0
---

# SAP Fiori 企业 UX 工程

> Fiori 不是一套皮肤，是"角色化 + 自适应 + 一致 + 简单 + 愉悦"五条约束；先定 floorplan 和技术栈，再谈控件。

## 何时使用

- 新建或评审 SAP Fiori 应用，确定角色化页面与 floorplan（object page / list report / overview page 等）
- 在 SAPUI5、UI5 Web Components、Fiori Elements 之间选型
- 选用按钮、表单、表格、对象页、导航、消息、上传、AI/Joule 等控件时核对官方规范
- 处理内容密度、主题、图标、文案、读屏支持等一致性问题
- 为 Fiori 应用编写 OPA5 测试、配置 eslint / 构建链路

## 核心原则（来自上游，本地化表述）

1. **角色化**：围绕具体用户角色和任务设计，不做"大而全"的通用界面。
2. **自适应**：跨设备与屏幕尺寸保持可用，内容密度可调。
3. **一致**：同一交互在 SAP 应用间行为一致，遵循 Fiori design system 而非个人偏好。
4. **简单**：聚焦高频任务，隐藏低频复杂度。
5. **愉悦且无障碍**：视觉与交互克制但可用；读屏、键盘、状态提示是标配。

## 技术选型决策树

```
这个 Fiori 应用的形态？
├─ 标准 CRUD / 列表-详情，数据来自 OData → Fiori Elements（元数据驱动，少写 UI 代码）
├─ 需要深度定制交互，绑定 SAP BTP / S/4HANA → SAPUI5（完整 Fiori 应用）
└─ 要嵌进 React/Vue/Angular 现有前端 → UI5 Web Components（框架无关）

要 AI 能力？
├─ Joule 助手 / 引导式提示 → 用官方 AI 控件（AI button / notice / writing assistant）
└─ 仅展示生成内容 → 遵守 AI notice 与可重新生成规范，标注 AI 产出

是否企业内网高安全/合规场景？
└─ 先核对目标 SAP 版本与 launchpad 集成方式，再决定可用控件集合
```

## 关键落点

- **页面类型**：object page（对象详情）、list report（列表报告）、analytical list page（分析列表）、overview page（概览）、dynamic page layout——按任务选，不按数据形状硬套。
- **控件规范**：表单输入、响应式/分析表格、shell bar 与导航、消息条（message strip）、上传集合等均有官方参考文档；实现前先读对应规范，避免"看起来像但语义错"。
- **基础规范**：颜色/排版/图标/主题/内容密度，状态与光标/读屏支持，UX writing 用词，导航与消息最佳实践。
- **AI/Joule**：AI button、AI notice、AI writing assistant、acknowledgment、guided prompts 遵循官方 AI 设计模式，生成内容可识别、可撤销、可重新生成。
- **测试**：OPA5 测试覆盖页面交互与导航；eslint plugin 检查 Fiori 约定；构建走 SAP 官方工具链。

## 评审清单

- [ ] 应用有明确角色与任务定义，floorplan 与任务匹配
- [ ] 技术栈选择有理由（Elements / SAPUI5 / Web Components）
- [ ] 控件使用符合 Fiori 官方规范，语义与视觉一致
- [ ] 内容密度、主题、读屏与键盘可达已在目标设备验证
- [ ] AI 能力遵循 Joule/AI 控件规范，生成内容有标注与回滚
- [ ] OPA5 测试覆盖核心交互，eslint 无 Fiori 约定违规
- [ ] 文案符合 UX writing 规范，无内部术语直出

## 坑与边界

- 控件参考文档随 SAP 版本演进；离线/旧版本环境先核对可用控件集合，勿照抄最新文档。
- Fiori Elements 依赖 OData 服务元数据；后端元数据不合格时，UI 层补不出好体验，需回到 OData 设计。
- 本技能只做前端 UX 工程与规范评审，不替用户配置 SAP 后端、不执行部署、不给合规结论。
- ABAP 后端与 CDS 视图属于独立域，本库不覆盖；OData 建模问题回到 SAP 后端工具链。

## 与其他技能协作

- 跨系统数据集成 → `erp-integration-migration`
- 通用前端组件与构建 → `skills-repo/ai-fullstack-engineer`
- 无障碍审计 → `skills-repo/accessibility-engineer`
- 视觉设计与设计系统 → `skills-repo/design-studio`
- 确定性与交付门禁 → 本库 [scripts/erp_delivery_gate.py](../../scripts/erp_delivery_gate.py)
