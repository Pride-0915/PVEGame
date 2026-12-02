顺着你前面已经问过的 `override`、`abstract`、MonoBehaviour 这条线，`virtual` 就是这套继承体系里“**开一个口子，让子类可以改写**”的关键字——它是 C# 里实现运行时多态的三把钥匙之一（另两把是 `abstract` 和 `interface`）。

---

## 一句话理解

**`virtual` = 父类给方法标一个“允许子类改写”的授权标签。**​ 加了它，子类才能用 `override` 提供自己的版本；运行时到底跑哪一版，看**对象的实际类型**，不看变量声明的类型。

按 C# 规范，`virtual` 可以标记**方法、属性、索引器、事件**——不仅仅是方法 。

---

## 最小示例，先看效果

Unity 官方教程里的经典例子是水果切块，我换个更贴你项目的写法：

```
public class Enemy
{
    public virtual void Attack()                 // ← virtual 打开口子
        => Debug.Log("敌人发起攻击");
}

public class Orc : Enemy
{
    public override void Attack()                // ← override 接住并改写
        => Debug.Log("兽人挥斧头");
}

public class Dragon : Enemy
{
    public override void Attack()
        => Debug.Log("巨龙喷火");
}
```

调用时：

```
Enemy e1 = new Orc();
Enemy e2 = new Dragon();
e1.Attack();   // 兽人挥斧头
e2.Attack();   // 巨龙喷火
```

**变量声明都是 `Enemy`，但实际跑的是子类版本。**​ 这就是“父类引用指向子类对象时，调用的是子类重写后的方法” 。

如果 `Attack` 没加 `virtual`，这两行都会输出“敌人发起攻击”——**多态失效**。

---

## `virtual` 的三个核心特性

### 特性 1：有默认实现（这是和 `abstract` 最大的区别）

```
public virtual void Attack()
    => Debug.Log("敌人发起攻击");     // ← 有方法体
```

子类可以改写，也**可以完全不管**——不管就沿用父类的默认行为。这一点和 `abstract` 形成鲜明对照：

|关键字|有默认实现吗|子类必须改吗|
|---|---|---|
|`virtual`|✅ 有|❌ 可选|
|`abstract`|❌ 没有|✅ 必须|

判据：**有默认写法用 `virtual`，没默认写法用 `abstract`。**

### 特性 2：`base.` 可以“复用父类 + 叠加子类”

`override` 不等于把父类版本扔掉。用 `base.方法名()` 能在子类版本里带着父类一起跑 ：

```
public class Boss : Enemy
{
    public override void Attack()
    {
        base.Attack();                  // 先跑父类逻辑
        Debug.Log("Boss 追加一段连击");   // 再叠加子类逻辑
    }
}
```

**调不调 `base.` 由子类决定**——想完全替换就别调，想扩展就调一下。Unity 官方教程里 `Apple.Chop()` 就是先 `base.Chop()` 再加自己逻辑的标准写法 。

### 特性 3：父类调用虚方法时，会自动分派到子类版本

这条最容易被忽略但很重要——**如果父类自己的某个方法里调了虚方法，而子类重写了它，那么从父类代码里发起的调用也会跑到子类版本**：

```
public class EnemyBase : MonoBehaviour
{
    void Start()
    {
        Attack();                       // ← 这里调的是虚方法
    }

    public virtual void Attack()
        => Debug.Log("默认攻击");
}

public class Orc : EnemyBase
{
    public override void Attack()
        => Debug.Log("兽人挥斧");         // Start 里最终跑的是这句
}
```

`Start` 定义在父类里，但挂到 `Orc` 物体上时，跑的是 `Orc.Attack()`。这是很多 Unity 框架做“模板钩子”的底层机制 。

---

## Unity 里最典型的 `virtual` 用法

### 用法 1：敌人基类的差异化行为

