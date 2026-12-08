---
status: 已归档
archived: 2026-12-08
concept: "[[概念 · Unity 中的 GameObject]]"
---

`GameObject` 是 Unity 里最核心、最基础的概念——**场景中的一切物体，本质都是一个 GameObject**。

### 1. 一句话理解

你可以把 GameObject 想象成一个**“空的容器 / 底座”**，它自己什么都不做，全靠挂在它上面的**组件（Component）**来决定它是什么、能干什么。

```
一个 GameObject
├── Transform      （必有，决定位置/旋转/缩放）
├── MeshRenderer   （有它才能看见模型）
├── Rigidbody      （有它才有物理重力）
├── 你的脚本        （有它才有自定义逻辑）
└── ...
```

- 只有 Transform → 一个看不见的空物体（空 GameObject）
- 加上 MeshFilter + MeshRenderer → 变成一个能看见的模型
- 再加上你写的 `Knight` 逻辑 → 变成一个“受你控制的玩家角色”

### 2. 它和你正在写的代码的关系

回顾你的 `ICharacter` 基类：

```
public class ICharacter 
{
    public GameObject gameObject { get; private set; }
    public Transform transform => gameObject.transform;
    ...
}
```

这里的理解很关键：

- **场景里那个真实的物体**（带模型、有位置、能被看见）是 `GameObject`。
- **你写的 `ICharacter` / `Knight`**​ 是纯 C# 类，**不是**​ Unity 组件，它们只是“拿着”一个 GameObject 的引用，通过 `gameObject` 这个字段去操作场景里的真实物体。

也就是说：**你的类负责“逻辑大脑”，GameObject 负责“场景中的实体”**，两者通过 `gameObject` 这个引用绑在一起。

> 这和直接继承 `MonoBehaviour` 挂在物体上不一样。你现在用的是“纯 C# 类 + 持有 GameObject”的架构（外观/工厂模式），更灵活，但需要你自己保存这个 `gameObject` 引用。

### 3. 最常见的几个用法

```
// 创建空物体
GameObject go = new GameObject("MyObject");

// 找场景里的物体（你工厂里用过）
GameObject obj = GameObject.Find("Knight");

// 拿组件
Rigidbody rb = go.GetComponent<Rigidbody>();
Transform t  = go.transform;   // transform 是每个 GameObject 必有的

// 操作它
go.SetActive(false);           // 隐藏/禁用
go.transform.position = Vector3.zero;  // 移动
Destroy(go);                   // 删除
```

### 4. 记住这几点就够用

- **一切皆 GameObject**：角色、UI、灯光、摄像机、特效……都是它。
- **它本身没功能，功能靠组件**：想让它做什么，就挂对应组件。
- **`Transform` 是标配**：每个 GameObject 一定有一个，用来决定它在场景里的位置、角度、大小。
- **你的纯 C# 类不是 GameObject**：它们是“指挥官”，通过持有的 `gameObject` 引用去指挥场景里的实体。

**一句话总结**：GameObject 是 Unity 场景里“物体的壳子”，你的代码（像 `Knight`）通过 `gameObject` 这个引用去操控它——这也正是你 `ICharacter` 基类里 `public GameObject gameObject { get; private set; }` 存在的意义。🎮