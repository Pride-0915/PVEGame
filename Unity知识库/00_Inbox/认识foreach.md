## 一句话理解

**`foreach` = 按顺序把集合里的元素一个一个取出来，每个元素跑一遍循环体，你不用管下标，也不用管越界。**

比起 `for (int i = 0; i < arr.Length; i++)` 这种“按下标取”的方式，`foreach` 更像是“伸手从队伍里一个个拿人过来问话”，拿完就走，不用记位置。

---

## 基本语法

csharp

```csharp
foreach (元素类型 变量 in 集合)
{
    // 用变量干点什么
}
```

例子：

csharp

```csharp
int[] scores = { 90, 85, 78, 96 };

foreach (int s in scores)
{
    Debug.Log(s);
}
// 顺序输出 90 / 85 / 78 / 96
```

对比 `for` 版本，能明显看出少写了多少东西：

csharp

```csharp
// 等价的 for 写法
for (int i = 0; i < scores.Length; i++)
{
    int s = scores[i];
    Debug.Log(s);
}
```

---

## 能遍历什么

只要集合实现了 **`IEnumerable` / `IEnumerable<T>`**​ 接口，`foreach` 就能用。Unity / .NET 里常见的：

|类型|能 foreach？|说明|
|---|---|---|
|`T[]` 数组|✅|最高效，编译器特殊优化|
|`List<T>`|✅|最常用|
|`Dictionary<K,V>.Keys` / `.Values` / 字典本身|✅|遍历字典拿的是 `KeyValuePair<K,V>`|
|`HashSet<T>`、`Queue<T>`、`Stack<T>`|✅||
|`string`|✅|逐字符遍历|
|`Transform` / `GameObject`|❌|需自己写迭代器（见下方 Unity 例子）|
|`IEnumerable` 自定义实现|✅|自己写 `GetEnumerator()`|

> 💡 `Dictionary` 直接 foreach 拿到的是 `KeyValuePair<K,V>`，用 `.Key` 和 `.Value` 访问；想分开遍历用 `.Keys` / `.Values`。

---

## 编译器在背后干了什么

`foreach` 是**语法糖**。编译器会把它翻译成大致这样的代码（概念简化版）：

csharp

```csharp
// 你写的
foreach (var item in list) { ... }

// 编译器大致生成
var enumerator = list.GetEnumerator();
try
{
    while (enumerator.MoveNext())
    {
        var item = enumerator.Current;
        { ... }
    }
}
finally
{
    enumerator.Dispose();   // 如果枚举器实现了 IDisposable
}
```

理解这一层，很多坑就解释得通了：

- `foreach` 跑完会调 `Dispose()`——所以枚举器开销比裸 `for` 多一点点
- `yield return` 写的迭代器之所以能“记住上次执行位置”，就是编译器帮你把方法变成了一个状态机枚举器
- 遍历时**不能改集合**——因为枚举器内部有版本号校验，集合结构一变，下次 `MoveNext` 就抛 `InvalidOperationException`

---

## Unity 里的常见用法

### 用法 1：遍历场景里的组件

csharp

```csharp
// 拿到自己身上所有 MonoBehaviour 挨个调一遍
var behaviours = GetComponents<MonoBehaviour>();
foreach (var b in behaviours)
{
    if (b is IResetable r) r.Reset();
}
```

### 用法 2：遍历子节点

csharp

```csharp
// Transform 本身不能直接 foreach 子节点，但可以用 foreach + transform 的 child 索引
// 或者用 LINQ，或自己写个扩展方法
foreach (Transform child in transform)
{
    child.gameObject.SetActive(false);
}
```

> ⚠️ 注意：`Transform` 能直接 foreach 是 Unity 的特殊实现（`Transform` 有 `GetEnumerator()` 返回子物体枚举器）。但**遍历过程中 `Destroy(child.gameObject)` 会破坏枚举器**——见下面“坑 3”。

### 用法 3：字典配表

csharp

```csharp
Dictionary<int, EnemyConfig> enemyTable = LoadTable();

foreach (var kv in enemyTable)
{
    Debug.Log($"ID={kv.Key}, HP={kv.Value.hp}");
}
```

### 用法 4：和 LINQ 配合

csharp

```csharp
// 找出所有活着的敌人扣血
foreach (var enemy in enemies.Where(e => e.IsAlive))
{
    enemy.TakeDamage(10);
}
```

---

## ⚠️ 五个高频坑

### 坑 1：遍历时修改集合——直接抛异常

csharp

```csharp
var list = new List<int> { 1, 2, 3 };

foreach (var x in list)
{
    list.Add(x * 10);      // ❌ InvalidOperationException: Collection was modified
}
```

**正确做法**：先复制一份再遍历，或改成 `for` 倒序，或用 `RemoveAll` / `Where` 生成新列表。

csharp

```csharp
// 方案 A：遍历副本
foreach (var x in list.ToList())
{
    if (x % 2 == 0) list.Remove(x);
}

// 方案 B：倒序 for（删除时最稳）
for (int i = list.Count - 1; i >= 0; i--)
{
    if (list[i] % 2 == 0) list.RemoveAt(i);
}

// 方案 C：函数式
list = list.Where(x => x % 2 != 0).ToList();
```

### 坑 2：迭代变量是“值类型副本”——改它不改原集合

