---
type: script
title: "脚本 · UnityTool"
code_path: ../Assets/Scripts/UnityTool.cs
class: UnityTool
base: "System.Object (implicit)"
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, 工具类, 组件查找]
status: 待补讲解
created: 2026-12-02
modified: 2026-12-02
---

# 脚本 · UnityTool

> **一句话职责**：

## 这个类在干什么

- 它负责：通过 `GetComponentFromChildren<T>(obj, name)` 遍历给定 `GameObject` 的 Transform 层级，按名称查找目标物体上的组件并返回；输入是物体、名称和组件类型，产出是匹配组件或类型默认值。
- 它不负责：不创建或修改被查找的物体，也不保证目标名称或组件存在。
- 为什么单独成一个类：集中提供可复用的层级组件查找入口。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `instance` | `private static UnityTool` 字段 | 保存延迟创建的工具实例 |
| `Instance` | `public static UnityTool` 属性 | 首次访问时创建并返回实例 |
| `GetComponentFromChildren<T>(GameObject obj, string name)` | `public T` 泛型方法 | 按物体名称查找指定组件类型 |
| 序列化字段 | — | 未声明 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类未继承 `MonoBehaviour`。

## 执行链（按真实顺序）

1. 首次读取 `Instance` 时创建并缓存 `UnityTool` 实例。
2. 调用 `GetComponentFromChildren<T>(obj, name)` 时遍历目标层级的 `Transform`。
3. 名称匹配且找到 `T` 类型组件时返回该组件；未找到时返回 `default`。

## 它调用了谁

- `GameObject.GetComponentsInChildren<Transform>()`。
- `Transform.GetComponent<T>()`。

## 谁调用了它

- [[脚本 · IPlayerState]] —— 查找名为 `Sprite` 的子物体上的 `Animator`。
- [[脚本 · PanelRoot]] —— 查找 `ButtonStart` 上的 `Button`。

## 用到的知识点

- [[概念 · 泛型]]
- [[概念 · foreach 集合遍历]]

## 我还没搞懂的地方

