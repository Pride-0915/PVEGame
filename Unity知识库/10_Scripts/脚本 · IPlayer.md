---
type: script
code_path: ../Assets/Scripts/Character/IPlayer.cs
class: IPlayer
base: ICharacter
namespace:
tags: [unity, 脚本, 玩家, 角色]
status: 待补讲解
created: 2026-12-08
modified: 2026-12-08
---

# 脚本 · IPlayer

> **一句话职责**：

## 这个类在干什么

- 它负责：
- 它不负责：
- 为什么单独成一个类：

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `m_Animator` | `protected Animator` 字段 | 保存玩家动画组件 |
| `m_StateMachine` | `protected PlayerStateMachine` 字段 | 保存玩家状态机 |
| `IPlayer(GameObject obj)` | 构造函数 | 将场景物体传给 `ICharacter` 基类 |
| `OnInit()` | `protected override void` | 创建玩家状态机并查找 `Sprite` 子物体上的 Animator |
| `OnCharacterUpdate()` | `protected override void` | 调用基类启动逻辑并更新玩家状态机 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类未继承 `MonoBehaviour`。
- 初始化与更新通过 [[脚本 · ICharacter]] 的显式 `GameUpdate()` 回调链触发。

## 执行链（按真实顺序）

1. 构造函数把 `GameObject` 传给 [[脚本 · ICharacter]]。
2. 首次 `GameUpdate()` 虚分派到 `OnInit()`，创建 [[脚本 · PlayerStateMachine]]。
3. `OnInit()` 通过 `transform.Find("Sprite")` 查找子物体，并取得其 `Animator`。
4. `OnCharacterUpdate()` 先调用基类逻辑，再调用状态机 `GameUpdate()`。

## 它调用了谁

- [[脚本 · ICharacter]] —— 调用基类构造、初始化与角色更新逻辑。
- [[脚本 · PlayerStateMachine]] —— 创建状态机并逐次调用其 `GameUpdate()`。
- `Transform.Find()` / `GetComponent<Animator>()` —— 查找 Sprite 子物体及其 Animator。

## 用到的知识点

- [[概念 · Animator]]
- [[概念 · Transform]]
- [[概念 · CSharp 虚方法与重写]]

## 我还没搞懂的地方

- [ ]

