---
type: concept
concept: 概念 · CSharp 反射创建状态
aliases:
  - Activator.CreateInstance
  - 反射创建对象
tags: [概念, CSharp, 反射, 状态机]
status: 待补讲解
created: 2026-12-10
---

# 概念 · CSharp 反射创建状态

原始理解: [[通用状态机通过反射创建状态的调用方式是什么]]

> **一句话定义**：

## 为什么需要它 / 它解决什么问题

## 最小例子

状态切换处用类型参数指定目标状态：

```csharp
SetState<KnightIdleState>();
```

`IStateMachine.SetState<T>()` 首次遇到该类型时，调用 `Activator.CreateInstance(typeof(T), this)`，把当前状态机作为构造参数，再将创建结果转成 `IState` 并缓存。`KnightIdleState` 对应的构造函数接收 `PlayerStateMachine`。

## 常见坑

- 目标状态需要有能接收该状态机实例的可访问构造函数；构造函数签名不匹配会在运行时创建失败。
- 该 `SetState<T>()` 没有 `where T : IState` 编译期约束；转成 `IState` 的要求由运行时承担。
- 第一次切入某个状态类型才创建实例；之后从字典复用缓存实例。

## 在项目里哪里用到

- [[脚本 · IStateMachine]]
- [[脚本 · KnightIdleState]]
- [[脚本 · KnightWalkState]]

## 我还没搞懂的地方

## 相关概念

- [[概念 · 状态机]]
- [[概念 · 泛型]]
