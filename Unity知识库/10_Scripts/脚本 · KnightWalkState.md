---
type: script
code_path: ../Assets/Scripts/StateMachine/PlayerStateMachine/Knight/KnightWalkState.cs
class: KnightWalkState
base: IPlayerState
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, 状态机, 骑士]
status: 待补讲解
created: 2026-12-10
modified: 2026-12-10
---

# 脚本 · KnightWalkState

> **一句话职责**：

## 这个类在干什么

- 它负责：在每次状态更新时读取水平/垂直输入，有输入时按归一化方向和时间步长移动玩家并更新水平方向朝向，无输入时请求切回待机状态；输入是玩家输入轴，产出是玩家位移、朝向变化或状态切换请求。
- 它不负责：不处理场景物体查找，也不实现待机状态的动画与刚体停止逻辑。
- 为什么单独成一个类：将骑士行走阶段的移动、朝向和离开条件集中为一个状态。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `KnightWalkState(PlayerStateMachine machine)` | 构造函数 | 将玩家状态机传给状态基类 |
| `OnUpdate()` | `protected override void` | 读取输入、移动角色、更新朝向并判断是否回到待机 |
| `hor` / `ver` / `moveDir` | 字段 | 保存水平、垂直输入及组合后的方向 |
| 序列化字段 | — | 未声明 Unity 序列化字段 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类不是 `MonoBehaviour`。
- 状态更新由 [[脚本 · IState]] 和状态机的显式更新链触发。

## 执行链（按真实顺序）

1. [[脚本 · KnightIdleState]] 检测到方向输入后，请求状态机切换到本状态。
2. 首次状态更新时，[[脚本 · IState]] 完成初始化；基类更新逻辑首次进入时触发 `OnEnter()`。
3. `OnUpdate()` 读取输入；有输入时按归一化方向和 `Time.deltaTime` 移动角色。
4. 水平输入为正或负时更新 [[脚本 · IPlayer]] 的朝向；纯垂直输入保留原朝向。
5. 没有方向输入时，通过 [[脚本 · PlayerStateMachine]] 切换回 [[脚本 · KnightIdleState]]。

## 它调用了谁

- [[脚本 · IPlayerState]] —— 调用玩家状态基类的更新逻辑和状态机入口。
- [[脚本 · PlayerStateMachine]] —— 请求切换回待机状态。
- [[脚本 · KnightIdleState]] —— 作为无移动输入时的目标状态。
- [[脚本 · IPlayer]] —— 设置玩家朝向。

## 谁调用了它

- [[脚本 · KnightIdleState]] —— 有移动输入时请求切换到本状态。
- [[脚本 · IStateMachine]] —— 经当前状态引用调用状态更新和退出方法。

## 用到的知识点

- [[概念 · 状态机]]
- [[概念 · CSharp 虚方法与重写]]
- [[概念 · 泛型]]

## 我还没搞懂的地方

- [ ]
