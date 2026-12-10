---
type: script
code_path: ../Assets/Scripts/StateMachine/IState.cs
class: IState
base: "System.Object (implicit)"
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, 状态机, 抽象类]
status: 待补讲解
created: 2026-12-10
modified: 2026-12-10
---

# 脚本 · IState

> **一句话职责**：

## 这个类在干什么

- 它负责：保存所属状态机引用，并通过 `GameUpdate()` 管理状态的一次性初始化、进入回调和每次更新，通过 `OnExit()` 重置进入标记；输入是所属状态机及状态更新/退出调用，产出是状态回调执行。
- 它不负责：不选择当前状态，也不实现具体状态行为。
- 为什么单独成一个类：为所有具体状态统一定义状态机引用和回调调度。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `m_Machine` | `IStateMachine` 属性 | 保存所属状态机引用 |
| `IState(IStateMachine machine)` | 构造函数 | 保存创建状态时传入的状态机 |
| `OnInit()` / `OnEnter()` / `OnUpdate()` | `protected virtual void` | 提供状态初始化、进入及更新扩展点 |
| `GameUpdate()` | `public virtual void` | 首次初始化后调用状态更新回调 |
| `OnExit()` | `public virtual void` | 重置进入标记，使再次切入时重新进入 |
| 序列化字段 | — | 未声明 Unity 序列化字段 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类不是 `MonoBehaviour`。
- 状态生命周期由 [[脚本 · IStateMachine]] 的状态更新和切换入口驱动。

## 执行链（按真实顺序）

1. 具体状态构造时将状态机传给 `IState` 构造函数。
2. 首次调用 `GameUpdate()` 时设置初始化标记并调用 `OnInit()`。
3. 每次调用都会进入 `OnUpdate()`；本轮首次更新时触发 `OnEnter()`。
4. 状态机切出当前状态时调用 `OnExit()`，重置进入标记。
5. 再次切入时会重新触发 `OnEnter()`，但不会重复执行 `OnInit()`。

## 它调用了谁

- [[脚本 · IStateMachine]] —— 保存状态机引用并由其调用状态更新。
- [[脚本 · IPlayerState]] —— 由玩家状态基类进一步使用通用状态回调。

## 谁调用了它

- [[脚本 · IPlayerState]] —— 继承本类。
- [[脚本 · IStateMachine]] —— 对当前状态调用 `GameUpdate()` 和 `OnExit()`。

## 用到的知识点

- [[概念 · 状态机]]
- [[概念 · CSharp 抽象类]]
- [[概念 · CSharp 虚方法与重写]]

## 我还没搞懂的地方

- [ ]
