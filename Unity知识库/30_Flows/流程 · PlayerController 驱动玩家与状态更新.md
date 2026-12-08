---
type: flow
flow: "流程 · PlayerController 驱动玩家与状态更新"
entry: "[[脚本 · MiddleScene.Facade]] 调用 PlayerController.GameUpdate()"
status: 待核对
created: 2026-12-08
modified: 2026-12-08
---

# 流程 · PlayerController 驱动玩家与状态更新

## 入口与出口

- 触发：场景 Facade 调用 `PlayerController.GameUpdate()`。
- 最终副作用：每次控制器更新调用玩家更新；若当前状态非空，状态机继续更新当前状态。
- 范围：整理今天点名的控制器、工厂、玩家对象与状态机脚本。`SetState<T>()` 的具体调用方以及 `IState` 的实现未在本次点名源码中核实。

## 按执行顺序

1. [[脚本 · MiddleScene.Facade]] 调用 [[脚本 · PlayerController]] 的 `GameUpdate()`。
2. [[脚本 · AbstractController]] 首次执行时设置初始化标记，并虚分派到 `PlayerController.OnInit()`。
3. `OnInit()` 通过 [[脚本 · PlayerFactory]] 请求 `PlayerType.Knight`；工厂查找名为 `Knight` 的场景物体，创建 `Knight`，并作为 [[脚本 · IPlayer]] 保存到 `MainPlayer`。
4. 控制器基类根据 `isRun` 选择运行前或运行中更新入口，之后每次都会调用 `AlwaysUpdate()`。
5. `PlayerController.AlwaysUpdate()` 调用 `MainPlayer.GameUpdate()`；[[脚本 · ICharacter]] 首次执行时虚分派到 `IPlayer.OnInit()`。
6. `IPlayer.OnInit()` 创建 [[脚本 · PlayerStateMachine]]，并查找 `Sprite` 子物体上的 [[概念 · Animator]]。
7. `ICharacter.GameUpdate()` 继续调用 `OnCharacterUpdate()`；`IPlayer.OnCharacterUpdate()` 先调用基类逻辑（首次执行 `OnCharacterStart()`），再更新玩家状态机。
8. [[脚本 · PlayerStateMachine]] 继承 [[脚本 · IStateMachine]] 的 `GameUpdate()`；如果 `currentState` 非空，则调用当前状态的 `GameUpdate()`。
9. 外部调用 `SetState<T>()` 时，状态机在需要时通过反射创建并缓存状态，调用旧状态的 `OnExit()`，再将目标状态设为当前状态。该调用点未在今日点名源码中确认。
10. 若当前状态是 [[脚本 · IPlayerState]] 的具体派生类，其状态初始化流程会从状态机取得玩家，并查找玩家的 `GameObject`、`Rigidbody2D` 与 `Animator`。

## 时序图

```mermaid
flowchart TD
  A[场景 Facade 调用 PlayerController.GameUpdate] --> B[AbstractController.GameUpdate]
  B --> C{首次控制器更新?}
  C -- 是 --> D[PlayerController.OnInit]
  D --> E[PlayerFactory.Instance.GetPlayer Knight]
  E --> F[GameObject.Find Knight]
  F --> G[new Knight obj]
  G --> H[MainPlayer 保存为 IPlayer]
  C -- 否 --> I{isRun?}
  H --> I
  I -- 否 --> J[OnBeforeRunUpdate]
  I -- 是 --> K[OnAfterRunUpdate]
  J --> L[AlwaysUpdate]
  K --> L
  L --> M[MainPlayer.GameUpdate]
  M --> N[ICharacter.GameUpdate]
  N --> O{首次角色更新?}
  O -- 是 --> P[IPlayer.OnInit]
  P --> Q[new PlayerStateMachine this]
  P --> R[查找 Sprite 并取得 Animator]
  O -- 否 --> S[IPlayer.OnCharacterUpdate]
  Q --> S
  R --> S
  S --> T[基类首次调用 OnCharacterStart]
  T --> U[PlayerStateMachine.GameUpdate]
  U --> V[IStateMachine.GameUpdate]
  V --> W{currentState 非空?}
  W -- 是 --> X[currentState.GameUpdate]
  W -- 否 --> Y[本次没有状态更新]
  X -.若为玩家状态，首次更新会初始化玩家引用和组件.-> Z[IPlayerState.OnInit]
  AA[外部调用 SetState T] --> AB{状态已缓存?}
  AB -- 否 --> AC[Activator.CreateInstance 并缓存]
  AB -- 是 --> AD[复用缓存状态]
  AC --> AE[退出旧状态并设为 currentState]
  AD --> AE
  AE --> V
```

## 每一步的数据变化

| 步骤 | 输入 | 输出 | 状态变化 |
|---|---|---|---|
| 1-3 | 玩家类型 `Knight` | `IPlayer` 实例 | 工厂查找场景物体并将玩家保存到 `MainPlayer` |
| 4 | 控制器运行标记 | 阶段更新回调 | 首次回调标记更新；运行开关决定运行前/运行中分支 |
| 5-6 | `MainPlayer` | 状态机与 Animator 引用 | `ICharacter` 初始化标记置位，玩家组件被缓存 |
| 7-8 | 当前玩家与状态机 | 当前状态更新（若存在） | 状态对象接收一次 `GameUpdate()` 调用 |
| 9 | 状态类型 `T` | 缓存或新建的状态实例 | 旧状态退出，`currentState` 指向目标实例 |
| 10 | 玩家状态机 | 玩家对象及组件引用 | 具体玩家状态初始化自己的运行数据 |

## 分支与待核对

- `AbstractController.GameUpdate()` 中 `isRun == false` 时走运行前更新，否则走运行中更新；两条路径之后都会调用 `AlwaysUpdate()`。
- 当前状态为空时，`IStateMachine.GameUpdate()` 不执行状态更新。
- 本次没有读取 `IState` 与具体玩家状态源码；`SetState<T>()` 的实际触发方和状态初始化的完整细节仍需结合对应脚本确认。

## 涉及的概念

- [[概念 · CSharp 抽象类]]
- [[概念 · CSharp 虚方法与重写]]
- [[概念 · Unity 中的 GameObject]]
- [[概念 · Transform]]
- [[概念 · Animator]]

