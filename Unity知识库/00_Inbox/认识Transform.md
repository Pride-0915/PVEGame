---
status: 已归档
archived: 2026-12-08
concept: "[[概念 · Transform]]"
---

放在你前面学的那套 Unity C# 语境里讲：**Transform 是每个 GameObject 都必有的一个组件，专门负责“这东西放在哪、朝向哪、多大”。**

---

## 一句话抓住

> Transform = 物体的“空间档案”，记录并控制它的 **位置（Position）、旋转（Rotation）、缩放（Scale）**，同时维护父子层级关系。

**没有 Transform 的物体在 Unity 里不存在**——哪怕你新建一个空物体（Empty GameObject），它身上也一定挂着 Transform，而且**不能被删掉**。

---

## 三个核心数据

在 Inspector 面板上你看到的那三行就是它：

|属性|类型|含义|
|---|---|---|
|**Position**​|`Vector3`|世界坐标（x, y, z）|
|**Rotation**​|`Quaternion`|旋转（内部是四元数，Inspector 显示成欧拉角）|
|**Scale**​|`Vector3`|缩放（1,1,1 是原始大小）|

代码里这么访问：

```
transform.position = new Vector3(0, 1, 0);   // 瞬移到 (0,1,0)
transform.rotation = Quaternion.identity;     // 朝向归零
transform.localScale = new Vector3(2, 2, 2);  // 放大 2 倍
```

⚠️ 注意 `rotation` 是 `Quaternion` 类型，不能直接赋欧拉角，要用 `Quaternion.Euler(0, 180, 0)` 转一下——这正是你之前 `isLeft` 属性里那行代码的来历。

---

## 世界坐标 vs 局部坐标

Transform 里有两套坐标，初学者最容易混：

- **`position` / `rotation`**​ → 世界坐标（相对整个场景原点）
- **`localPosition` / `localRotation`**​ → 局部坐标（相对父物体）

```
transform.position;       // 我在世界哪里
transform.localPosition;  // 我相对爸爸在哪里
```

物体没有父物体时，两者相等。

---

## 层级父子关系（这是 Transform 独有的能力）

Transform 还是 Unity **场景层级树**的载体。挂子物体的本质就是建立 Transform 的父子关系：

```
// 让 A 成为 B 的子物体
A.transform.SetParent(B.transform);

// 保持世界坐标不变地挂上去
A.transform.SetParent(B.transform, true);

// 读父子
Transform parent = transform.parent;      // 拿到父物体
Transform child  = transform.GetChild(0); // 拿到第 0 个子物体
int count        = transform.childCount;  // 子物体数量
```

**父物体的变换会传递给子物体**：爸爸移动/旋转/缩放，儿子跟着一起动。这也是为什么角色模型都做成“根物体 + 骨骼子节点”的结构。

---

## 常用 API 速查

```
// 位移
transform.Translate(Vector3.forward * speed * Time.deltaTime);

// 旋转（按欧拉角）
transform.Rotate(0, 90 * Time.deltaTime, 0);

// 朝向某点
transform.LookAt(targetPosition);

// 找子物体
Transform hand = transform.Find("Hand/Weapon");  // 按路径找，慎用（易碎）

// 向量方向
transform.forward;   // 本地 Z 轴世界方向
transform.right;     // 本地 X 轴
transform.up;        // 本地 Y 轴
```

---

## `transform` 这个小写的 t 是哪来的

你代码里能直接写 `transform.rotation`，是因为 **MonoBehaviour 里内置了一个便捷属性**：

```
// UnityEngine 帮你预先写好了，等价于：
public Transform transform => GetComponent<Transform>();
```

所以：

- 小写 `transform` → MonoBehaviour 的快捷访问，拿到**自己身上**的 Transform
- 大写 `Transform` → 类型名，用于声明变量

```
Transform otherTransform;              // 声明一个变量
otherTransform = transform;             // 拿到自己的
otherTransform = gameObject.transform;  // 等价写法
otherTransform = GetComponent<Transform>(); // 等价写法
otherTransform = otherGameObject.transform; // 拿到别人身上的
```

---

## 回到你之前的代码

```
set
{
    if (value)
        transform.rotation = Quaternion.Euler(0, 180, 0);  // 朝左
    else
        transform.rotation = Quaternion.identity;          // 朝右（归零）
    m_isLeft = value;
}
```

这句做的事就是：**给 `isLeft` 赋值时，顺便把挂这个脚本的物体的 Transform 旋转改一下**。属性逻辑 + Transform 控制，就是 Unity 里最常见的联动写法。

---

## 几个容易踩的坑

> ⚠️ **Scale 赋值会覆盖而不是叠加**
> 
> `transform.localScale = new Vector3(2,2,2)` 是直接覆盖，不是乘 2。要放大得自己算：`transform.localScale *= 2;`

> ⚠️ **每帧访问 `transform` 有微小开销**
> 
> 高频 Update 里缓存一下更省：`private Transform _t; void Awake(){ _t = transform; }`（一般场景不敏感，性能紧时才需关注）

> ⚠️ **`rotation` 直接读出来是四元数**
> 
> 想在 Inspector 那种欧拉角形式下读写，用 `transform.eulerAngles`（世界）或 `transform.localEulerAngles`（局部），更直观：
> 
> ```
> transform.eulerAngles = new Vector3(0, 180, 0);
> ```

> ⚠️ **Destroy 的是 GameObject，不是 Transform**
> 
> `Destroy(transform)` 实际会把整个物体销毁，因为 Transform 是物体的骨架，抽掉骨架整个物体就没了。只想删一个组件要用 `Destroy(component)`，但 Transform 除外。

---

## 一句话记住

> **Transform 是 Unity 物体的“身份证 + 空间坐标 + 家族关系”三合一**——放哪、朝哪、多大、谁是谁的儿子，全在它身上。

和前面学的串起来看：

- **属性（get/set）**：伪装成变量的方法 → 你用它在赋值时联动
- **Animator**：控制动画状态 → 你用它播动作
- **Transform**：控制空间变换 → 你用它摆位置改朝向

这三者是 Unity 脚本里最常打交道的“三件套”，组合起来就能驱动一个角色的完整表现。

需要的话，我可以给你写个小脚本，把“按 A/D 移动 + 翻转朝向 + 触发跑步动画”这三件事用 Transform / Animator / 属性一起串起来跑一遍，正好把前面几轮的内容都落地。