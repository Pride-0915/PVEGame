---
type: script
code_path: ../Assets/Scripts/StateMachine/PlayerStateMachine/IPlayerState.cs
class: IPlayerState
base: IState
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, 状态机, 玩家]
status: 待补讲解
created: 2026-12-08
modified: 2026-12-08
---

# 脚本 · IPlayerState

> **一句话职责**：

## 这个类在干什么

- 它负责：从 `PlayerStateMachine` 取得玩家对象并缓存玩家、`GameObject`、`Rigidbody2D` 和 `Animator` 引用，同时在进入状态时输出状态对象；输入是玩家状态机引用，产出是供具体玩家状态使用的对象与组件引用。
- 它不负责：不选择或切换当前状态，也不实现待机或行走等具体状态行为。
- 为什么单独成一个类：为玩家专用状态共享玩家对象、组件和状态机访问方式。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `m_Machine` | `PlayerStateMachine` 属性 | 隐藏基类同名成员，并将基类状态机引用转换为玩家状态机类型 |
| `player` / `gameObject` | `protected` 字段 | 保存当前玩家及其 GameObject |
| `transform` | `protected` 只读属性 | 返回玩家物体的 Transform |
| `m_rb` / `m_Animator` | `protected` 字段 | 保存玩家的 Rigidbody2D 与 Animator |
| `IPlayerState(PlayerStateMachine machine)` | 构造函数 | 将玩家状态机传给 IState 基类 |
| `OnInit()` / `OnEnter()` | `protected override void` | 初始化玩家引用和组件；进入状态时输出状态日志 |
| 序列化字段 | — | 未声明 Unity 序列化字段 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类不是 `MonoBehaviour`。
- `OnInit()` / `OnEnter()` 由基类 `IState` 的状态更新流程触发。

## 执行链（按真实顺序）

1. 构造函数将 `PlayerStateMachine` 传给 `IState` 基类。
2. 首次进入基类状态初始化流程时，`OnInit()` 从状态机取得玩家对象。
3. `OnInit()` 取得玩家的 `GameObject`、`Rigidbody2D` 和 `Animator`。
4. 进入状态时调用 `OnEnter()` 并输出当前状态。

## 它调用了谁

- `IState.OnInit()` / `IState.OnEnter()` —— 调用基类回调。
- [[脚本 · PlayerStateMachine]] —— 通过状态机属性取得玩家引用。
- [[脚本 · IPlayer]] —— 从玩家对象取得 `GameObject`。
- [[脚本 · UnityTool]] —— 通过 `GetComponentFromChildren<Animator>()` 查找 Sprite 层级的 Animator。

## 谁调用了它

- [[脚本 · KnightIdleState]]、[[脚本 · KnightWalkState]] —— 继承本类并调用其状态初始化/进入逻辑。
- [[脚本 · IStateMachine]] —— 经当前 `IState` 实例驱动继承的状态更新和退出回调。

## 用到的知识点

- [[概念 · CSharp as 运算符]]
- [[概念 · Unity 中的 GameObject]]
- [[概念 · Transform]]
- [[概念 · Animator]]

## 我还没搞懂的地方

- [ ]

