---
type: script
code_path: ../Assets/Scripts/Factory/PlayerFactory.cs
class: PlayerFactory
base: "System.Object (implicit)"
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, 工厂, 玩家]
status: 待补讲解
created: 2026-12-08
modified: 2026-12-08
---

# 脚本 · PlayerFactory

> **一句话职责**：

## 这个类在干什么

- 它负责：接收 `PlayerType`，查找名称与类型对应的场景物体并创建相应玩家对象后以 `IPlayer` 返回；输入是玩家类型，产出是玩家对象引用。
- 它不负责：不创建或管理场景物体，也不更新返回的玩家对象。
- 为什么单独成一个类：将按玩家类型选择并创建玩家对象的逻辑集中在一个工厂入口。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `PlayerType` | `enum` | 列出可请求的玩家类型，目前包含 `Knight` |
| `instance` | `private static PlayerFactory` 字段 | 缓存工厂实例 |
| `Instance` | `public static PlayerFactory` 属性 | 首次访问时创建并返回工厂实例 |
| `GetPlayer(PlayerType type)` | `public IPlayer` 方法 | 按类型选择并返回玩家对象 |
| 序列化字段 | — | 未声明 Unity 序列化字段 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类未继承 `MonoBehaviour`。
- 工厂通过 `Instance` 与 `GetPlayer()` 被普通 C# 调用方使用。

## 执行链（按真实顺序）

1. [[脚本 · PlayerController]] 首次读取 `Instance` 时，工厂创建并缓存自身。
2. `GetPlayer(PlayerType.Knight)` 按枚举值选择 `Knight` 分支。
3. `GameObject.Find()` 按名称查找场景物体；随后创建 `Knight` 并将其作为 `IPlayer` 返回。

## 它调用了谁

- `GameObject.Find()` —— 按玩家类型名称查找场景物体。
- [[脚本 · Knight]] —— 创建对应玩家对象。

## 谁调用了它

- [[脚本 · PlayerController]] —— 通过 `Instance.GetPlayer(PlayerType.Knight)` 获取骑士玩家。

## 用到的知识点

- [[概念 · Unity 中的 GameObject]]

## 我还没搞懂的地方

- [ ]

