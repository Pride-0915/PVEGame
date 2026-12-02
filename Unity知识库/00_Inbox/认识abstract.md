顺着你前面学 `virtual`、`override`、泛型和 Panel 的路子，`abstract`（抽象）是这套继承体系里“最严格、最强制”的一档——`virtual` 是“允许子类改”，`abstract` 是“**必须子类实现，父类自己不写**”。

---

## 一句话理解

**`abstract` = 父类只画“空白填空卷”，答案必须由子类写。**​ 抽象类本身不能被实例化，抽象成员只有签名没有实现，非抽象子类必须把每个抽象成员都补齐。

类比：`virtual` 像“默认套餐，可以换菜”，`abstract` 像“菜单上写着‘做法待定’，每家分店必须自己定义”。

---

## 三种基本用法

### 1. 抽象类（`abstract class`）

不能被 `new`，只能当基类用：

csharp

```csharp
public abstract class EnemyBase : MonoBehaviour
{
    protected int hp = 100;              // 可以有字段
    protected virtual void Awake() { }   // 可以有普通方法
    public abstract void Attack();       // ← 抽象成员，强制子类实现
    public abstract int MaxHp { get; }   // 抽象属性也可以
}
```

csharp

```csharp
// var e = new EnemyBase();   ❌ 编译错误：抽象类不能实例化
```

### 2. 抽象方法 / 属性 / 事件

只有签名，没有方法体，用分号直接结束：

csharp

```csharp
public abstract void TakeDamage(int dmg);
public abstract string Name { get; protected set; }
public abstract event Action OnDie;
```

### 3. 抽象子类可以不实现，继续往下传

如果子类自己也标 `abstract`，它可以不补齐父类的抽象成员——压力继续甩给下一代：

csharp

```csharp
public abstract class BossBase : EnemyBase
{
    // 可以不实现 Attack，BossBase 也是抽象的
    public abstract void PhaseChange();  // 再加一条新契约
}

public class FinalBoss : BossBase        // 非抽象，必须全补齐
{
    public override void Attack() => Debug.Log("抡锤子");
    public override int MaxHp => 5000;
    public override void PhaseChange() => Debug.Log("进入二阶段");
}
```

---

## `abstract` vs `virtual` 对照

|维度|`virtual`|`abstract`|
|---|---|---|
|有默认实现吗|✅ 有，子类可选改|❌ 没有，子类必须写|
|所在类必须抽象吗|不必须|**必须**​|
|子类能否不改|✅ 可以沿用父类|❌ 非抽象子类必须 override|
|语义|“可以这样改”|“必须你来定”|
|关键字|`virtual` + `override`|`abstract` + `override`|

一句判断：**有默认写法用 `virtual`，没默认写法用 `abstract`。**

---

## Unity 实战场景

### 场景 1：敌人基类（最经典）

csharp

```csharp
public abstract class EnemyBase : MonoBehaviour
{
    [SerializeField] protected int maxHp = 100;
    protected int hp;

    protected virtual void Awake() => hp = maxHp;

    // 强制每个敌人定义自己的攻击方式
    public abstract void Attack();

    // 有默认实现，允许改写
    public virtual void TakeDamage(int dmg)
    {
        hp -= dmg;
        if (hp <= 0) Die();
    }

    protected virtual void Die() => Destroy(gameObject);
}

public class OrcEnemy : EnemyBase
{
    public override void Attack() => Debug.Log("兽人挥斧");
}

public class DragonEnemy : EnemyBase
{
    [SerializeField] GameObject deathVFX;

    public override void Attack() => Debug.Log("巨龙喷火");

    protected override void Die()           // 覆写死亡表现
    {
        Instantiate(deathVFX, transform.position, Quaternion.identity);
        Destroy(gameObject, 1.5f);          // 延迟销毁，播完动画
    }
}
```

### 场景 2：UIPanel 抽象基类（呼应你上一轮问的 Panel）

csharp

```csharp
public abstract class UIPanel : MonoBehaviour
{
    public abstract PanelLayer Layer { get; }   // 每个面板必须声明自己在哪层
    public virtual bool IsPauseGame => false;   // 默认不暂停游戏

    public virtual void OnOpen()  => gameObject.SetActive(true);
    public virtual void OnClose() => gameObject.SetActive(false);
}

public class MainMenuPanel : UIPanel
{
    public override PanelLayer Layer => PanelLayer.Main;
    public override void OnOpen()
    {
        base.OnOpen();
        Debug.Log("主菜单打开");
    }
}

public class PausePanel : UIPanel
{
    public override PanelLayer Layer => PanelLayer.Popup;
    public override bool IsPauseGame => true;   // 暂停面板会冻结时间
}
```

