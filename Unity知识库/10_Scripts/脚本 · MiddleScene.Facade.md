---
type: script
title: "脚本 · MiddleScene.Facade"
code_path: ../Assets/Scripts/Facade/MiddleScene/Facade.cs
class: Facade
base: AbstractFacade
namespace: MiddleScene
tags: [unity, 脚本, Facade, 中间场景]
status: 待补讲解
created: 2026-12-02
modified: 2026-12-02
---

# 脚本 · MiddleScene.Facade

> **一句话职责**：

## 这个类在干什么

- 它负责：
- 它不负责：
- 为什么单独成一个类：

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `m_playerController` | `PlayerController` 字段 | 保存玩家控制器引用 |
| `OnInit()` | `protected override void` | 创建控制器并登记到 `GameMediator` |
| `OnUpdate()` | `protected override void` | 调用基类更新并更新控制器 |
| 序列化字段 | — | 未声明 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类未继承 `MonoBehaviour`。
- `OnInit()` / `OnUpdate()` 是 `AbstractFacade` 的覆写方法，不是 Unity 生命周期回调。

## 执行链（按真实顺序）

1. [[脚本 · MiddleSceneGameLoop]] 创建 `MiddleScene.Facade` 并逐帧调用其 `GameUpdate()`。
2. [[脚本 · AbstractFacade]] 的更新流程虚分派到本类 `OnUpdate()`。
3. 首次更新时，`base.OnUpdate()` 触发本类 `OnInit()`。
4. `OnInit()` 创建 `PlayerController` 并调用 `GameMediator.Instance.RegisterController(...)`。
5. `OnUpdate()` 调用 `m_playerController.GameUpdate()`。

## 它调用了谁

- [[脚本 · AbstractFacade]] —— 调用基类 `OnInit()` / `OnUpdate()`。
- `PlayerController` —— 创建实例并逐帧调用 `GameUpdate()`。
- `GameMediator` —— 登记新建的控制器。

## 用到的知识点

- [[概念 · 外观模式 Facade]]
- [[概念 · 中介者模式]]
- [[概念 · CSharp 虚方法与重写]]
- [[概念 · CSharp protected 访问修饰符]]
- [[概念 · CSharp 命名空间]]

## 我还没搞懂的地方

