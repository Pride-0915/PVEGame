---
type: script
code_path: ../Assets/Scripts/GameLoop/MainMenuGameLoop.cs
class: MainMenuGameLoop
base: MonoBehaviour
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, 游戏循环, 主菜单]
status: 待补讲解
created: 2026-12-10
modified: 2026-12-10
---

# 脚本 · MainMenuGameLoop

> **一句话职责**：

## 这个类在干什么

- 它负责：在 Unity `Start()` 中创建主菜单 Facade，并在每次 `Update()` 中调用其 `GameUpdate()`；输入是 Unity 生命周期回调，产出是主菜单场景更新调用。
- 它不负责：不实现 Facade 的初始化细节或主菜单控制器行为。
- 为什么单独成一个类：将 Unity 组件生命周期接入普通 C# 场景更新流程。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `facade` | `Facade` 字段 | 保存主菜单场景 Facade |
| `Start()` | Unity 生命周期方法 | 创建 `MainMenuScene.Facade` |
| `Update()` | Unity 生命周期方法 | 每帧调用 Facade 的更新入口 |

## 生命周期落点

- `Start()`：命中；创建场景 Facade。
- `Update()`：命中；将逐帧更新转交给 Facade。

## 执行链（按真实顺序）

1. Unity 调用 `Start()`，创建 [[脚本 · MainMenuScene.Facade]]。
2. Unity 每帧调用 `Update()`。
3. `Update()` 调用 Facade 的 `GameUpdate()`。

## 它调用了谁

- [[脚本 · MainMenuScene.Facade]] —— 创建并逐帧调用其更新入口。

## 谁调用了它

- Unity —— 在组件启用并满足场景运行条件时调用 `Start()` 和 `Update()` 生命周期方法。

## 用到的知识点

- [[概念 · Unity 生命周期方法]]
- [[概念 · CSharp 命名空间]]
- [[概念 · 外观模式 Facade]]

## 我还没搞懂的地方

- [ ]
