---
status: 已归档
archived: 2026-12-08
concept: "[[概念 · Panel]]"
---

在 Unity 语境下，“Panel”通常指 **UI 面板**——一个用来承载、分组和管理界面元素的容器。它是你搭 UI 时最先会拖出来的东西之一。

---

## 一句话理解

**Panel = 界面的“抽屉 / 分组框”。**​ 它自己通常不显示内容，作用是把一组 UI 元素打包在一起，方便整体移动、隐藏、排序、做适配。

---

## Unity 里的两种“Panel”

新手最容易混淆的地方——**名字都叫 Panel，但实际是两种东西**：

### 1. 老版 UI（UnityEngine.UI）里的 Panel

菜单栏 `GameObject → UI → Panel` 创建，本质是**一个挂了 `Image` 组件的空 RectTransform**，默认带个半透明背景。

```
Panel (GameObject)
├── RectTransform        ← 一定会有，控制位置和大小
├── CanvasRenderer       ← 渲染用
└── Image                ← 默认挂着，可以删掉
```

如果你只想要“纯容器”不想要背景，把 `Image` 组件删了就行，它就是个透明盒子。

### 2. UI Toolkit 里的 Panel

新版 UI 体系（UIElements / UI Toolkit）里的 `PanelSettings` + `UIDocument`，是另一套基于 UXML/USS 的面板系统，思路更接近 Web 前端。

**新手阶段先专注第一种**，UI Toolkit 留到后面再接触。

---

## Panel 的核心作用

### 作用 1：分组管理

把逻辑上属于一块的 UI 塞进同一个 Panel：

```
Canvas
├── MainMenuPanel        ← 主菜单
│   ├── StartButton
│   ├── OptionButton
│   └── QuitButton
├── HUDPanel             ← 战斗 HUD
│   ├── HpBar
│   ├── ScoreText
│   └── Minimap
└── DialogPanel          ← 弹窗
    ├── ContentText
    └── ConfirmButton
```

想切场景状态？`MainMenuPanel.SetActive(false)` 一整块全消失，不用一个个关。

### 作用 2：整体变换

移动 Panel，里面所有元素跟着动——做滑入滑出动画、缩放过渡时特别方便：

```
// 面板从右侧滑入
mainMenuPanel.GetComponent<RectTransform>()
    .DOAnchorPosX(0, 0.3f);     // 配合 DOTween
```

### 作用 3：配合布局组件自动排列

Panel 挂上 `Horizontal Layout Group` / `Vertical Layout Group` / `Grid Layout Group`，子元素会自动排列——做背包格子、设置项列表、技能栏时省大量手动定位工作：

```
SkillBarPanel (Horizontal Layout Group)
├── SkillSlot1
├── SkillSlot2
├── SkillSlot3
└── SkillSlot4        ← 加一个自动排好，不用手动调坐标
```

### 作用 4：遮挡与层级

Panel 上的 `Image` 可以当背景板，挡住后面 UI 的点击——弹窗常用这招：

```
// 打开设置面板时，加个全屏半透明 Image 挡住背景
public void OpenOptions()
{
    optionsPanel.SetActive(true);
    blurBackground.SetActive(true);    // 半透明遮罩
}
```

### 作用 5：Canvas 内的排序

同一 Canvas 下，Hierarchy 里**越靠下的 Panel 渲染越靠前**。调整顺序直接拖层级顺序，或者改 `Transform.GetSiblingIndex()`：

```
dialogPanel.transform.SetAsLastSibling();   // 置顶
```

---

## 常见用法：UI 管理器配合 Panel

结合你前面学的中介者 / 泛型思路，一个常见的 UI 管理写法：

```
public class UIManager : MonoBehaviour
{
    [SerializeField] GameObject mainMenuPanel;
    [SerializeField] GameObject hudPanel;
    [SerializeField] GameObject dialogPanel;

    Stack<GameObject> panelStack = new Stack<GameObject>();

    public void ShowPanel(GameObject panel)
    {
        panel.SetActive(true);
        panelStack.Push(panel);
    }

    public void HideTopPanel()
    {
        if (panelStack.Count > 0)
            panelStack.Pop().SetActive(false);
    }
}
```

弹窗一层层叠、返回时按栈弹出——这是移动端 UI 最常见的管理模式。

---

## Panel vs 相邻概念

|概念|是什么|什么时候用|
|---|---|---|
|**Panel**（带 Image）|有背景的容器|需要背景板、遮罩|
|**Panel**（删掉 Image）|纯透明容器|只做分组，不需要视觉|
|**空 GameObject + RectTransform**​|最轻量的容器|纯逻辑分组，连渲染都省|
|**Image**​|只有贴图，不做容器语义|显示一个图标 / 背景|
|**Canvas**​|整个 UI 的根节点|每个独立 UI 层一个|

> 💡 经验：**如果只是想把几个元素打包、不需要背景，直接用空 GameObject 加 RectTransform 更省**，别创建 Panel 再删 Image，绕一圈。

---

## ⚠️ 几个高频坑

### 坑 1：Panel 嵌套过深

```
Canvas → Panel → Panel → Panel → Panel → Button   ← 性能差
```

每多一层 RectTransform 就多一次布局计算。3 层以上就要警惕，能用一层解决的别套三层。

### 坑 2：忘了 Image 会拦截点击

Panel 默认挂的 `Image` 会吃掉射线。想让点击穿透到下层 UI？

- 方案 A：删掉 Image 组件
- 方案 B：Image 组件上把 `Raycast Target` 取消勾选

### 坑 3：锚点没设置导致分辨率适配翻车

Panel 的 `RectTransform` 锚点默认在正中。做全屏面板时记得把锚点拉到四角拉伸（`Alt + 点击拉伸预设`），否则不同分辨率下会错位。

### 坑 4：SetActive(false) 后拿不到引用

Panel 隐藏后，上面的脚本的 `Update` 就不再跑了。需要在隐藏时还工作的逻辑，别挂在 Panel 下面，提到常驻 Manager 上。

---

## 和你前面知识的串联

Panel 是容器，容器里放的东西才是重点——按钮、文本、图片、列表……这些元素之间的通信，正好可以用你前几轮学的机制：

- `Panel` 上的脚本用 **`virtual` / `override`**​ 定义不同面板的打开/关闭行为
- 面板之间通过 **中介者 / UIManager**​ 协调，避免互相 `GetComponent`
- 一组面板用 **`List<GameObject>` 或 `Dictionary<string, GameObject>`**​ 管理（泛型登场）
- 遍历面板里的元素用 **`foreach`**

一个典型面板脚本骨架：

```
public abstract class UIPanel : MonoBehaviour     // 抽象基类
{
    public virtual void OnOpen() { gameObject.SetActive(true); }
    public virtual void OnClose() { gameObject.SetActive(false); }
    protected virtual void OnDestroy() { }
}

public class MainMenuPanel : UIPanel              // 具体面板
{
    public override void OnOpen()
    {
        base.OnOpen();                            // 复用父类逻辑
        Debug.Log("主菜单打开");
    }
}
```

这就是前面 `abstract` + `virtual` + `override` 三件套在 UI 层的直接应用。

---

想继续的话可以挑一个方向深挖：**Canvas 的三种 Render Mode 怎么选**、**RectTransform 的锚点 / pivot / offset 彻底讲清**、**UI 自适应分辨率的实战方案**、或者**用 ScriptableObject 做 UI 配置表**——都是 Unity UI 绕不过去的点。