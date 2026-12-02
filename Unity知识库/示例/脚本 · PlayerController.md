---
type: script
title: "脚本 · PlayerController"
code_path: ../Assets/Scripts/Player/PlayerController.cs
class: PlayerController
base: MonoBehaviour
namespace: MyGame.Player
scene: MainGame.unity
design_doc: ../Design/战斗系统_v0.2.md
asset: PlayerInput.inputactions
tags: [unity, 脚本, 玩家控制, 状态机]
milestone: 战斗原型 v0.1
status: 已讲解
created: 2026-12-02
modified: 2026-12-02
---

# 脚本 · PlayerController

> **一句话职责**：把「输入」翻译成「状态机能听懂的意图」，自己不做任何战斗计算。

## 这个类在干什么

- 它负责：读输入、缓存本帧意图、把意图交给状态机、驱动动画参数。
- 它不负责：伤害数值、命中判定、UI 刷新。
- 为什么单独成一个类：输入源可以换（键鼠 / 手柄 / AI 模拟），但只要意图不变，后面整条链都不用改。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `_input` | 字段 | InputActionAsset 引用 |
| `_stateMachine` | 字段 | [[脚本 · PlayerStateMachine]] |
| `ReadIntent()` | 方法 | 把本帧输入打包成 `PlayerIntent` |
| `Tick()` | 方法 | 每帧把意图推给状态机 |

> 要看实现：回 VS Code 按文件名跳到 `../Assets/Scripts/Player/PlayerController.cs`。这里不存代码副本。

## 生命周期落点 → [[概念 · Unity 生命周期执行顺序]]

| 阶段 | 这个类做了什么 | 为什么放在这里 |
|---|---|---|
| `Awake` | `GetComponent` 拿状态机与动画器 | 只依赖自己身上的组件，Awake 里最安全 |
| `OnEnable` | 订阅输入事件 | 每次启用都要重新订阅，配合 OnDisable 成对 |
| `Start` | 不做初始化 | 别人的引用还没保证就绪，不在这里取 |
| `Update` | `ReadIntent()` → `Tick()` | 输入是逐帧的，跟渲染帧走 |
| `FixedUpdate` | 空 | 物理移动不在这个类里 |
| `OnDisable` | 退订输入事件 | 防止禁用后还收到回调 |

## 执行链（按真实顺序，别按代码文件顺序）

1. [[脚本 · PlayerInputHandler]] —— Input System 回调写入 `InputState`
2. **本篇** —— `Update()` 里 `ReadIntent()` 打包 → `Tick()` 推给 [[脚本 · PlayerStateMachine]]
3. [[脚本 · AttackState]] —— 状态机切换到攻击态，启用 [[脚本 · HitboxDetector]]
4. [[脚本 · DamageCalculator]] → [[脚本 · HealthSystem]] —— 后续见 [[流程 · 一次攻击从按键到扣血]]

## 它调用了谁

- [[脚本 · PlayerStateMachine]] —— 传入 `PlayerIntent`，不关心内部状态怎么转
- [[脚本 · PlayerAnimator]] —— 只传参数，不播动画本身

## 谁调用了它

> 不用手写。打开右侧「反向链接」面板，[[流程 · 一次攻击从按键到扣血]] 会出现在这里。

## 用到的知识点

- [[概念 · Unity 生命周期执行顺序]] —— 决定了 `Awake` 取组件、`Update` 读输入
- [[概念 · 事件与委托]] —— 输入订阅与退订必须成对
- [[概念 · 状态机]] —— 意图交给状态机，而不是自己 if-else

## 关联设计与素材

- 策划案：`../Design/战斗系统_v0.2.md`
- 场景：`MainGame.unity`
- 数值 / 美术 / 音效：`PlayerInput.inputactions`

## 我还没搞懂的地方

- [ ] 为什么输入读取放 `Update` 而不是 `FixedUpdate`？如果角色用 Rigidbody 移动会不会撕裂？
- [ ] `OnEnable` 在对象第一次启用时和 `Awake` 的先后，实测一次确认。

## 改动记录

- 2026-12-02 建卡并补完讲解