这是 C# 语言规范保证的行为：当元素类型是值类型（`int`、`struct`、`Vector3` 等）时，`foreach` 拿到的变量是**值的拷贝**。

csharp

```csharp
int[] nums = { 1, 2, 3 };
foreach (int n in nums)
{
    n = n * 10;            // ❌ 只改了副本，nums 没变
}
// nums 依然是 { 1, 2, 3 }
```

想改原数组必须用 `for` + 索引：

csharp

```csharp
for (int i = 0; i < nums.Length; i++)
{
    nums[i] = nums[i] * 10;   // ✅
}
```

**Unity 特别需要注意**：

csharp

```csharp
// ❌ 无效：position 是 struct，改的是副本
foreach (var enemy in enemies)
{
    enemy.transform.position += Vector3.up;   // 编译错误或无效
}

// ✅ 正确
foreach (var enemy in enemies)
{
    var t = enemy.transform;
    t.position = t.position + Vector3.up;     // 整体重新赋值
}
```

如果是 `class`（引用类型），情况不一样：迭代变量是引用的副本，但两个副本指向同一个对象，所以**改对象的字段是有效的**，只是不能给迭代变量本身重新赋一个新对象。

### 坑 3：Unity 里遍历 Transform 时 Destroy 子节点

csharp

```csharp
// ❌ 危险：枚举器被破坏
foreach (Transform child in transform)
{
    Destroy(child.gameObject);
}
```

Unity 的 `Transform` 枚举器是基于层级链表的，`Destroy` 会改链表，导致后续 `MoveNext` 行为异常。**正确做法**：先收集再删。

csharp

```csharp
// ✅ 先缓存到数组
var children = transform.Cast<Transform>().ToArray();
foreach (var child in children)
{
    Destroy(child.gameObject);
}

// ✅ 或者倒序 for
for (int i = transform.childCount - 1; i >= 0; i--)
{
    Destroy(transform.GetChild(i).gameObject);
}
```

### 坑 4：闭包捕获迭代变量（C# 语言版本差异，老版本要小心）

C# 5 之后 `foreach` 迭代变量**每次迭代都会新建**，闭包捕获是安全的：

csharp

```csharp
var actions = new List<Action>();
foreach (var i in new[] { 1, 2, 3 })
{
    actions.Add(() => Debug.Log(i));   // ✅ C# 5+ 正确输出 1/2/3
}
```

但如果你是老项目（Unity 5.x 时代的 Mono，C# 版本低于 5），这里会三个都打 3。**遇到老代码看到莫名其妙的闭包 bug，先怀疑这里。**

### 坑 5：Unity 热路径上的 GC 分配

`foreach` 在 Unity 老版本（Mono 后端，C# 版本较低时）**会对枚举器装箱产生 GC**，每帧跑的循环里会堆积垃圾。现代 Unity（2018.3+ 的 .NET 4.x / C# 7.3+，以及 IL2CPP），编译器对数组和部分集合的 `foreach` 做了优化，**不分配 GC**。

经验建议：

- 数组 `foreach`：**无 GC**，放心用
- `List<T>` `foreach`：**无 GC**（新版），老版本有
- `Dictionary` / LINQ 查询：**有 GC 或开销**，热路径慎用
- 每帧 `Update` 里跑的循环：能改 `for` 就改 `for`，尤其移动端

---

## `foreach` vs `for` 怎么选

|场景|选谁|理由|
|---|---|---|
|只读遍历、关心元素不关心下标|`foreach`|语义清晰，不会越界|
|需要改元素（值类型）|`for`|索引赋值|
|需要遍历时增删|`for` 倒序|避免枚举器失效|
|数组热路径（子弹、粒子）|`for`|无枚举器开销，可能更容易被 JIT 优化|
|需要下标参与逻辑|`for`|有 `i` 可用|
|字典遍历|`foreach`|`for` 不好写|
|LINQ 查询|`foreach`|天然搭配|

---

## 进阶：`yield return` 和自己写可遍历类型

如果你想让自己的类支持 `foreach`，实现 `IEnumerable<T>` 就行：

csharp

```csharp
public class EnemySquad : IEnumerable<Enemy>
{
    Enemy[] enemies;

    public IEnumerator<Enemy> GetEnumerator()
    {
        foreach (var e in enemies)
            if (e != null && e.IsAlive)       // 只遍历活着的
                yield return e;
    }

    IEnumerator IEnumerable.GetEnumerator() => GetEnumerator();
}

// 用起来
foreach (var enemy in squad)   // 自动跳过死亡单位
{
    enemy.TakeDamage(10);
}
```

或者用 `yield return` 写自定义迭代器——这是 `foreach` 最强大的地方，把“怎么遍历”的逻辑封装进类型内部，调用方完全不感知。

---

## 和前面几轮知识的串联

到这儿你 C# 基础语法的核心就齐了：

- `namespace` 管“代码放哪”
- `protected` / `public` 管“谁能看见”
- `virtual` / `override` 管“子类能不能改”
- `abstract` 管“必须实现”
- Mediator 管“一堆对象怎么对话”
- `foreach` 管“一堆元素怎么挨个处理”

再往上走就是 LINQ（`foreach` 的声明式兄弟）、协程（`yield return` 的另一面）、异步（`async/await`）——都是这套语法的延伸。