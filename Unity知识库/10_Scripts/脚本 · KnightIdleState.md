---
type: script
code_path: ../Assets/Scripts/StateMachine/PlayerStateMachine/Knight/KnightIdleState.cs
class: KnightIdleState
base: IPlayerState
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, 状态机, 骑士]
status: 待补讲解
created: 2026-12-10
modified: 2026-12-10
---

# 脚本 · KnightIdleState

> **一句话职责**：

## 这个类在干什么

- 它负责：在进入待机状态时设置 Animator 标记并停止刚体，在每次状态更新时读取水平/垂直输入並在有输入时请求切换状态；输入是玩家输入轴，产出是待机表现、停止状态或行走状态切换请求。
- 它不负责：不直接实现行走移动，也不自行创建或更新状态机。
- 为什么单独成一个类：将骑士待机阶段的进入、输入判断和退出清理集中为一个状态。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `KnightIdleState(PlayerStateMachine machine)` | 构造函数 | 将玩家状态机传给状态基类 |
| `OnEnter()` | `protected override void` | 设置待机动画标记并停止刚体 |
| `OnUpdate()` | `protected override void` | 读取输入；有方向输入时请求切换到行走状态 |
| `OnExit()` | `public override void` | 调用基类退出逻辑并清除待机动画标记 |
| `hor` / `ver` / `moveDir` | 字段 | 保存水平、垂直输入及组合后的方向 |
| 序列化字段 | — | 未声明 Unity 序列化字段 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类不是 `MonoBehaviour`。
- 状态回调由 [[脚本 · IState]] 和状态机的显式更新链触发。

## 执行链（按真实顺序）

1. [[脚本 · Knight]] 初始化时通过状态机请求 `KnightIdleState`。
2. 首次状态更新时，[[脚本 · IState]] 完成初始化并进入 `OnUpdate()`。
3. 首次进入时执行 `OnEnter()`，设置待机标记并清零刚体速度。
4. 读取水平和垂直输入；有输入时调用 [[脚本 · PlayerStateMachine]] 切换到 [[脚本 · KnightWalkState]]。
5. 切出时执行 `OnExit()`，重置进入标记并清除待机标记。

## 它调用了谁

- [[脚本 · IPlayerState]] —— 调用玩家状态基类的回调和状态机入口。
- [[脚本 · PlayerStateMachine]] —— 请求切换到行走状态。
- [[脚本 · KnightWalkState]] —— 作为有移动输入时的目标状态。

## 谁调用了它

- [[脚本 · Knight]] —— 将本状态设为初始状态。
- [[脚本 · KnightWalkState]] —— 无移动输入时请求切回本状态。
- [[脚本 · IStateMachine]] —— 经当前状态引用调用状态更新和退出方法。

## 用到的知识点

- [[概念 · 状态机]]
- [[概念 · CSharp 虚方法与重写]]
- [[概念 · 泛型]]

## 我还没搞懂的地方

- [ ]
