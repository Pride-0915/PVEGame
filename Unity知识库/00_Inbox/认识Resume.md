---
status: 已归档
archived: 2026-12-08
concept: "[[概念 · Resume]]"
---

顺着你前面的学习路径，`Resume` 这个词在 Unity/C# 里最容易让人误会——**它不是一个固定的 API，而是一类“恢复”行为的统称**。不同系统“恢复”的方式完全不同，混着用就会踩坑。

---

## 一句话理解

**Resume = 把之前“暂停”的东西继续下去。**​ 但“暂停”的对象可以是游戏时间、音频、协程、动画、异步任务……每一种都有自己的恢复方式，没有一个叫 `Resume()` 的万能方法。

你在脚本里看到的 `void Resume()`，绝大多数是**开发者自己写的私有方法**，不是 Unity 内置的。

---

## 场景 1：游戏暂停/恢复（最常见的 Resume）

Unity 官方手册里给的 Pause/Resume 标准写法就是操作 `Time.timeScale`：

```
public class PauseMenu : MonoBehaviour
{
    public void Pause()
    {
        Time.timeScale = 0f;     // 冻结游戏时间
    }

    public void Resume()
    {
        Time.timeScale = 1f;     // 恢复正常速度
    }
}
```

### 关键理解：`timeScale` 到底冻结了什么

官方原话：**`Time.timeScale` 并不会减慢代码的执行速度**，而是通过 `Time.deltaTime` 和 `Time.fixedDeltaTime` 改变传给 `Update` 和 `FixedUpdate` 的时间步长。

也就是说：

- `Update` **还在每帧调用**，只是 `Time.deltaTime` 变成了 0
- 依赖 `Time.deltaTime` 的移动/计时/动画都会停
- **`Update` 里的代码仍在跑**，输入检测、UI 交互都正常

这就解释了一个常见疑惑：“为什么暂停后我的暂停菜单还能响应点击？”——因为 GUI 和不受 timeScale 影响的系统照常工作。

### 想让暂停菜单上的动画正常播？用 unscaledTime

```
// ❌ 暂停时停摆
float t = Time.time;
yield return new WaitForSeconds(0.3f);

// ✅ 暂停时仍能跑
float t = Time.unscaledTime;
yield return new WaitForSecondsRealtime(0.3f);
```

**经验法则**：暂停期间仍需工作的 UI 动画、倒计时、音效淡入淡出，全部改用 `unscaledDeltaTime` / `WaitForSecondsRealtime`。

---

## 场景 2：音频恢复用 `UnPause`，不叫 Resume

`AudioSource` 没有 `Resume()` 方法，恢复播放的 API 叫 **`UnPause()`**：

```
AudioSource bgm;

void PauseGame()
{
    bgm.Pause();        // 暂停，保留播放位置
}

void ResumeGame()
{
    bgm.UnPause();      // 从暂停处继续
}
```

### ⚠️ 三个关键坑

1. **`UnPause` 只对 `Pause` 过的内容有效**。如果 `AudioSource` 从没播过、或者已经 `Stop` 了，调 `UnPause` **什么都不会发生**——你必须先 `Play` 再 `Pause`，才能 `UnPause`
2. **`Stop()` 会重置播放位置到开头**，`Play()` 会从开头重播。想“停止后能从原位置恢复”，要么用 `Pause` 代替 `Stop`，要么手动记住 `AudioSource.time` 再恢复
3. `UnPause` 的效果类似 `Play`，但**不会为未暂停的 source 新建播放实例**——这点对 OneShot 型音效尤其重要

跨场景保留音乐播放位置的完整写法：

```
static float savedTime;
[SerializeField] AudioSource bgm;

void OnDestroy()
{
    savedTime = bgm.time;      // 场景卸载前存位置
}

void Start()
{
    bgm.time = savedTime % bgm.clip.length;
    bgm.Play();
}
```

---

## 场景 3：协程不是“Resume”，而是自动继续

协程没有 `Resume()` 方法。它的“恢复”是**由 Unity 在满足条件时自动继续执行**——你在代码里 `yield return` 交出控制权，Unity 到点后从**停住的那行**继续往下跑。

```
IEnumerator FadeOut()
{
    Debug.Log("开始淡出");
    yield return new WaitForSeconds(1f);     // 暂停 1 秒
    Debug.Log("1 秒后自动继续执行");           // ← 这就是“Resume”
    yield return new WaitForSecondsRealtime(1f);
    Debug.Log("又 1 秒，结束");
}
```

### 常见“恢复条件”对照表

|yield 语句|何时“恢复”执行|
|---|---|
|`yield return null`|下一帧 Update 后|
|`yield return new WaitForSeconds(t)`|t 秒后（**受 timeScale 影响**）|
|`yield return new WaitForSecondsRealtime(t)`|t 秒后（不受暂停影响）|
|`yield return new WaitForFixedUpdate()`|下一次 FixedUpdate 后|
|`yield return new WaitUntil(() => cond)`|条件为 true 时|
|`yield return StartCoroutine(other)`|嵌套协程跑完时|

> ⚠️ **最容易踩的坑**：`Time.timeScale = 0` 会让所有 `WaitForSeconds` 停止计时——**包括你暂停菜单自己用来做淡入动画的协程**。所以暂停菜单里的协程必须用 `WaitForSecondsRealtime`。

