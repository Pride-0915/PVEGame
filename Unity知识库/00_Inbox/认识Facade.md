顺着你前几轮 `protected` → `virtual/override` → 中介者 → `abstract` 的路线，Facade（外观模式）是 GoF 23 个设计模式里**最容易理解、也最容易在实际项目里被“无意中使用”**的一个——它和中介者是“兄弟模式”，经常一起被拿来对比。

---

## 一句话理解

**Facade = 给一堆复杂子系统装一个“前台接待窗口”，外面的人只跟前台说话，不用认识里面每个部门。**

类比：去医院看病，你不直接找化验科、药房、收费处、医生——你挂个号，导诊台（前台）帮你把流程串起来。这个导诊台就是 Facade 。

---

## 为什么需要它：先看没有 Facade 的世界

游戏启动时，你要做的事情通常至少包括：

```
// ❌ 没有 Facade：调用方直接跟所有子系统打交道
void Start()
{
    saveSystem.Load();               // 读存档
    audioSystem.Init();              // 初始化音频
    audioSystem.PlayBGM("main");     // 播 BGM
    uiSystem.ShowLoading();          // 显示加载界面
    sceneSystem.LoadMainScene();     // 加载主场景
    uiSystem.HideLoading();          // 隐藏加载界面
    analyticsSystem.Track("boot");   // 埋点
    // 顺序错一步就可能出问题……
}
```

问题：

- 调用方必须认识 5 个系统，还得**知道正确的调用顺序**
- 换一个系统（比如把 `saveSystem` 换成云存档）要改所有调用点
- 每个新写的入口脚本都得复制一遍这套流程

**Facade 的做法**：把这些编排逻辑塞进一个 `GameFacade`，外面只调一个方法：

```
// ✅ 有 Facade：一行搞定
void Start()
{
    GameFacade.Instance.LaunchGame();
}
```

---

## 模式结构（3 个角色）

|角色|职责|
|---|---|
|**Facade**（外观类）|持有子系统引用，对外暴露简化接口，负责流程编排|
|**Subsystem**（子系统）|各业务模块，保持职责单一，**不知道 Facade 存在**​|
|**Client**（客户端）|只面向 Facade 调用，不直接依赖子系统|

**关键特征**：Facade 只做“调度和转发”，不写业务逻辑——业务留在子系统里 。这是它和“上帝类”最本质的区别。

---

## Unity 完整示例

### 子系统（各自独立，互不感知）

```
public class SaveSystem : MonoBehaviour
{
    public void Load() => Debug.Log("读取存档");
}

public class AudioSystem : MonoBehaviour
{
    public void Init() => Debug.Log("音频初始化");
    public void PlayBGM(string name) => Debug.Log($"播放 BGM: {name}");
}

public class UISystem : MonoBehaviour
{
    public void ShowLoading() => Debug.Log("显示加载界面");
    public void HideLoading() => Debug.Log("隐藏加载界面");
}

public class SceneSystem : MonoBehaviour
{
    public void LoadMainScene() => Debug.Log("加载主场景");
}
```

### 外观类（编排流程，不含业务）

```
public class GameFacade : MonoBehaviour
{
    public static GameFacade Instance { get; private set; }

    [SerializeField] SaveSystem save;
    [SerializeField] AudioSystem audio;
    [SerializeField] UISystem ui;
    [SerializeField] SceneSystem scene;

    void Awake() => Instance = this;

    // 对外只暴露“意图”，不暴露“步骤”
    public void LaunchGame()
    {
        save.Load();
        audio.Init();
        audio.PlayBGM("main");
        ui.ShowLoading();
        scene.LoadMainScene();
        ui.HideLoading();
    }

    public void QuitGame()
    {
        audio.PlayBGM("exit");
        save.Save();
        Application.Quit();
    }
}
```

### 客户端（只认识 Facade）

```
public class BootEntry : MonoBehaviour
{
    void Start()
    {
        GameFacade.Instance.LaunchGame();   // 一行搞定，不用管内部顺序
    }
}
```

**收益**：`BootEntry` 现在只依赖一个 `GameFacade`，那 5 个子系统它一个都不用认识。存档系统换了实现？只改 `GameFacade` 内部，`BootEntry` 一行不动。

---

## 典型使用场景

- **游戏启动 / 引导流程**（Bootstrap）
- **关卡切换、场景过渡、胜负结算**
- **接入复杂第三方 SDK**（网络、支付、广告）——用 Facade 把 SDK 隔离在一层后面，核心代码不直接依赖它
- **存档/读档**：`SaveFacade.Save()` 内部协调序列化、加密、云同步、UI 提示
- **社交分享 / 邀请 / 排行榜**：一个 `SocialFacade` 屏蔽不同平台 SDK 差异

判断标准：**当你发现某个上层脚本在连续调用 3 个以上子系统的 API、且顺序有讲究时，就该考虑 Facade 了**。

---

## Facade vs Mediator（重点区分）

这俩最容易混，你上一轮刚学过中介者：

