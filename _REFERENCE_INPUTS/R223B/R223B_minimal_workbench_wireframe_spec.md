# R223B Minimal Workbench Wireframe Spec

```text
stage_id=1013R_R223B_MINIMAL_INTERACTION_WIREFRAME_STATIC_SPEC
status=static_wireframe_spec_only
runtime_enabled=false
ui_implementation=false
R97B_modified=false
frontend_backend_modified=false
database_schema=false
prompt_change=false
provider_runtime=false
formal_apply=false
```

## Purpose

R223B turns the R223A-P1 planning gate into a static wireframe specification. It describes what a future minimum interaction workbench should show, hide, fold, and confirm. It does not implement UI.

## Core Rule

```text
The lesson plan remains the main object.
Classroom components appear only inside a focused lesson section.
Each focused section shows at most 1-3 recommended components.
The bottom input is only for D-option local notes, not the main interaction path.
```

## Overall Static Layout

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ Mode Rail: 精备 | 日常 | 快速     Boundary: static spec / no runtime / no UI │
├───────────────┬──────────────────────────────────────┬───────────────────────┤
│ Source & Gaps │ Prep Canvas                           │ Evidence / Binding    │
│ - assumptions │ - mode-specific prep draft            │ - media needs         │
│ - missing     │ - lesson section cards                │ - screen prompt       │
│ - high risk   │ - focused section highlighted         │ - learning sheet      │
│ confirmations│                                      │ - teacher language    │
├───────────────┴──────────────────────────────────────┴───────────────────────┤
│ Component Suggestion Strip: 1-3 recommended components for focused section    │
├──────────────────────────────────────────────────────────────────────────────┤
│ Local Note Input: D-option custom note / local material constraint only       │
└──────────────────────────────────────────────────────────────────────────────┘
```

## Mode Entry Display

| Mode | First Screen Promise | Component Density | Confirmation Density |
| --- | --- | --- | --- |
| 精备 | show reasoning path and decision cards | shown after section focus and key decisions | decision cards plus component binding review |
| 日常 | show teachable plan for tomorrow | 1-3 per focused section | high-impact confirmations only |
| 快速 | show minimum safe lesson in 3 minutes | 1-2 only when evidence or risk requires | high-risk only |

## Ten Required Answers

| Required Question | R223B Static Spec Answer |
| --- | --- |
| 1. 精备/日常/快速入口如何显示 | A top mode rail with three cards. Each card shows output density, confirmation density, and boundary status. |
| 2. 教学环节卡片如何显示 | The prep canvas is organized as section cards with time, teacher action, student action, material need, evidence bottom line, and risk flag. |
| 3. 每个环节如何显示 1-3 个推荐组件 | The component strip appears only after a section is focused. It caps visible components at 3, quick mode usually 2. |
| 4. 组件建议如何显示 student problem / why use / media need / evidence output | Each component suggestion card has four mandatory rows: Problem, Why, Media, Evidence. Missing any row hides the card. |
| 5. 教师如何 confirm / replace / delete | Actions are shown as small commands on the component strip: confirm group, replace one, delete optional. Delete is blocked if it removes required evidence. |
| 6. 系统假设、资料缺口、高风险确认如何折叠显示 | Left rail folds assumptions and source gaps by default; high-risk confirmations remain visible until accepted or revised. |
| 7. 组件如何关联大屏提示、学习单、教师语言、评价证据 | Binding preview panel maps selected component to screen prompt, learning sheet field, teacher language example, and evidence output. |
| 8. 如何避免成为聊天工具 | No primary chat surface. Bottom input accepts only local notes, D-option supplement, or material constraints. |
| 9. 如何避免成为组件按钮货架 | No global component list. Components are generated from focused section + student problem + evidence bottom line. |
| 10. R97B 如何处理 | R97B is only a future carrier reference. No route, UI, CSS, state, backend, or runtime change is allowed. |

## Next Gate

R223B can only recommend a later static interaction review, such as:

```text
R223C_STATIC_WIREFRAME_REVIEW_AND_TEACHER_WALKTHROUGH
```

It cannot authorize formal UI implementation.
