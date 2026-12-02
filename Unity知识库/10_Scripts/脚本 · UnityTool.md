---
type: script
title: "脚本 · UnityTool"
code_path: ../Assets/Scripts/UnityTool.cs
class: UnityTool
base:
namespace:
tags: [unity, 脚本, 工具类, 组件查找]
status: 待补讲解
created: 2026-12-02
modified: 2026-12-02
---

# 脚本 · UnityTool

> **一句话职责**：

## 这个类在干什么

- 它负责：
- 它不负责：
- 为什么单独成一个类：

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

## 用到的知识点

- [[概念 · 泛型]]
- [[概念 · foreach 集合遍历]]

## 我还没搞懂的地方

