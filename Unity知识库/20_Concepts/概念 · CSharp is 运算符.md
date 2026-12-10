---
type: concept
concept: 概念 · CSharp is 运算符
aliases:
  - is
  - 类型检查
tags: [概念, CSharp, 类型检查]
status: 待补讲解
created: 2026-12-10
---

# 概念 · CSharp is 运算符

原始理解: [[认识is]]

> **一句话定义**：

## 为什么需要它 / 它解决什么问题

## 最小例子

```csharp
if (controller is T)
{
    return controller as T;
}
```

项目中它检查列表里的对象是否能按运行时类型作为 `T` 使用。

## 常见坑

- `is` 负责类型判断；它本身不返回转换后的对象。
- 与 `as` 连用时会分别做判断和转换；关联 [[概念 · CSharp as 运算符]]。

## 在项目里哪里用到

- [[脚本 · AbstractMediator]]
- [[脚本 · IPanel]]

## 我还没搞懂的地方

## 相关概念

- [[概念 · CSharp 泛型类型参数约束]]
- [[概念 · CSharp as 运算符]]