|维度|Facade 外观|Mediator 中介者|
|---|---|---|
|方向|**单向**：Client → Facade → Subsystem|**多向**：Colleague ↔ Mediator ↔ Colleague|
|子系统是否知道对方|**不需要知道**​|通过 Mediator 间接知道|
|子系统是否知道 Facade|**不知道**（Facade 是被动被调用）|Colleague **主动持有**​ Mediator 引用|
|目的|简化调用、降低耦合|消除网状依赖、集中协调|
|谁主动|Client 主动调 Facade|Colleague 主动通知 Mediator|

一句判断口诀：**“只是想让外部用起来简单”→ Facade；“内部对象互相都要说话”→ Mediator。**

上面的 `GameFacade` 例子里，`SaveSystem` 并不知道 `AudioSystem` 存在——它们各自独立，只是被 Facade 按顺序叫了一遍。这就是 Facade。

如果是战斗系统里“玩家受击 → UI 掉血 → 音效播放 → 成就检测 → 存档更新”这种连锁反应，每个环节都可能需要感知其他环节——那才是 Mediator 的领地。

---

## ⚠️ 三个高频坑

### 坑 1：Facade 变上帝类

这是**最常见的翻车点**。有人把 Facade 当成“高级 GameManager”，把所有业务逻辑全塞进去：

```
public class GameFacade
{
    public void LaunchGame()
    {
        // ❌ 开始写具体逻辑
        if (save.HasData)
        {
            var data = save.Load();
            audio.PlayBGM(data.BgmName);       // 业务判断混进来了
            if (data.Level > 10)
                ui.ShowAdvancedTip();          // 越写越多，3000 行
        }
    }
}
```

**判断标准**：如果 Facade 里出现了“如何计算伤害”“如何判断解锁”“如何排序列表”这种**具体规则**，说明走偏了——把这些逻辑驱逐回子系统，Facade 只保留“调 A、再调 B、再调 C”这种**纯编排**​ 。

### 坑 2：不允许绕过 Facade 直接调子系统

Facade **不禁止**​ Client 直接访问子系统——它是“提供便捷入口”，不是“强制通道” 。需要精细控制时，Client 完全可以跳过 Facade 直接调 `audio.PlayBGM(...)`。硬把所有子系统都设为 private 反而是过度封装。

### 坑 3：一个子系统一个 Facade

有人给每个模块都配一个 Facade，结果反而多了层无意义的包装。**Facade 应该按“业务场景”划分**（如 `GameFlowFacade`、`BattleFacade`、`SocialFacade`），而不是按“技术模块”划分（`AudioFacade`、`SaveFacade` 这种就有点多余）。

---

## 和你前面知识的串联

到这里你的 C# 面向对象 + 设计模式武器库基本齐了：

```
namespace MyGame.Core                      // 抽屉
{
    public interface ISubSystem            // 能力契约
    { void Init(); }

    public abstract class SubSystemBase    // ★ 抽象基类：共享骨架
        : MonoBehaviour, ISubSystem
    {
        protected bool initialized;        // protected：子类可见
        public virtual void Init()         // virtual：可选改写
            => initialized = true;
    }

    public class SaveSystem    : SubSystemBase { public override void Init() { base.Init(); /* 读档 */ } }
    public class AudioSystem   : SubSystemBase { public override void Init() { base.Init(); /* 音频 */ } }
    public class UISystem      : SubSystemBase { public override void Init() { base.Init(); /* UI */ } }

    public class GameFacade : MonoBehaviour // ★ 外观：统一入口，只做编排
    {
        [SerializeField] SaveSystem  save;
        [SerializeField] AudioSystem audio;
        [SerializeField] UISystem    ui;

        public void LaunchGame()            // 对外简化接口
        {
            foreach (var sys in new ISubSystem[] { save, audio, ui })
                sys.Init();                 // foreach + 多态
        }

        public T GetSystem<T>() where T : ISubSystem  // 泛型：允许绕过
            => /* 查找子系统 */;
    }
}
```

- `namespace` 管“放哪”
- `interface` / `abstract` 定义子系统契约
- `virtual` / `override` 让各子系统有自己的初始化逻辑
- `protected` 让基类状态对子类可见
- `foreach` + 多态批量调度
- 泛型允许调用方在需要时绕过 Facade 直接拿子系统
- **Facade 把这一切包成一个简单入口给上层**

---

## 一句话记住

> **Facade 不是 C# 关键字，是一个“前台”设计模式：给复杂子系统装一个简化窗口，客户端只跟前台打交道，里面怎么运转它不用管。它只做编排，不写业务——一旦开始写业务，它就退化成上帝类了。**

想继续深挖，可以挑一个方向：**用 ScriptableObject 做配置驱动的 Facade**（把流程步骤数据化）、**Facade + 依赖注入**（Unity 里用 Zenject/VContainer 自动装配子系统）、**外观模式在接入第三方 SDK 时的隔离实践**、或者**Facade 和 C# 的 `partial class` 组合使用**——都是进阶 Unity 架构绕不过去的点。