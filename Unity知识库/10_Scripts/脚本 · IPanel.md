---
type: script
code_path: ../Assets/Scripts/Panels/IPanel.cs
class: IPanel
base: "System.Object (implicit)"
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, UI, 面板, 抽象类]
status: 待补讲解
created: 2026-12-10
modified: 2026-12-10
---

# 脚本 · IPanel

> **一句话职责**：

## 这个类在干什么

- 它负责：接收可选父面板引用，在 `GameUpdate()` 中执行初始化、递归更新子面板并在未暂停时执行当前面板更新；输入是父面板和上层更新调用，产出是面板层级的更新及面板状态变化。
- 它不负责：不自动接收 Unity 生命周期回调，也不创建具体子面板或实现具体 UI 行为。
- 为什么单独成一个类：为面板派生类集中提供层级关系、初始化、更新、暂停和恢复流程。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `gameObject` / `transform` / `rectTransform` | 属性 | 保存并暴露面板对应的 Unity 物体及变换引用 |
| `parent` / `children` | 字段 | 保存父面板和直接子面板 |
| `GameUpdate()` | `public void` | 执行一次初始化、子面板更新及当前面板更新流程 |
| `OnInit()` / `OnEnter()` / `OnUpdate()` / `OnExit()` | `protected virtual void` | 提供面板生命周期扩展点 |
| `EnterPanel<T>() where T : IPanel` / `GetPanel<T>() where T : IPanel` | 泛型方法 | 按类型操作或查找直接子面板 |
| `Suspend()` / `Resume()` | `public void` | 设置当前面板的暂停标记 |
| `IPanel(IPanel panel)` | `public` 构造函数 | 保存父面板并初始化子面板列表 |
| 序列化字段 | — | 未声明 Unity 序列化字段 |

## 生命周期落点

- Unity 生命周期方法：未命中；这是抽象 C# 类，不是 `MonoBehaviour`。
- 面板回调由 `GameUpdate()` 及父类或控制器显式驱动。

## 执行链（按真实顺序）

1. 首次调用 `GameUpdate()` 时先执行 `OnInit()`。
2. `OnInit()` 暂停当前面板，按类型名查找场景物体并取得 `RectTransform`。
3. 递归调用每个直接子面板的 `GameUpdate()`。
4. 仅当当前面板未暂停时执行 `OnUpdate()`；首次进入更新时触发 `OnEnter()`。
5. `EnterPanel<T>()` 查找直接子面板，恢复目标面板并暂停当前面板。

## 它调用了谁

- [[脚本 · PanelRoot]] —— 由根面板继承并实现具体初始化。
- [[概念 · Unity 中的 GameObject]] —— 按类型名查找面板场景物体。
- [[概念 · Transform]] —— 通过面板物体取得变换组件。

## 谁调用了它

- [[脚本 · PanelRoot]] —— 继承本类。
- [[脚本 · MainMenuScene.UIController]] —— 创建根面板并经其调用 `GameUpdate()`。

## 用到的知识点

- [[概念 · Panel]]
- [[概念 · Resume]]
- [[概念 · CSharp 泛型类型参数约束]]
- [[概念 · CSharp is 运算符]]
- [[概念 · CSharp as 运算符]]
- [[概念 · foreach 集合遍历]]

## 我还没搞懂的地方

- [ ]
