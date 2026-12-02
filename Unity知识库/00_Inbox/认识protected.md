`protected` 是面向对象编程语言（如 Java、C++、C# 等）中的一种**访问修饰符**（Access Modifier），用于控制类成员（字段、方法、构造函数等）的可见性。

---

## 访问级别对比

以 Java 为例，四种访问修饰符的权限范围：

|修饰符|同类|同包|子类|不同包非子类|
|---|---|---|---|---|
|`private`|✅|❌|❌|❌|
|（默认/default）|✅|✅|❌|❌|
|**`protected`**​|✅|✅|✅|❌|
|`public`|✅|✅|✅|✅|

---

## 核心规则

`protected` 的可见性可以概括为：

1. **本类内部**可以访问
2. **同一个包中的其他类**可以访问
3. **不同包中的子类**可以访问（通过继承）

简单来说，`protected` 比 `private` 更开放，比 `public` 更收敛——它**对子类"开了一扇门"**，但对外界仍然封闭。

---

## 代码示例（Java）

```
// 父类
package com.example.animal;

public class Animal {
    private String secret = "基因密码";       // 只有自己知道
    protected String name = "动物";            // 子类可以继承使用
    protected void eat() {                     // 子类可以调用/重写
        System.out.println(name + "在吃东西");
    }
}

// 子类（不同包）
package com.example.zoo;

import com.example.animal.Animal;

public class Dog extends Animal {
    public void bark() {
        System.out.println(name + "在叫");  // ✅ 可以访问父类的 protected 成员
        eat();                               // ✅ 可以调用父类的 protected 方法
        // System.out.println(secret);       // ❌ 编译报错！private 不可访问
    }
}
```

---

## 使用场景

|场景|说明|
|---|---|
|**模板方法模式**​|父类中用 `protected` 定义抽象步骤，子类实现细节|
|**框架开发**​|暴露扩展点给子类，但不暴露给外部调用者|
|**给子类留"后门"**​|某些内部逻辑允许子类定制，但不允许外部直接调用|

---

## 设计原则

> **"对扩展开放，对修改封闭"**（开闭原则）

`protected` 正是这一原则的体现——它允许子类扩展父类的行为，同时防止外部代码直接依赖内部实现细节，是对封装性的一步"有节制的让步"。

如果你是在学习某个具体语言（Java / C++ / C# / Python 等）中遇到的 `protected`，可以告诉我，我帮你针对性讲解。

## 一、`protected` 在 C# 里的准确含义

**同一个类内部，或者派生类（子类）中可以访问；外部代码（哪怕在同一个程序集）访问不了。**

C# 里完整的访问修饰符族谱（含两个 C# 特有的组合）：

|修饰符|谁能访问|
|---|---|
|`private`|只有本类|
|（默认，不写）|类成员 → `private`；顶级类 → `internal`|
|`internal`|同一个程序集（assembly）内任何代码|
|**`protected`**​|**本类 + 派生类**（无论派生类在哪个程序集）|
|`protected internal`|**同程序集任何人**​ ∪ **跨程序集的派生类**（是“并集”）|
|`private protected`（C# 7.2+）|本类 + **同一个程序集里的**派生类（是“交集”）|
|`public`|谁都能访问|

> 💡 `protected internal` 是“或”，`private protected` 是“且”——这俩是 C# 面试高频坑点，别搞反。