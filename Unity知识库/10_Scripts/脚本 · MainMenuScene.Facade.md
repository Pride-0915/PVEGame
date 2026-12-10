---
type: script
code_path: ../Assets/Scripts/Facade/MainMenuScene/Facade.cs
class: Facade
base: AbstractFacade
namespace: MainMenuScene
interfaces: []
tags: [unity, 脚本, Facade, 主菜单]
status: 待补讲解
created: 2026-12-10
modified: 2026-12-10
---

# 脚本 · MainMenuScene.Facade

> **一句话职责**：

## 这个类在干什么

- 它负责：在基类首次更新触发的 `OnInit()` 中创建 `PlayerController` 并向 `GameMediator` 登记，之后每次更新控制器；输入是基类更新调用，产出是已登记且逐帧更新的控制器。
- 它不负责：不直接实现玩家控制器或 UI 面板的具体行为。
- 为什么单独成一个类：为主菜单场景组织控制器的创建、登记和更新。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `m_PlayerController` | `PlayerController` 字段 | 保存主菜单场景的玩家控制器 |
| `OnInit()` | `protected override void` | 调用基类初始化、创建控制器并登记到中介者 |
| `OnUpdate()` | `protected override void` | 确保初始化后逐帧更新控制器 |
| 序列化字段 | — | 未声明 Unity 序列化字段 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类不是 `MonoBehaviour`。
- `OnInit()` / `OnUpdate()` 是 [[脚本 · AbstractFacade]] 的覆写扩展点。

## 执行链（按真实顺序）

1. [[脚本 · MainMenuGameLoop]] 创建本类并逐帧调用其更新入口。
2. 首次 `OnUpdate()` 调用基类更新流程，继而触发 `OnInit()`。
3. `OnInit()` 创建 [[脚本 · PlayerController]]，再通过 [[脚本 · GameMediator]] 登记该控制器。
4. `OnUpdate()` 调用控制器的 `GameUpdate()`。

## 它调用了谁

- [[脚本 · AbstractFacade]] —— 调用基类初始化与更新逻辑。
- [[脚本 · PlayerController]] —— 创建并逐帧更新。
- [[脚本 · GameMediator]] —— 登记创建的控制器。

## 谁调用了它

- [[脚本 · MainMenuGameLoop]] —— 创建本类并逐帧调用继承的 `GameUpdate()`。

## 用到的知识点

- [[概念 · 外观模式 Facade]]
- [[概念 · 中介者模式]]
- [[概念 · CSharp 虚方法与重写]]
- [[概念 · CSharp 命名空间]]

## 我还没搞懂的地方

- [ ]
