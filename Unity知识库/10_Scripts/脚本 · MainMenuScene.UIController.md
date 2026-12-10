---
type: script
code_path: ../Assets/Scripts/Controller/MainMenuScene/UIController.cs
class: UIController
base: AbstractController
namespace: MainMenuScene
interfaces: []
tags: [unity, 脚本, 控制器, UI, 主菜单]
status: 待补讲解
created: 2026-12-10
modified: 2026-12-10
---

# 脚本 · MainMenuScene.UIController

> **一句话职责**：

## 这个类在干什么

- 它负责：在控制器首次更新时创建 `PanelRoot`，并在每次常驻更新中调用根面板的 `GameUpdate()`；输入是控制器基类的更新流程，产出是根面板更新调用。
- 它不负责：不创建场景 Facade，也不实现根面板的具体按钮行为。
- 为什么单独成一个类：将主菜单根面板的持有与更新接入通用控制器流程。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `rootPanel` | `PanelRoot` 字段 | 保存主菜单根面板 |
| `UIController()` | 构造函数 | 创建控制器实例 |
| `OnInit()` | `protected override void` | 创建根面板 |
| `AlwaysUpdate()` | `protected override void` | 每次控制器更新时更新根面板 |
| 序列化字段 | — | 未声明 Unity 序列化字段 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类不是 `MonoBehaviour`。
- 更新入口由 [[脚本 · AbstractController]] 的 `GameUpdate()` 显式驱动。

## 执行链（按真实顺序）

1. 首次调用 `GameUpdate()` 时，控制器基类流程触发 `OnInit()`。
2. `OnInit()` 调用基类实现并创建 [[脚本 · PanelRoot]]。
3. 基类每次更新都会调用 `AlwaysUpdate()`。
4. `AlwaysUpdate()` 调用根面板的 `GameUpdate()`。

## 它调用了谁

- [[脚本 · AbstractController]] —— 复用控制器初始化与更新流程。
- [[脚本 · PanelRoot]] —— 创建并逐次调用面板更新入口。

## 谁调用了它

- 本次读取的 23 个点名脚本中未发现 `UIController` 的实例化或显式调用点。

## 用到的知识点

- [[概念 · Panel]]
- [[概念 · CSharp 虚方法与重写]]
- [[概念 · CSharp 命名空间]]

## 我还没搞懂的地方

- [ ]
