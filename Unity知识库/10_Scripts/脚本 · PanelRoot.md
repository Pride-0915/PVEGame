---
type: script
code_path: ../Assets/Scripts/Panels/MainMenuScene/PanelRoot.cs
class: PanelRoot
base: IPanel
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, UI, 面板, 主菜单]
status: 待补讲解
created: 2026-12-10
modified: 2026-12-10
---

# 脚本 · PanelRoot

> **一句话职责**：

## 这个类在干什么

- 它负责：作为无父面板的根面板，在初始化时通过基类取得场景物体，并为 `ButtonStart` 上的按钮添加点击监听；输入是面板初始化流程和场景 UI 对象，产出是配置完成的根面板及按钮回调。
- 它不负责：不创建或更新面板控制器，也不实现场景切换或游戏开始逻辑；按钮回调当前只输出日志。
- 为什么单独成一个类：承载主菜单根面板的场景初始化和按钮绑定。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `PanelRoot()` | 构造函数 | 以 `null` 父面板调用基类构造函数 |
| `OnInit()` | `protected override void` | 调用基类初始化并为开始按钮添加点击监听 |
| `OnEnter()` | `protected override void` | 调用基类进入回调 |
| 序列化字段 | — | 未声明 Unity 序列化字段 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类不是 `MonoBehaviour`。
- 回调由 [[脚本 · IPanel]] 的面板更新流程触发。

## 执行链（按真实顺序）

1. [[脚本 · MainMenuScene.UIController]] 初始化时创建本类实例。
2. 首次调用 `GameUpdate()` 时，基类流程进入本类 `OnInit()`。
3. `OnInit()` 调用基类逻辑，之后通过 [[脚本 · UnityTool]] 查找 `ButtonStart` 子物体上的 `Button` 并添加点击监听。
4. 面板进入时执行本类 `OnEnter()`，再调用基类回调。

## 它调用了谁

- [[脚本 · IPanel]] —— 调用根面板的基类初始化和进入回调。
- [[脚本 · UnityTool]] —— 查找 `ButtonStart` 下的 `Button` 组件。

## 谁调用了它

- [[脚本 · MainMenuScene.UIController]] —— 创建本类并在常驻更新中调用 `GameUpdate()`。

## 用到的知识点

- [[概念 · Panel]]
- [[概念 · CSharp 虚方法与重写]]

## 我还没搞懂的地方

- [ ]
