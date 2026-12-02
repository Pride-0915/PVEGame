---
type: concept
concept: "概念 · Unity 生命周期执行顺序"
aliases: [Unity 生命周期, MonoBehaviour 执行顺序, Awake Start Update 顺序]
tags: [概念, unity, 执行顺序]
difficulty: 入门
status: 已讲解
created: 2026-12-02
modified: 2026-12-02
---

# 概念 · Unity 生命周期执行顺序

> **一句话定义**：Unity 不是按你代码写的先后跑，而是按引擎固定的一批回调顺序跑；同一个类里的 `Awake` 永远早于 `Start`，但**不同脚本之间谁先 Awake 不保证**。

## 为什么需要它 / 它解决什么问题

- 没有它会怎样：把「读别人的数据」写在 `Awake` 里，偶尔报空引用，重启又好了——最难查的那类 bug。
- 用它的代价：得接受「初始化分两段」，`Awake` 管自己，`Start` 管别人。

## 最小例子

```csharp
void Awake()  => _rb = GetComponent<Rigidbody2D>();   // 只碰自己
void Start()  => _target = FindObjectOfType<Enemy>(); // 这时候别人多半已 Awake 完
void Update() => transform.position += _dir * speed * Time.deltaTime;
```

## 执行顺序 / 时序

| 顺序 | 回调 | 典型用途 |
|---|---|---|
| 1 | `Awake` | 自身组件引用、内部默认值 |
| 2 | `OnEnable` | 订阅事件（每次启用都会调） |
| 3 | `Start` | 依赖其他对象的初始化，首帧 Update 前一次 |
| 4 | `FixedUpdate` | 物理，固定时间步，可能一帧跑多次或一次不跑 |
| 5 | `Update` | 输入、逐帧逻辑 |
| 6 | 协程 / `yield` | 在对应 Update 之后恢复 |
| 7 | `LateUpdate` | 摄像机跟随、所有 Update 结束后收尾 |
| 8 | 渲染 | — |
| 9 | `OnDisable` / `OnDestroy` | 退订、释放 |

> 跨脚本的 `Awake` 顺序不可靠，真要控顺序请用 `Script Execution Order` 或显式初始化器。

## 常见坑

- 在 A 的 `Awake` 里读 B 的 `Start` 才赋值的字段 → 偶发空引用。
- `OnEnable` 比 `Start` 早，且对象每次 SetActive(true) 都会再跑一次；订阅不配 `OnDisable` 退订会重复触发。
- 把输入读取放 `FixedUpdate` 会丢按键（它不每帧都跑）；放 `Update` 才对。
- `Time.deltaTime` 在 `FixedUpdate` 里要用 `Time.fixedDeltaTime` 语义，别混。

## 在项目里哪里用到

```dataview
LIST
FROM "10_Scripts" OR "30_Flows"
WHERE contains(file.outlinks, this.file.link)
SORT file.name
```

> 例：[[脚本 · PlayerController]]、`示例/流程 · 一次攻击从按键到扣血` 都会自动出现在这份清单里。

## 我还没搞懂的地方

- [ ] 场景切换时 `OnDisable` 与 `OnDestroy` 的先后，实测一次。
- [ ] 协程 `WaitForFixedUpdate` 到底插在表格第几步。

## 相关概念

- [[概念 · 事件与委托]]
- [[概念 · 协程 Coroutine]]
