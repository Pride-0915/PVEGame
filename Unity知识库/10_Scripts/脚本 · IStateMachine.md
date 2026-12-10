---
type: script
code_path: ../Assets/Scripts/StateMachine/IStateMachine.cs
class: IStateMachine
base: "System.Object (implicit)"
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, 状态机, 抽象类]
status: 待补讲解
created: 2026-12-08
modified: 2026-12-10
---

# 脚本 · IStateMachine

> **一句话职责**：

## 这个类在干什么

- 它负责：按状态类型缓存状态实例，通过 `SetState<T>()` 创建或复用并切换当前状态，通过 `GameUpdate()` 和 `StopCurrentState()` 驱动其回调；输入是目标状态类型及更新/停止调用，产出是当前状态引用和状态回调执行。
- 它不负责：不实现具体状态行为，也不自行接收 Unity 生命周期回调。
- 为什么单独成一个类：将状态缓存、切换和更新流程集中供具体状态机复用。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `stateDic` | `Dictionary<Type, IState>` 字段 | 按状态类型缓存状态实例 |
| `currentState` | `IState` 字段 | 保存当前状态 |
| `IStateMachine()` | 构造函数 | 初始化状态字典 |
| `SetState<T>()` | `public void` 泛型方法 | 创建或复用目标状态并切换当前状态 |
| `StopCurrentState()` | `public void` | 调用当前状态退出回调 |
| `GameUpdate()` | `public void` | 更新当前状态 |
| 序列化字段 | — | 未声明 Unity 序列化字段 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类不是 `MonoBehaviour`。
- `GameUpdate()` 由具体状态机显式调用。

## 执行链（按真实顺序）

1. 构造时创建空的状态字典。
2. `SetState<T>()` 检查字典；未缓存时用反射创建状态并存入字典。
3. 切换前对非空的旧状态调用 `OnExit()`，然后将目标实例设为当前状态。
4. `GameUpdate()` 对非空当前状态调用 `GameUpdate()`；`StopCurrentState()` 对其调用 `OnExit()`。

## 它调用了谁

- `Activator.CreateInstance()` —— 按运行时类型创建状态对象。
- [[概念 · CSharp 反射创建状态]] —— `SetState<KnightIdleState>()` 首次使用时以当前状态机为构造参数创建并缓存状态。
- [[通用状态机通过反射创建状态的调用方式是什么]] —— 对应的原始问题记录。
- [[脚本 · PlayerStateMachine]] —— 派生状态机复用本类的状态管理入口。
- `IState.OnExit()` / `IState.GameUpdate()` —— 对当前状态调用回调。

## 谁调用了它

- [[脚本 · PlayerStateMachine]] —— 继承本类。
- [[脚本 · IPlayer]] —— 通过 `PlayerStateMachine.GameUpdate()` 驱动状态更新。
- [[脚本 · Knight]]、[[脚本 · KnightIdleState]]、[[脚本 · KnightWalkState]] —— 调用继承的 `SetState<T>()` 切换状态。

## 用到的知识点

- [[概念 · 泛型]]
- [[概念 · CSharp 反射创建状态]]

## 我还没搞懂的地方

- [ ]

