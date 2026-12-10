---
type: script
code_path: ../Assets/Scripts/StateMachine/PlayerStateMachine/IPlayerStateMachine.cs
class: PlayerStateMachine
base: IStateMachine
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, 状态机, 玩家]
status: 待补讲解
created: 2026-12-08
modified: 2026-12-08
---

# 脚本 · PlayerStateMachine

> **一句话职责**：

## 这个类在干什么

- 它负责：接收并保存一个 `IPlayer` 引用，同时继承通用状态机的状态创建、切换、停止和更新入口；输入是玩家对象和状态机调用，产出是可供玩家状态读取的玩家引用及通用状态管理行为。
- 它不负责：不实现通用状态切换逻辑，也不定义玩家的具体状态行为。
- 为什么单独成一个类：为玩家状态机附加其状态所需的玩家对象引用。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `m_Player` | `IPlayer` 属性 | 保存该状态机对应的玩家对象 |
| `PlayerStateMachine(IPlayer player)` | 构造函数 | 保存玩家引用 |
| 继承成员 | — | 从 `IStateMachine` 继承状态切换、停止与更新入口 |
| 序列化字段 | — | 未声明 Unity 序列化字段 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类不是 `MonoBehaviour`。
- 状态更新由玩家更新链显式调用。

## 执行链（按真实顺序）

1. [[脚本 · IPlayer]] 初始化时创建 `PlayerStateMachine`，并传入当前玩家。
2. 构造函数将玩家引用保存到 `m_Player`。
3. 状态机继承 [[脚本 · IStateMachine]] 的状态切换、停止和更新逻辑。

## 它调用了谁

- [[脚本 · IPlayer]] —— 保存构造时传入的玩家对象。
- [[脚本 · IStateMachine]] —— 继承并复用通用状态管理行为。

## 谁调用了它

- [[脚本 · IPlayer]] —— 创建状态机并在角色更新时调用 `GameUpdate()`。
- [[脚本 · IPlayerState]] —— 通过状态机取得玩家及其对象引用。

## 用到的知识点

- [[概念 · CSharp 抽象类]]

## 我还没搞懂的地方

- [ ]

