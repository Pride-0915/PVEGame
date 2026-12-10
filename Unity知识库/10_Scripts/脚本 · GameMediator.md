---
type: script
code_path: ../Assets/Scripts/Mediator/GameMediator.cs
class: GameMediator
base: AbstractMediator
namespace:
tags: [unity, 脚本, 中介者, 单例]
status: 待补讲解
created: 2026-12-10
modified: 2026-12-10
---

# 脚本 · GameMediator

> **一句话职责**：

## 这个类在干什么

- 它负责：
- 它不负责：
- 为什么单独成一个类：

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `instance` | `private static GameMediator` 字段 | 缓存共享实例 |
| `Instance` | `public static GameMediator` 属性 | 首次访问时创建实例，之后返回已缓存实例 |
| `GameMediator()` | `public` 构造函数 | 调用基类构造并完成实例创建 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类不是 `MonoBehaviour`。
- 通过静态 `Instance` 属性按需取得实例。

## 执行链（按真实顺序）

1. 调用方读取 `Instance`。
2. 若 `instance` 为空，创建 `GameMediator`；先执行 [[脚本 · AbstractMediator]] 的构造函数，再执行本类构造函数。
3. 将新实例保存到 `instance` 并返回；后续读取复用该引用。

## 它调用了谁

- [[脚本 · AbstractMediator]] —— 继承控制器登记与按类型查询能力。

## 用到的知识点

- [[概念 · 中介者模式]]

## 我还没搞懂的地方

- [ ]
