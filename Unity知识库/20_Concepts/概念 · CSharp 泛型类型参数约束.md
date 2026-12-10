---
type: concept
concept: 概念 · CSharp 泛型类型参数约束
aliases:
  - 泛型约束
  - where 约束
tags: [概念, CSharp, 泛型, 类型安全]
status: 待补讲解
created: 2026-12-10
---

# 概念 · CSharp 泛型类型参数约束

原始理解: [[认识Csharp泛型类型参数约束]]

> **一句话定义**：

## 为什么需要它 / 它解决什么问题

## 最小例子

```csharp
public T GetController<T>() where T : AbstractController
```

`where T : AbstractController` 限制调用时的 `T` 必须是 `AbstractController` 或其派生类型。

## 常见坑

- 约束限定类型参数，并不负责创建对象；实际创建逻辑仍由方法体决定。
- 具体项目的 `SetState<T>()` 没有声明 `where` 约束，不要把该约束误认为状态机创建状态的编译期保证。

## 在项目里哪里用到

- [[脚本 · AbstractMediator]]
- [[脚本 · IPanel]]

## 我还没搞懂的地方

## 相关概念

- [[概念 · 泛型]]
