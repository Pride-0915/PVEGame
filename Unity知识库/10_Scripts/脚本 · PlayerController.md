---
type: script
code_path: ../Assets/Scripts/Controller/MiddleScene/PlayerController.cs
class: PlayerController
base: AbstractController
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, 控制器, 玩家]
status: 待补讲解
created: 2026-12-08
modified: 2026-12-08
---

# 脚本 · PlayerController

> **一句话职责**：

## 这个类在干什么

- 它负责：在控制器初始化时通过 `PlayerFactory` 请求骑士玩家并保存为 `MainPlayer`，之后每次常驻更新调用玩家的 `GameUpdate()`；输入是控制器基类更新流程，产出是玩家对象更新调用。
- 它不负责：不自行查找场景物体或实现骑士状态行为。
- 为什么单独成一个类：将玩家实例的获取和逐次更新接入通用控制器流程。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `MainPlayer` | `IPlayer` 属性 | 保存控制器管理的玩家对象 |
| `PlayerController()` | 构造函数 | 创建控制器实例 |
| `OnInit()` | `protected override void` | 通过工厂取得骑士玩家并保存 |
| `AlwaysUpdate()` | `protected override void` | 调用玩家对象的更新入口 |
| 序列化字段 | — | 未声明 Unity 序列化字段 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类未继承 `MonoBehaviour`。
- 更新由 [[脚本 · AbstractController]] 的 `GameUpdate()` 驱动。

## 执行链（按真实顺序）

1. 首次进入继承来的 `GameUpdate()` 时，基类流程虚分派到 `OnInit()`。
2. `OnInit()` 调用 `PlayerFactory.Instance.GetPlayer(PlayerType.Knight)`，将结果保存到 `MainPlayer`。
3. 基类根据运行标记执行阶段更新，然后调用覆写的 `AlwaysUpdate()`。
4. `AlwaysUpdate()` 调用 `MainPlayer.GameUpdate()`。

## 它调用了谁

- [[脚本 · AbstractController]] —— 调用基类初始化与更新逻辑。
- [[脚本 · PlayerFactory]] —— 请求创建骑士玩家对象。
- [[脚本 · IPlayer]] —— 每次控制器更新时调用玩家的 `GameUpdate()`。

## 谁调用了它

- [[脚本 · MiddleScene.Facade]]、[[脚本 · MainMenuScene.Facade]] —— 创建本类、登记到中介者并调用 `GameUpdate()`。

## 用到的知识点

- [[概念 · CSharp 虚方法与重写]]

## 我还没搞懂的地方

- [ ]

