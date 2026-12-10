---
type: script
title: "脚本 · MiddleSceneGameLoop"
code_path: ../Assets/Scripts/GameLoop/MiddleSceneGameLoop.cs
class: MiddleSceneGameLoop
base: MonoBehaviour
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, 游戏循环, 中间场景]
status: 待补讲解
created: 2026-12-02
modified: 2026-12-02
---

# 脚本 · MiddleSceneGameLoop

> **一句话职责**：

## 这个类在干什么

- 它负责：在 Unity `Start()` 中创建 `MiddleScene.Facade`，并在每次 `Update()` 中调用其 `GameUpdate()`；输入是 Unity 生命周期回调，产出是中间场景更新调用。
- 它不负责：不实现 Facade 的初始化细节或玩家控制器行为。
- 为什么单独成一个类：将 Unity 组件生命周期接入普通 C# 场景更新流程。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `facade` | `public Facade` 字段 | 保存场景 Facade 引用 |
| `Start()` | `private void` | 创建 `MiddleScene.Facade` |
| `Update()` | `private void` | 逐帧调用 `facade.GameUpdate()` |
| 序列化字段 | — | 无 `[SerializeField]`；`Facade` 未声明为 `[Serializable]`，Inspector 序列化状态需核实 |

## 生命周期落点 → [[概念 · Unity 生命周期方法]]

| 阶段 | 命中情况 |
|---|---|
| `Start()` | 命中；首次更新前创建 Facade |
| `Update()` | 命中；逐帧调用 Facade 更新入口 |
| 其他 Unity 生命周期方法 | 未命中 |

## 执行链（按真实顺序）

1. Unity 调用 `Start()`。
2. `Start()` 创建 [[脚本 · MiddleScene.Facade]]。
3. Unity 逐帧调用 `Update()`。
4. `Update()` 调用 Facade 的 `GameUpdate()`。

## 它调用了谁

- [[脚本 · MiddleScene.Facade]] —— 创建并逐帧调用。

## 谁调用了它

- Unity —— 在组件启用并满足场景运行条件时调用 `Start()` 和 `Update()` 生命周期方法。

## 用到的知识点

- [[概念 · Unity 生命周期方法]]
- [[概念 · CSharp 命名空间]]
- [[概念 · 外观模式 Facade]]

## 我还没搞懂的地方