**UIManager 只认 `UIPanel`，具体是什么面板它完全不知道**——这就是抽象 + 多态配合中介者模式的标准姿势。

### 场景 3：状态基类（状态机）

csharp

```csharp
public abstract class IState
{
    public abstract void Enter();
    public abstract void Update();
    public abstract void Exit();
}

public class IdleState : IState
{
    public override void Enter()  => Debug.Log("进入待机");
    public override void Update() { /* 检测是否发现玩家 */ }
    public override void Exit()   => Debug.Log("离开待机");
}

public class StateMachine
{
    IState current;
    public void Switch<T>() where T : IState, new()   // 泛型 + 抽象约束
    {
        current?.Exit();
        current = new T();
        current.Enter();
    }
}
```

---

## `abstract class` vs `interface` 怎么选

Unity 里两者都常用，但语义差别很大：

|场景|用 `abstract class`|用 `interface`|
|---|---|---|
|需要共享字段/状态|✅ 可以有字段|❌ 不能有字段|
|需要构造逻辑 / Awake|✅ MonoBehaviour 派生|❌|
|需要多继承|❌ C# 单继承|✅ 一个类可实现多个接口|
|跨继承体系的能力契约（如 `IDamageable`）|❌|✅|
|需要提供默认实现|✅ virtual 方法|⚠️ C# 8+ 支持默认实现，Unity 版本需确认|

**经验法则**：

- “是一个什么东西”（is-a）且要共享实现 → **abstract class**
- “能做什么事”（can-do）跨类型复用 → **interface**

Unity 里 `MonoBehaviour` 派生树只能用 abstract class（因为要挂 GameObject），纯逻辑能力（如 `IDamageable`、`IPoolable`）通常用 interface。

---

## ⚠️ 几个高频坑

### 坑 1：抽象类挂不上 GameObject

csharp

```csharp
public abstract class EnemyBase : MonoBehaviour { }
// 拖拽到物体上时 Unity 会警告：不能实例化抽象类
```

**抽象类本身不能作为组件挂载**，只有具体实现（如 `OrcEnemy`）才行。想让 Inspector 上看到字段，把 `[SerializeField]` 写在基类里是可以继承显示的。

### 坑 2：忘了实现全部抽象成员

非抽象子类必须 override **所有**继承链上的抽象成员，少一个都会编译报错。遇到“`X does not implement inherited abstract member Y`”就是这个原因。

### 坑 3：抽象方法带方法体

csharp

```csharp
public abstract void Foo() { }   // ❌ 编译错误
```

抽象方法不能有实现体，想有默认实现请用 `virtual`。

### 坑 4：abstract 和 static / private / sealed 冲突

- `abstract static` ❌ —— 抽象方法必须靠实例多态分派
- `abstract private` ❌ —— 子类看不见，无法 override
- `abstract sealed` ❌ —— 一个强制改、一个禁止改，自相矛盾

### 坑 5：过度抽象

“万一以后有子类呢？”——把只有一个实现的类标 abstract 是**过度设计**。等真出现第二个子类、且两者共用骨架时再抽取基类。

---

## 和前面知识的总串联

到这里你的 C# 面向对象核心武器库就完整了：

text

```text
namespace MyGame.Battle                   // 抽屉
{
    public interface IDamageable          // 能力契约（跨继承树）
    { void TakeDamage(int dmg); }

    public abstract class EntityBase      // ★ 抽象基类：不能实例化，强制契约
        : MonoBehaviour, IDamageable
    {
        protected int hp;                 // protected：子类可见
        public abstract void Attack();    // ★ 抽象：必须子类实现
        public virtual void OnHurt()      // virtual：可选改写
            => Debug.Log("受伤");
        public void TakeDamage(int dmg)   // 接口实现（非抽象，共用逻辑）
        { hp -= dmg; OnHurt(); }
    }

    public class OrcEnemy : EntityBase
    {
        public override void Attack()     // override：兑现抽象契约
            => Debug.Log("兽人挥斧");
        public override void OnHurt()     // override：改写虚方法
            => Debug.Log("兽人怒吼");
    }
}
```

- `namespace` 管“放哪”
- `interface` 管“能做什么”（多继承友好）
- `abstract` 管“**必须做什么**（强制契约）”
- `virtual` 管“可以怎么改”（可选扩展）
- `override` 管“实际怎么改”
- `protected` 管“子类能看什么”
- 泛型 `<T> where T : Xxx` 管“怎么约束 + 复用”
- `foreach` 管“怎么批量处理”
- Mediator 管“对象之间怎么对话”

`abstract` 是这条链的**“契约之王”**——它把“子类必须回答什么问题”用编译器强制钉死，避免运行时才发现漏实现。