---
type: script
code_path: ../Assets/Scripts/Controller/AbstractController.cs
class: AbstractController
base: "System.Object (implicit)"
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, 控制器, 抽象类]
status: 待补讲解
created: 2026-12-08
modified: 2026-12-08
---

# 脚本 · AbstractController

> **一句话职责**：

## 这个类在干什么

- 它负责：接收上层对 `GameUpdate()` 的调用，按初始化标记和运行开关依次驱动控制器阶段回调，并每次执行 `AlwaysUpdate()`；输入是显式更新调用及运行开关状态，产出是派生控制器的阶段行为。
- 它不负责：不自行订阅 Unity 生命周期，也不决定具体控制器阶段中的游戏行为。
- 为什么单独成一个类：将初始化、运行前/运行中阶段和常驻更新的共同调度集中到基类。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `GameUpdate()` | `public void` | 根据初始化和运行标记分发控制器更新阶段 |
| `OnInit()` | `protected virtual void` | 初始化扩展点 |
| `OnBeforeRunStart()` / `OnBeforeRunUpdate()` | `protected virtual void` | 运行前阶段的一次性回调与更新入口 |
| `OnAfterRunStart()` / `OnAfterRunUpdate()` | `protected virtual void` | 运行阶段的一次性回调与更新入口 |
| `AlwaysUpdate()` | `protected virtual void` | 每次 `GameUpdate()` 都执行的更新入口 |
| `TurnOnController()` / `TurnOffController()` | `public void` | 切换运行标记 |
| `isInit` / `isRun` / `isBeforeRunStart` / `isAfterRunStart` | `private bool` 字段 | 记录初始化、运行阶段及一次性回调状态 |
| 序列化字段 | — | 未声明 Unity 序列化字段 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类未继承 `MonoBehaviour`。
- `GameUpdate()` 是由上层显式调用的普通 C# 更新入口。

## 执行链（按真实顺序）

1. 调用 `GameUpdate()`；首次调用时设置初始化标记并调用 `OnInit()`。
2. 根据 `isRun` 调用 `OnBeforeRunUpdate()` 或 `OnAfterRunUpdate()`。
3. 阶段更新入口首次执行时，设置对应标记并调用一次性开始回调。
4. 每次都调用 `AlwaysUpdate()`。
5. [[脚本 · PlayerController]] 覆写上述虚方法以提供玩家控制器行为。

## 它调用了谁

- `OnInit()`、`OnBeforeRunUpdate()`、`OnAfterRunUpdate()`、`AlwaysUpdate()` —— 通过虚方法分派到子类实现。
- `OnBeforeRunStart()` / `OnAfterRunStart()` —— 首次进入对应更新阶段时调用。

## 谁调用了它

- [[脚本 · PlayerController]]、[[脚本 · MainMenuScene.UIController]] —— 继承本类并由各自的 `GameUpdate()` 入口驱动基类流程。

## 用到的知识点

- [[概念 · CSharp 抽象类]]
- [[概念 · CSharp 虚方法与重写]]

## 我还没搞懂的地方

- [ ]

