---
type: script
code_path: ../Assets/Scripts/Character/ICharacter.cs
class: ICharacter
base:
namespace:
tags: [unity, 脚本, 角色, 基类]
status: 待补讲解
created: 2026-12-08
modified: 2026-12-08
---

# 脚本 · ICharacter

> **一句话职责**：

## 这个类在干什么

- 它负责：
- 它不负责：
- 为什么单独成一个类：

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `gameObject` | `GameObject` 属性 | 保存角色对应的场景物体 |
| `transform` | `Transform` 只读属性 | 返回角色物体的 Transform |
| `ICharacter(GameObject obj)` | 构造函数 | 保存传入的物体引用 |
| `GameUpdate()` | `public void` | 首次初始化后调用角色更新回调 |
| `OnInit()` / `OnCharacterStart()` / `OnCharacterUpdate()` | `protected virtual void` | 角色初始化、首次启动与更新扩展点 |
| `Remove()` | `public void` | 设置请求移除标记 |
| `isLeft` | `bool` 属性 | 读取朝向状态并设置物体旋转 |
| `isShouldRemove` / `isAlreadyRemove` | `private bool` 字段 | 移除流程标记；本文件只设置请求移除标记 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类未继承 `MonoBehaviour`。
- `GameUpdate()` 由上层控制器显式调用。

## 执行链（按真实顺序）

1. 构造函数保存传入的 `GameObject`。
2. 首次调用 `GameUpdate()` 时先设置初始化标记，再虚分派到 `OnInit()`。
3. 每次调用 `GameUpdate()` 都进入 `OnCharacterUpdate()`；首次进入时先调用一次 `OnCharacterStart()`。
4. `isLeft` 赋值时更新角色物体的旋转和内部朝向值。

## 它调用了谁

- `GameObject.transform` —— 通过只读属性取得角色物体的 Transform。
- `Quaternion.Euler()` / `Quaternion.identity` —— 为 `isLeft` 设置旋转值。

## 用到的知识点

- [[概念 · Unity 中的 GameObject]]
- [[概念 · Transform]]
- [[概念 · CSharp 虚方法与重写]]

## 我还没搞懂的地方

- [ ]