```
public abstract class EnemyBase : MonoBehaviour
{
    [SerializeField] protected int maxHp = 100;
    protected int hp;

    protected virtual void Awake() => hp = maxHp;   // 子类可扩可改

    public virtual void TakeDamage(int dmg)         // 默认扣血
    {
        hp -= dmg;
        if (hp <= 0) Die();
    }

    protected virtual void Die()                    // 默认销毁
        => Destroy(gameObject);

    public abstract void Attack();                  // 强制子类实现
}

public class BossEnemy : EnemyBase
{
    [SerializeField] GameObject deathVFX;

    public override void Attack()
        => Debug.Log("Boss 抡大锤");

    protected override void Die()                    // 改写死亡表现
    {
        Instantiate(deathVFX, transform.position, Quaternion.identity);
        Destroy(gameObject, 1.5f);                   // 延迟销毁，播完动画
        // 故意不调 base.Die()，因为销毁时机已经自己接管
    }
}
```

**`virtual`（TakeDamage/Die/Awake）+ `abstract`（Attack）混用**是 Unity 基类的教科书级写法：能给的默认行为给出来，不能给强制子类回答。

### 用法 2：`protected virtual` —— 给子类留的“内部扩展点”

这是你前几轮问 `protected` 时提过的组合，现在能给完整解释：

```
public class Character : MonoBehaviour
{
    [SerializeField] protected int hp = 100;

    public void ReceiveDamage(int dmg)       // 外部唯一入口（非 virtual）
    {
        int final = CalcDamage(dmg);         // ← 内部环节允许子类定制
        hp -= final;
        if (hp <= 0) OnDead();               // ← 另一个钩子
    }

    protected virtual int CalcDamage(int dmg)
        => dmg;                              // 默认不减免

    protected virtual void OnDead()
        => Destroy(gameObject);
}

public class Tank : Character
{
    protected override int CalcDamage(int dmg)
        => Mathf.Max(1, dmg - 10);           // 坦克固定减伤 10
}
```

外部只能调 `ReceiveDamage`，但**内部每一步怎么算由子类决定**​ —— 这就是**模板方法模式**在 Unity 里的常见形态，也是前面讲 Facade / Mediator 时反复出现的“骨架 + 钩子”结构。

### 用法 3：配 `foreach` + 泛型做批量调度

```
public abstract class PoolableObject : MonoBehaviour
{
    public virtual void OnSpawn() { }        // 默认空实现，子类按需重写
    public virtual void OnDespawn() { }
}

public class Bullet : PoolableObject
{
    public override void OnSpawn()
        => GetComponent<Rigidbody>().velocity = transform.forward * 20;

    public override void OnDespawn()
        => StopAllCoroutines();
}

// 对象池批量唤醒
public void SpawnAll<T>(List<T> pool) where T : PoolableObject
{
    foreach (var obj in pool) obj.OnSpawn();  // 多态分派
}
```

这里 `virtual` 提供了“可选钩子”——子弹关心 OnSpawn，特效可能只关心 OnDespawn，不强求每个子类都实现全部。

---

## ⚠️ 几个高频坑

### 坑 1：忘了写 `virtual`，子类用 `new` 隐藏

```
public class Base { public void Foo() => Debug.Log("Base"); }
public class Derived : Base { public new void Foo() => Debug.Log("Derived"); }

Base b = new Derived();
b.Foo();    // 输出 "Base" —— 多态失效
```

编译器只给一个 warning，程序照跑但行为错。**Unity Console 看到 `hides inherited member` 警告别忽略**，基本就是这里出问题。

### 坑 2：构造函数 / `Awake` 里调虚方法

```
public class Base
{
    public Base() => Init();                 // ❌ 危险
    protected virtual void Init() { }
}

public class Derived : Base
{
    int data;
    protected override void Init()
        => data = 42;                        // 可能不生效
}
```

C# 构造顺序是**先父后子**。父类构造跑 `Init()` 时，子类字段还没初始化——轻则逻辑错，重则 NRE。

