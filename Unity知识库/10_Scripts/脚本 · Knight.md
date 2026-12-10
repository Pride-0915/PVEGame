---
type: script
title: "脚本 · Knight"
code_path: ../Assets/Scripts/Character/Player/Knight.cs
class: Knight
base: IPlayer
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, 玩家角色, 状态机]
status: 待补讲解
created: 2026-12-02
modified: 2026-12-02
---

# 脚本 · Knight

> **一句话职责**：

## 这个类在干什么

- 它负责：接收骑士对应的 `GameObject` 并传给玩家基类，在初始化时将玩家状态机切换到待机状态；输入是场景物体引用和基类初始化调用，产出是完成初始化的骑士玩家及其初始状态。
- 它不负责：不查找场景物体，也不实现待机和行走状态的持续逻辑。
- 为什么单独成一个类：为骑士类型提供具体构造和初始状态设置。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `Knight(GameObject obj)` | 构造函数 | 接收 `GameObject` 并传给基类 |
| `OnInit()` | `protected override void` | 调用基类初始化并设置初始状态 |
| 序列化字段 | — | 未声明 |

## 生命周期落点

- Unity 生命周期方法：未命中；`Knight` 未继承 `MonoBehaviour`。
- `OnInit()` 是类方法，不是 Unity 生命周期回调；本次点名文件中未确认其触发方。

## 执行链（按真实顺序）

1. `Knight(GameObject obj)` 将参数传给基类构造函数。
2. `OnInit()` 调用 `base.OnInit()`。
3. `OnInit()` 调用 `m_StateMachine.SetState<KnightIdleState>()`。

## 它调用了谁

- 基类的 `OnInit()`。
- `m_StateMachine.SetState<KnightIdleState>()`；状态机及其调用者未在本次点名范围内核实。

## 谁调用了它

- [[脚本 · PlayerFactory]] —— 创建 `Knight` 并将其作为 `IPlayer` 返回。

## 用到的知识点

- [[概念 · CSharp 抽象类]]
- [[概念 · CSharp 虚方法与重写]]
- [[概念 · 泛型]]

## 我还没搞懂的地方

