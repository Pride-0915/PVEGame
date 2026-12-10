---
type: script
code_path: ../Assets/Scripts/Mediator/AbstractMediator.cs
class: AbstractMediator
base:
namespace:
tags: [unity, 脚本, 中介者, 泛型]
status: 待补讲解
created: 2026-12-10
modified: 2026-12-10
---

# 脚本 · AbstractMediator

> **一句话职责**：

## 这个类在干什么

- 它负责：
- 它不负责：
- 为什么单独成一个类：

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `controllers` | `List<AbstractController>` 字段 | 保存登记的控制器 |
| `AbstractMediator()` | 构造函数 | 初始化控制器列表 |
| `RegisterController(AbstractController controller)` | `public void` | 将控制器追加到列表 |
| `GetController<T>() where T : AbstractController` | `public T` 泛型方法 | 用运行时类型判断查找并返回匹配控制器 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类不是 `MonoBehaviour`。
- 登记和查询由普通 C# 调用方显式执行。

## 执行链（按真实顺序）

1. [[脚本 · GameMediator]] 构造时调用本类构造函数，创建控制器列表。
2. 调用 `RegisterController()` 时，将控制器追加到列表。
3. 调用 `GetController<T>()` 时，按顺序遍历列表并用 `is T` 判断类型。
4. 找到匹配项时用 `as T` 返回；遍历结束仍未找到时返回 `default(T)`。

## 它调用了谁

- [[脚本 · AbstractController]] —— 作为列表元素的基类类型和泛型约束。

## 用到的知识点

- [[概念 · CSharp 泛型类型参数约束]]
- [[概念 · CSharp is 运算符]]
- [[概念 · CSharp as 运算符]]
- [[概念 · foreach 集合遍历]]
- [[概念 · 中介者模式]]

## 我还没搞懂的地方

- [ ]
