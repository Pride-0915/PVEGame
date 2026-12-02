---
type: flow
flow: "流程 · 中间场景 Facade 初始化与逐帧更新"
entry: Unity 调用 MiddleSceneGameLoop.Start()
status: 待核对
created: 2026-12-02
modified: 2026-12-02
---

# 流程 · 中间场景 Facade 初始化与逐帧更新

## 入口与出口

- 触发：Unity 调用 `MiddleSceneGameLoop.Start()`。
- 最终副作用：创建 `PlayerController`、登记到 `GameMediator`，并在后续每帧调用其 `GameUpdate()`。
- 发生在哪个场景 / 哪个帧阶段：中间场景；`Start()` 后进入每帧 `Update()`。

## 按执行顺序

1. [[脚本 · MiddleSceneGameLoop]] 的 `Start()` 创建 `MiddleScene.Facade`。
2. Unity 每帧调用 `MiddleSceneGameLoop.Update()`，转调 Facade 的 `GameUpdate()`。
3. [[脚本 · AbstractFacade]] 的 `GameUpdate()` 调用虚方法 `OnUpdate()`，运行时分派到 [[脚本 · MiddleScene.Facade]]。
4. `MiddleScene.Facade.OnUpdate()` 调用 `base.OnUpdate()`。
5. 首次更新时，基类将 `isInit` 设为 `true`，再分派到子类 `OnInit()`。
6. 子类 `OnInit()` 创建 `PlayerController` 并将其登记到 `GameMediator`。
7. 返回子类 `OnUpdate()` 后，调用 `PlayerController.GameUpdate()`；后续每帧跳过初始化并继续更新控制器。

## 时序图

```mermaid
flowchart TD
  A[Unity 调用 MiddleSceneGameLoop.Start] --> B[new MiddleScene.Facade]
  B --> C[Unity 每帧调用 MiddleSceneGameLoop.Update]
  C --> D[facade.GameUpdate]
  D --> E[AbstractFacade.GameUpdate]
  E --> F[MiddleScene.Facade.OnUpdate]
  F --> G[base.OnUpdate]
  G --> H{isInit?}
  H -- 否：首次 --> I[isInit = true]
  I --> J[虚分派到 MiddleScene.Facade.OnInit]
  J --> K[base.OnInit 空实现]
  K --> L[new PlayerController]
  L --> M[GameMediator.Instance.RegisterController]
  M --> N[返回 OnUpdate]
  H -- 是：后续帧 --> N
  N --> O[PlayerController.GameUpdate]
  O -.后续内部调用方未读取/未核实.-> P[Knight 的创建与初始化链待核实]
  Q[UnityTool.Instance 首次访问] --> R[延迟创建 UnityTool]
  R --> S[GetComponentFromChildren<T> 可被调用方使用]
  T[Knight 构造函数] --> U[base(obj)]
  V[Knight.OnInit：触发方待核实] --> W[base.OnInit]
  W --> X[SetState<KnightIdleState>]
```

## 每一步的数据变化

| 步骤 | 输入 | 输出 | 状态变化 |
|---|---|---|---|
| 1 | Unity 生命周期进入 `Start()` | `MiddleScene.Facade` 实例 | `facade` 字段被赋值 |
| 2 | 每帧的 `Update()` | `GameUpdate()` 调用 | 开始一次 Facade 更新 |
| 3 | `GameUpdate()` | 虚分派到实际 Facade 的 `OnUpdate()` | 执行具体场景更新 |
| 4 | `isInit == false` | 子类 `OnInit()` | `isInit` 先设为 `true` |
| 5 | 初始化入口 | `PlayerController` 实例 | 控制器字段被赋值并登记 |
| 6 | 控制器更新入口 | `PlayerController.GameUpdate()` | 控制器内部变化未在本次范围核实 |

## 分支与异常路径

- `isInit` 为真时不再执行 `OnInit()`，但仍继续更新控制器。
- `Knight` 的构造与 `OnInit()` 触发方，以及 `UnityTool` 的实际调用方，未在点名脚本中确认。

## 涉及的概念

- [[概念 · Unity 生命周期方法]]
- [[概念 · C# 抽象类]]
- [[概念 · C# 虚方法与重写]]
- [[概念 · Facade 外观模式]]
- [[概念 · 中介者模式]]

## 我还没核对的地方

- [ ] 核实 `PlayerController.GameUpdate()` 如何创建或更新 `Knight`。
- [ ] 核实 `GameMediator.RegisterController()` 登记后的读取方。
- [ ] 核实 `MiddleSceneGameLoop.facade` 在 Unity Inspector 中的序列化表现。