### 协程不能“手动 Resume”

- `StopCoroutine(handle)` 停掉后**无法从断点恢复**，只能重头 `StartCoroutine`
- 想“暂停再继续”某个协程，得自己写标志位：`yield return new WaitUntil(() => !paused);`
- `SetActive(false)` 会直接杀掉协程，再激活也不会继续

---

## 场景 4：异步/await 的“恢复”是自动的

C# 的 `async/await` 也没有 `Resume()`。`await` 遇到未完成的任务会把方法挂起，任务完成后**编译器生成的状态机自动接着跑后面代码**。

Unity 6 引入的 `Awaitable` 提供了一组“何时恢复”的静态方法：

```
async Awaitable DoSomethingAsync()
{
    Debug.Log("开始");
    await Awaitable.NextFrameAsync();           // 下一帧恢复
    Debug.Log("下一帧");
    await Awaitable.WaitForSecondsAsync(1f);    // 1 秒后恢复
    Debug.Log("1 秒后");
    await Awaitable.BackgroundThreadAsync();    // 切到后台线程继续
    // 这里不能碰 Unity API
    await Awaitable.MainThreadAsync();          // 切回主线程
    Debug.Log("回到主线程");
}
```

**核心约束**：一个 `Awaitable` 实例**只能 await 一次**，重复 await 会导致未定义行为。

---

## 场景 5：动画恢复用 `animator.speed`

Animator 没有 `Resume()`，“暂停/恢复”通常这么写：

```
void PauseAnim()  => animator.speed = 0f;
void ResumeAnim() => animator.speed = 1f;
```

注意：`Time.timeScale = 0` 时 Animator 默认也会停（除非勾选 `Update Mode = Unscaled Time`）。

---

## 一个完整的 Pause/Resume 系统应该做什么

只改 `Time.timeScale` 是不够的——**恢复时要同步处理的系统至少包括**：

```
public class GamePauseController : MonoBehaviour
{
    [SerializeField] AudioSource bgm;
    [SerializeField] Animator uiAnimator;
    [SerializeField] GameObject pausePanel;

    bool isPaused;

    public void Pause()
    {
        if (isPaused) return;
        isPaused = true;

        Time.timeScale = 0f;              // 1. 冻结游戏时间
        bgm.Pause();                      // 2. 暂停 BGM
        uiAnimator.speed = 1f;            // 3. 保证 UI 动画用 unscaledTime 能播
        pausePanel.SetActive(true);       // 4. 弹出暂停面板
        Cursor.lockState = CursorLockMode.None;
    }

    public void Resume()
    {
        if (!isPaused) return;
        isPaused = false;

        pausePanel.SetActive(false);
        bgm.UnPause();                    // 恢复 BGM（注意：不是 Play）
        Time.timeScale = 1f;              // 最后恢复时间
        Cursor.lockState = CursorLockMode.Locked;
    }
}
```

**顺序细节**：先关面板、再 `UnPause` 音频、最后恢复 `timeScale`——避免时间一恢复就有 `Update` 逻辑引用到还没准备好的状态。

---

## 和前几轮知识的串联

到这里你其实可以把 `Resume` 当成一个**设计模式练习**——它本身是个抽象概念，具体行为由各模块 override：

```
public abstract class PauseableBase : MonoBehaviour       // abstract 基类
{
    protected bool isPaused;                              // protected 状态

    public virtual void OnPause() { isPaused = true; }    // virtual 钩子
    public virtual void OnResume() { isPaused = false; }
}

public class BgmController : PauseableBase               // 音频用 Pause/UnPause
{
    [SerializeField] AudioSource source;
    public override void OnPause() { base.OnPause(); source.Pause(); }
    public override void OnResume() { base.OnResume(); source.UnPause(); }
}

public class EnemySpawner : PauseableBase                // 生成器用标志位
{
    public override void OnPause()
    {
        base.OnPause();
        // 协程里用 WaitUntil(() => !isPaused) 挂起
    }
}

// UIManager 用泛型 + 中介者统一调度所有可暂停对象
public void PauseAll<T>() where T : PauseableBase         // 泛型 + 约束
{
    foreach (var p in FindObjectsOfType<T>()) p.OnPause();
}
```

`abstract` 定义“能暂停/恢复”的契约，`virtual/override` 让各模块按自己的方式实现，`foreach` 批量操作，`泛型约束` 保证只处理 `PauseableBase` 的派生类——**这就是前面几轮所有知识点在一个真实需求里的合体**。

---

## 一句话记住

> **`Resume` 不是 API，是你自己写的恢复逻辑。**​ Unity 里真正的恢复动作是：`Time.timeScale = 1f`（游戏时间）、`AudioSource.UnPause()`（音频）、`yield` 后自动继续（协程）、`await` 后自动继续（异步）。**只改 timeScale 不算完整的 Resume**——音频、动画、UI、输入状态都要单独恢复。

想继续深挖，可以挑：**怎么让暂停菜单自身动画不受 timeScale 影响**（`Update Mode = Unscaled Time` 的三种用法）、**协程 vs async/await 在 Unity 6 里的取舍**、或者**用 ScriptableObject 做可配置的暂停策略**——都是实战里绕不过去的点。