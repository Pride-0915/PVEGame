---
status: 已归档
archived: 2026-12-08
concept: "[[概念 · Animator]]"
---

放在你上一个问题的语境里接着讲：**Animator 是 Unity 里“播放和控制动画的组件”**，它不是一个变量也不是一段代码逻辑，而是挂在 GameObject 上的一个**组件（Component）**。

---

## 一句话先抓住

> Animator = 挂在物体上的“动画指挥官”，它拿着一张“状态流程图”，根据代码给的信号决定现在该播哪段动画、怎么切换到下一段。

---

## 它解决的是什么问题

如果不用 Animator，你想让角色从“站立”过渡到“跑步”，就得自己写代码：每一帧手动算骨骼角度、手动插值、手动判断切换时机……非常痛苦。

Animator 干的事就是：

- 你知道有哪些动作（站立、跑、跳、攻击）
- 你告诉它“现在该切到跑步”
- 它自己负责平滑过渡、混合、播放节奏

**你只发信号，动画怎么走它管。**

---

## 四个概念必须分清（初学者最容易被绕晕）

Unity 动画系统是一条链子：**Animation Clip → Animator Controller → Animator → GameObject**

### 🎬 Animation Clip（动画片段）

**一段具体的动作数据**。比如“待机”、“奔跑”、“跳跃”各自是一个 Clip。里面记录的是骨骼/物体每一帧的位置、旋转。

### 🗺️ Animator Controller（动画控制器）

**一张状态机流程图**（一个资产文件，后缀 `.controller`）。

里面画着：

- 有哪些状态（Idle、Run、Jump…）
- 状态之间怎么过渡（条件是什么、过渡多久）
- 使用了哪些参数

### 🎛️ Animator（组件）

**真正挂在 GameObject 上的那个组件**，它引用一个 Animator Controller，负责在运行时“执行”这张流程图。

### 🦴 Avatar（人形骨骼映射，可选）

人形角色才有，用来把外部动画（比如别的模型做的跑）重定向到你自己的模型上。

---

## 用个比喻串起来

把角色想象成一个 **演员**：

|概念|相当于|
|---|---|
|Animation Clip|一段段录好的表演片段（哭、笑、跑）|
|Animator Controller|导演手里的剧本流程图，“这场戏演完接那场”|
|**Animator**​|演员本人，拿着剧本，听导演喊“下一场”就演|
|代码 (`SetBool` / `SetTrigger`)|导演喊话：“现在开始跑！”|

---

## 代码怎么控制它

Animator 里有一组**参数（Parameters）**，是你代码和动画状态机之间通信的唯一渠道。一共四种：

- **Float**​ —— 小数，例如速度、方向
- **Int**​ —— 整数，例如武器类型
- **Bool**​ —— 真假，例如“是否在地面”
- **Trigger**​ —— 一次性信号，例如“攻击一次”（触发后会自动归位）

代码里就这么用：

```
Animator anim;

void Start()
{
    anim = GetComponent<Animator>();
}

void Update()
{
    // 用布尔控制“站着”还是“跑着”
    anim.SetBool("IsRunning", Input.GetKey(KeyCode.W));

    // 用触发器让角色跳一次
    if (Input.GetKeyDown(KeyCode.Space))
    {
        anim.SetTrigger("Jump");
    }
}
```

⚠️ 注意：参数名 `"IsRunning"`、`"Jump"` 必须和 Animator Controller 里**定义的参数完全一致**（区分大小写），否则没反应。

除了参数，也可以直接强切状态：

```
anim.Play("Attack");                  // 直接切到某个状态
anim.CrossFade("Run", 0.2f);          // 用 0.2 秒平滑过渡过去
```

---

## 和你之前的 `isLeft` 属性可以合起来看

你上一条问的是 C# 属性，是通过赋值触发一段逻辑。Animator 是同一套思路的**Unity 版本**——你“设置”一个参数，实际是给动画状态机发了个信号，状态机自己决定该怎么做。

比如你可以把 `isLeft` 和 Animator 联动：

```
public bool isLeft
{
    get => m_isLeft;
    set
    {
        m_isLeft = value;
        transform.rotation = value ? Quaternion.Euler(0,180,0) : Quaternion.identity;
        animator?.SetBool("IsLeft", value);   // 顺带告诉动画系统
    }
}
```

一处赋值，旋转 + 动画一起切换，这就是属性 + Animator 常见的组合用法。

---

## 常见容易踩的坑

> ⚠️ **Animator 和 Animation 不是一回事**
> 
> - `Animation`（旧组件）：直接播单个 Clip，简单但没法做状态机
> - `Animator`（新系统，Mecanim）：走 Controller 状态机，现在的主流  
>     一个物体上两者一般不同时挂。

> ⚠️ **Trigger 用完会消失**
> 
> Trigger 被状态过渡“消费”后就自动重置为 false。如果同一帧你既想跳又想蹲，最好先 `ResetTrigger` 另一个，避免意外触发。

> ⚠️ **Apply Root Motion 会覆盖你的 rotation**
> 
> 你之前写的 `transform.rotation = ...` 在 Animator 勾选了 **Apply Root Motion**​ 时可能被动画位移/朝向覆盖。想完全用代码控制朝向，把 Animator 组件上的 **Apply Root Motion**​ 关掉就行；如果只是不想让动画覆盖 rotation，也可以关掉这个选项，不需要禁用整个 Animator 组件。

---

## 最小上手流程（3 步）

1. **选中角色**​ → `Add Component` → 加一个 `Animator`
2. **建一个 Animator Controller 资产**​ → 拖进 Animator 的 `Controller` 槽
3. **双击 Controller**，在 Animator 窗口里拖入 Clip、连状态、加参数

然后代码里 `GetComponent<Animator>().SetXxx(...)` 就能驱动它了。

---

如果你接下来想具体做某个动作（比如“按 W 跑、松开回待机”，或者“攻击打断待机”），告诉我场景，我可以直接给你一份 Controller 的连线方式 + 对应脚本。