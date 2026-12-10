---
status: 已归档
archived: 2026-12-10
concept: "[[概念 · CSharp 泛型类型参数约束]]"
---

`where T : AbstractController` 是 **C# 泛型类型参数约束**，意思是：**这个泛型类型 `T` 必须是 `AbstractController` 或者继承自 `AbstractController`。**

简单说，它不是执行代码，而是在**编译期限制泛型类型**。

---

## 1. 基本语法

例如：

```
void GetController<T>() where T : AbstractController
{
}
```

这里的：

```
where T : AbstractController
```

表示：

> 调用 `GetController<T>()` 时，`T` 必须是 `AbstractController` 类型，或者是它的子类。

所以可以这样调用：

```
GetController<PlayerController>();
GetController<EnemyController>();
```

前提是：

```
public class PlayerController : AbstractController
{
}

public class EnemyController : AbstractController
{
}
```

但不能这样：

```
GetController<MonoBehaviour>();
```

因为 `MonoBehaviour` 不是 `AbstractController` 的子类，编译会直接报错。

---

## 2. 放在哪里写

### 泛型方法上

```
public T GetController<T>() where T : AbstractController
{
    return gameObject.GetComponent<T>();
}
```

### 泛型类上

```
public class StateMachine<T> where T : AbstractController
{
    private T controller;
}
```

使用时：

```
StateMachine<PlayerController> machine;
```

也要求：

```
PlayerController : AbstractController
```

---

## 3. 在你的状态机里的意思

假设你有：

```
public abstract class AbstractController : MonoBehaviour
{
    public StateMachine stateMachine;
}
```

然后状态里可能有：

```
protected T GetController<T>() where T : AbstractController
{
    return m_Machine.GetComponent<T>();
}
```

那这行的意思就是：

```
GetController<PlayerController>();
```

只有在 `PlayerController` 继承 `AbstractController` 时才允许。

它保证了这个方法拿到的 `T`，一定是某种控制器类型，而不是随便一个组件。

---

## 4. 为什么需要它

如果没有约束：

```
T GetController<T>()
{
    return gameObject.GetComponent<T>();
}
```

那 `T` 可以是任何类型：

```
GetController<Transform>();
GetController<AudioSource>();
GetController<int>();
```

但你的状态机可能希望只处理 `AbstractController` 的子类。

加了约束以后：

```
T GetController<T>() where T : AbstractController
```

就只能：

```
GetController<PlayerController>();
GetController<EnemyController>();
```

这样更安全。

---

## 5. 有约束后能做什么

比如：

```
T GetController<T>() where T : AbstractController
{
    T controller = gameObject.GetComponent<T>();

    if (controller != null)
    {
        controller.enabled = true;
    }

    return controller;
}
```

如果 `AbstractController` 里有：

```
public abstract class AbstractController : MonoBehaviour
{
    public float moveSpeed;

    public virtual void Init()
    {
    }
}
```

那么写法里就可以访问：

```
controller.moveSpeed;
controller.Init();
```

因为 `where T : AbstractController` 已经告诉编译器：

> `T` 一定是 `AbstractController` 或它的子类。

所以编译器允许你访问 `AbstractController` 里的公共/受保护成员。

---

## 6. 注意：它不是创建对象

这个：

```
where T : AbstractController
```

不是说自动创建了一个 `AbstractController`，也不是强制转换。

真正拿到对象还是需要代码，例如：

```
gameObject.GetComponent<T>();
```

完整例子：

```
protected T GetController<T>() where T : AbstractController
{
    return m_Machine.GetComponent<T>();
}
```

调用：

```
var player = GetController<PlayerController>();
```

背后过程大概是：

```
T controller = GetComponent<T>();
return controller;
```

`where` 只是限制 `T` 的类型范围。

---

## 7. 和 `GetComponent<T>()` 一起用

在 Unity 中常见写法：

```
T controller = GetComponent<T>();
```

如果 `T` 是 `PlayerController`，它等价于：

```
PlayerController controller = GetComponent<PlayerController>();
```

如果物体上有这个组件，就返回实例；没有就返回 `null`。

所以一般建议：

```
protected T GetController<T>() where T : AbstractController
{
    T controller = m_Machine.GetComponent<T>();

    if (controller == null)
    {
        Debug.LogWarning($"未找到控制器: {typeof(T).Name}");
    }

    return controller;
}
```

---

## 8. 常见泛型约束

C# 里 `where` 有很多写法：

### 继承类约束

```
where T : AbstractController
```

表示 `T` 必须是 `AbstractController` 或其子类。

---

### 接口约束

```
where T : IState
```

表示 `T` 必须实现 `IState` 接口。

---

### 无参构造函数约束

```
where T : new()
```

表示 `T` 必须有一个无参构造函数。

例如：

```
T Create<T>() where T : new()
{
    return new T();
}
```

---

### 引用类型约束

```
where T : class
```

表示 `T` 必须是引用类型，比如 class、interface、delegate。

---

### 值类型约束

```
where T : struct
```

表示 `T` 必须是值类型，比如 int、float、struct、enum。

---

### 多个约束

```
T Create<T>() where T : AbstractController, new()
{
    return new T();
}
```

表示：

1. `T` 必须是 `AbstractController` 或其子类；
2. `T` 必须有公共无参构造函数。

---

## 9. 总结一句话

```
where T : AbstractController
```

意思是：

> 限制泛型 `T` 只能是 `AbstractController` 或者继承自 `AbstractController` 的类型。

在你这种状态机/控制器代码里，它的作用是：

> 保证传入的泛型类型是角色控制器类型，这样状态机才能安全地获取并使用对应控制器。