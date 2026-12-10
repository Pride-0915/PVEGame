---
type: script
code_path: ../Assets/Scripts/Mediator/AbstractMediator.cs
class: AbstractMediator
base: "System.Object (implicit)"
namespace: "(global namespace)"
interfaces: []
tags: [unity, 脚本, 中介者, 泛型]
status: 待补讲解
created: 2026-12-10
modified: 2026-12-10
---

# 脚本 · AbstractMediator

> **一句话职责**：

## 这个类在干什么

- 它负责：接收控制器注册请求并按运行时类型查找控制器；输入是 `AbstractController` 实例或目标控制器类型，产出是已登记实例或匹配的控制器引用（未找到时返回默认值）。
- 它不负责：不创建、启动或更新控制器，也不保证注册项唯一。
- 为什么单独成一个类：将控制器列表的保存、注册和按类型查询集中在中介者基类。

## 关键成员（只列名字，不贴实现）

| 成员 | 类型 | 作用 |
|---|---|---|
| `controllers` | `List<AbstractController>` 字段 | 保存登记的控制器 |
| `AbstractMediator()` | 构造函数 | 初始化控制器列表 |
| `RegisterController(AbstractController controller)` | `public void` | 将控制器追加到列表 |
| `GetController<T>() where T : AbstractController` | `public T` 泛型方法 | 用运行时类型判断查找并返回匹配控制器 |
| 序列化字段 | — | 未声明 Unity 序列化字段 |

## 生命周期落点

- Unity 生命周期方法：未命中；此类不是 `MonoBehaviour`。
- 登记和查询由普通 C# 调用方显式执行。

## 执行链（按真实顺序）

1. [[脚本 · GameMediator]] 构造时调用本类构造函数，创建控制器列表。
2. 调用 `RegisterController()` 时，将控制器追加到列表。
3. 调用 `GetController<T>()` 时，按顺序遍历列表并用 `is T` 判断类型。
4. 找到匹配项时用 `as T` 返回；遍历结束仍未找到时返回 `default(T)`。

## 它调用了谁

- [[脚本 · AbstractController]] —— 作为列表元素的基类类型和泛型约束。

## 谁调用了它

- [[脚本 · GameMediator]] —— 继承本类，其构造过程调用本类构造函数。
- [[脚本 · MiddleScene.Facade]]、[[脚本 · MainMenuScene.Facade]] —— 通过 `GameMediator.Instance.RegisterController(...)` 登记控制器。

## 用到的知识点

- [[概念 · CSharp 泛型类型参数约束]]
- [[概念 · CSharp is 运算符]]
- [[概念 · CSharp as 运算符]]
- [[概念 · foreach 集合遍历]]
- [[概念 · 中介者模式]]

## 我还没搞懂的地方

- [ ]