Unity 里等价的坑：**`Awake` 里调虚方法时，子类的 `Awake` 还没跑过，字段可能是默认值**。规避方案：把虚方法调用挪到 `Start` 之后，或者用显式初始化方法。

### 坑 3：以为 `virtual` 会自动带 `base.` 调用

**不会**。子类 `override` 后如果不写 `base.方法名()`，父类版本就完全被替换掉了，不会自动执行。想保留父类逻辑必须手动调。

### 坑 4：无脑给所有方法加 `virtual`

“万一以后要改呢？”——这是过度设计。加 `virtual` 等于对外承诺“这个点随时可能被改写”，多一层维护负担。判据：**真出现两三个子类需要不同实现时再加**，只有一个实现就先别开。

### 坑 5：和 `private` / `static` 组合

- `private virtual` ❌ —— 子类看不见，改不了，自相矛盾
- `static virtual` ❌（C# 10 之前）—— 静态方法属于类不属于实例，没有多态分派；C# 10+ 的 static virtual 只在 interface 里特定场景用，别乱套
- 常见可用组合是 `public virtual` / `protected virtual` / `internal virtual` 等（其中 `protected virtual` 正好是把内部扩展点留给子类的常用组合）

---

## 一张表把 `virtual` 放在家族里看

|关键字|有实现吗|子类必须改吗|能实例化吗|语义|
|---|---|---|---|---|
|普通方法|✅|—|—|固定行为，不能改|
|`virtual`|✅|❌ 可选|—|默认行为，可改|
|`abstract`|❌|✅ 必须|类不能实例化|只定义契约|
|`override`|✅（改写版）|可再被 override（除非 sealed）|—|兑现/改写|
|`new`|✅|—|—|隐藏父类（**不是**多态）|

一句口诀：**没加 `virtual` 就不能 `override`，只能 `new` 隐藏；`new` 隐藏没有多态，`override` 才有。**

---

## 和你前面所有知识的串联

到这里你 C# 面向对象核心武器库彻底齐了：

```
namespace MyGame.Battle                   // 抽屉
{
    public interface IDamageable          // 契约（多继承友好）
    { void TakeDamage(int dmg); }

    public abstract class EntityBase      // 抽象基类（强制 + 共享）
        : MonoBehaviour, IDamageable
    {
        protected int hp;                 // protected：子类可见
        public virtual void OnHurt()      // ★ virtual：可选改写钩子
            => Debug.Log("受伤");
        public abstract void Attack();    // abstract：强制实现

        public void TakeDamage(int dmg)   // 模板方法：外部唯一入口
        { hp -= dmg; OnHurt(); }
    }

    public class Orc : EntityBase
    {
        public override void OnHurt()               // override：改写钩子
            => Debug.Log("兽人怒吼");
        public override void Attack()               // override：兑现契约
            => Debug.Log("兽人挥斧");
    }
}
```

- `namespace` 管“放哪”
- `interface` 管“能做什么”
- `abstract` 管“必须做什么”
- **`virtual` 管“可以怎么改”（可选扩展点）**
- `override` 管“实际怎么改”
- `protected` 管“谁能看见”
- 泛型 `<T> where T : X` 管“怎么复用 + 约束”
- `foreach` 管“怎么批量处理”
- Mediator 管“对象怎么对话”
- Facade 管“复杂系统怎么给简单入口”
- MonoBehaviour 把这一切钉到 GameObject 上

`virtual` 是这条链里**最“克制”、也是日常用得最多**的一个——它不像 `abstract` 那么强硬，也不像普通方法那么死板，是“默认给一份，但尊重子类个性”的平衡点。

---

想继续深挖，可以挑：**`sealed override` 阻止进一步重写**、**C# 8+ 的 default interface method 和 virtual 的区别**、**virtual 属性的 getter/setter 覆写**、或者**virtual 方法在 IL2CPP AOT 下的性能考量**——都是进阶 Unity 架构里绕不过去的点。