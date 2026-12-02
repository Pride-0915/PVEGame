## 一句话理解

**namespace 是一个“容器 / 逻辑分组”，用来把相关的类、接口、结构体等装在一起，并避免同名冲突。**

就像文件系统里的文件夹：不同文件夹里可以有同名文件，不会打架；namespace 对代码做同样的事。

---

## 为什么需要它

假设你在写一个项目，引入了一个第三方库，里面有个 `class Logger`；你自己也写了个 `class Logger`。没有 namespace 的话，编译器直接报“重名冲突”。

有了 namespace，两者各待各的“文件夹”，互不干扰：

csharp

```csharp
namespace MyCompany.Logging
{
    class Logger { /* 你自己的 */ }
}

namespace ThirdParty.Utils
{
    class Logger { /* 别人的 */ }
}
```

使用时用**完整限定名**区分：

csharp

```csharp
MyCompany.Logging.Logger log1;
ThirdParty.Utils.Logger log2;
```

---

## 基本写法

csharp

```csharp
namespace 公司名.项目名.模块名
{
    public class Animal { }
    public class Dog { }
    interface IFlyable { }
}
```

命名惯例通常是 **`公司.产品.模块`**​ 的层级结构，用 `.` 表示嵌套，例如 `System.Collections.Generic`（.NET 自带的泛型集合就在这一层）。

---

## 用 `using` 引入，省得写全名

每次都写 `System.Collections.Generic.List<int>` 太啰嗦，于是在文件顶部用 `using` 导入：

csharp

```csharp
using System;
using System.Collections.Generic;

namespace MyApp
{
    class Program
    {
        static void Main()
        {
            List<int> nums = new List<int>();  // 不用写全名了
            Console.WriteLine("Hello");
        }
    }
}
```

`using` 的作用就是：**告诉编译器“我这个文件时常用这个命名空间下的东西，看到 `List` 就去那儿找”**。

---

## 几个常见写法（C# 版本演进）

**1. 传统块作用域写法**

csharp

```csharp
namespace MyApp.Models
{
    public class User { }
}
```

**2. 嵌套写法**

csharp

```csharp
namespace MyApp
{
    namespace Models          // 等价于 namespace MyApp.Models
    {
        public class User { }
    }
}
```

**3. 文件范围命名空间（C# 10+，推荐新项目用）**​ —— 少一层缩进，代码更清爽：

csharp

```csharp
namespace MyApp.Models;   // 注意结尾分号，后面整个文件都在这个 namespace 下

public class User { }
public class Order { }
```

**4. `using` 静态导入（C# 6+）**​ —— 连类名都省：

csharp

```csharp
using static System.Math;   // 直接把 Math 的静态成员引进来

double x = Sqrt(16);        // 不用写 Math.Sqrt
```

**5. 给命名空间起别名**​ —— 解决两个库同名时的尴尬：

csharp

```csharp
using MyLog = MyCompany.Logging.Logger;
using ThirdLog = ThirdParty.Utils.Logger;

MyLog log1;    // 清楚指哪个
ThirdLog log2;
```

---

## 和你前面问题的关系

把前面几轮串起来看，一个典型的 C# 文件“骨架”是这样的：

csharp

```csharp
using System;                    // ① 引入外部命名空间

namespace MyApp.Animals          // ② 给自己代码归类，防冲突
{
    public abstract class Animal        // ③ 抽象类
    {
        protected string name;          // ④ protected：子类可见
        public abstract void MakeSound();
    }

    public class Dog : Animal
    {
        public override void MakeSound() // ⑤ override：改写父类虚/抽象方法
            => Console.WriteLine("汪汪");
    }
}
```

从外到内的层次就是：**namespace → class → 成员（字段/方法）**，访问级别（`public` / `protected` / `private`）控制成员的可见性，`virtual`/`override` 控制方法的重写，`namespace` 控制**整个类放在哪个“逻辑抽屉”里**。

---

## 一句话总结

> **namespace = 代码的“姓氏 + 家族”。**​ 类的短名字（如 `Dog`）好比“名”，namespace（如 `MyApp.Animals`）好比“姓”。有了姓，同名的人才不会认错；有了 `using`，日常叫“名”就够了。

如果接下来想聊 `.NET` 里常见的 `System` 系列命名空间分别装了什么（`System.Linq`、`System.Threading.Tasks` 等），或者 `namespace` 和 `程序集（assembly）`、`.csproj` 的关系，随时说。