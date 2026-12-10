---
type: script
title: "脚本 · AbstractFacade"
code_path: ../Assets/Scripts/Facade/AbstractFacade.cs
class: AbstractFacade
base: "System.Object (implicit)"
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, Facade, 抽象类]
status: 待补讲解
created: 2026-12-02
modified: 2026-12-02
---

# 脚本 · AbstractFacade

> **一句话职责**：

## 这个类在干什么

- 它负责：接收场景循环对 `GameUpdate()` 的调用，转发到可覆写的 `OnUpdate()`，并在首次更新时调用 `OnInit()`；输入是显式更新调用，产出是派生场景 Facade 的初始化与更新流程。
- 它不负责：不创建具体场景控制器，也不实现具体场景的更新内容。
- 为什么单独成一个类：为各场景 Facade 提供相同的公开更新入口和一次性初始化流程。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `isInit` | `private bool` 字段 | 记录此 Facade 实例是否已初始化 |
| `GameUpdate()` | `public void` | 转交给 `OnUpdate()` |
| `OnInit()` | `protected virtual void` | 初始化扩展点 |
| `OnUpdate()` | `protected virtual void` | 管理首次初始化的更新流程 |
| 序列化字段 | — | 未声明 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类未继承 `MonoBehaviour`。
- `GameUpdate()` / `OnUpdate()` / `OnInit()` 均为普通 C# 方法。

## 执行链（按真实顺序）

1. [[脚本 · MiddleSceneGameLoop]] 每帧调用 `GameUpdate()`。
2. `GameUpdate()` 调用虚方法 `OnUpdate()`，运行时由实际对象类型决定实现。
3. [[脚本 · MiddleScene.Facade]] 的 `OnUpdate()` 调用 `base.OnUpdate()`。
4. 首次进入基类 `OnUpdate()` 时设置 `isInit`，再虚分派到具体 Facade 的 `OnInit()`。

## 它调用了谁

- [[脚本 · MiddleScene.Facade]] —— 通过虚方法分派进入具体场景实现。

## 谁调用了它

- [[脚本 · MiddleScene.Facade]]、[[脚本 · MainMenuScene.Facade]] —— 继承本类。
- [[脚本 · MiddleSceneGameLoop]]、[[脚本 · MainMenuGameLoop]] —— 通过具体 Facade 调用继承的 `GameUpdate()` 入口。

## 用到的知识点

- [[概念 · CSharp 抽象类]]
- [[概念 · CSharp 虚方法与重写]]
- [[概念 · 外观模式 Facade]]

## 我还没搞懂的地方

