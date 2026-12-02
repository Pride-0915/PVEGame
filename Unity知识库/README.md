# Unity 脚本 → Obsidian 学习网络 · 起步包

> 目标：不是把代码搬进 Obsidian，而是长出一张「知识点 ↔ 脚本 ↔ 执行顺序」的网，用来学习和复习。
> 代码唯一来源永远是 VS Code 里的 Unity 项目；这里只放讲解、指针和关联。

## 一、放哪里（第一个要做的决定）

假设你的 Unity 项目在 `D:\MyGame\`：

```
D:\MyGame\
├── Assets\Scripts\        ← VS Code 维护，不动
└── Knowledge\             ← 把本起步包整个拷到这里，Obsidian 打开这个文件夹当 Vault
```

把本包内容复制进 `D:\MyGame\Knowledge\` 后，Obsidian 里选「打开文件夹作为仓库 / Open folder as vault」，选中 `Knowledge`。

为什么不放项目根目录：Unity 的 `Library/`、`Temp/`、`*.meta` 会混进文件列表；Vault 限定在 `Knowledge/` 最干净，同时还能跟项目进同一个 Git 仓库。

## 二、照着做（第一次，约 20 分钟）

1. 装 Obsidian，打开 `Knowledge` 作为 Vault。
2. 设置 → 核心插件，打开：**模板、每日笔记、反向链接、关系图谱、标签**。
3. 设置 → 模板，模板文件夹填 `99_Templates`。
4. 设置 → 第三方插件 → 关闭安全模式 → 安装并启用 **Dataview**（只装这一个就够）。
5. 先别批量导入。手动拿 2~3 个脚本试水：
   - 用模板新建 `10_Scripts/脚本 · PlayerController.md`，`code_path` 填 `../Assets/Scripts/Player/PlayerController.cs`
   - 用模板新建 `20_Concepts/概念 · Unity 生命周期执行顺序.md`
   - 用模板新建 `30_Flows/流程 · 一次攻击从按键到扣血.md`
6. 三篇里都写上 `[[ ]]` 链接（见「示例」文件夹），打开右侧「反向链接」面板，看它们互相认出来；再打开「关系图谱 → 局部图谱」，看到第一簇节点。
7. 跑通之后，再批量生成骨架：
   ```
   python scan_scripts.py --project "D:\MyGame" --vault "D:\MyGame\Knowledge"
   ```
   脚本只生成骨架和候选链接，**不覆盖**已有笔记，讲解留给你自己写。
8. 也可以把这个文件夹交给 VS Code 里的 AI（Codex / Claude Code / 其他能读写本地文件的 Agent），让它按 `AGENTS.md` 的规则生成与补链。两个软件打开同一个文件夹，本质就是同一堆 `.md` 文件。

## 三、三类笔记，三种职责

| 类型 | 放哪 | 一篇讲什么 | 关键字段 |
|---|---|---|---|
| 脚本笔记 | `10_Scripts/` | 一个 `.cs` 类：职责、生命周期落点、调用谁、被谁调用 | `code_path`、`class`、`scene` |
| 概念笔记 | `20_Concepts/` | 一个知识点，用自己的话讲清楚 + 最小例子 | `concept`、`aliases` |
| 执行链笔记 | `30_Flows/` | 一条调用链按**执行顺序**串起来，含 mermaid 流程图 | `flow`、`entry`、`status` |

`50_MOC/` 放导航页（战斗系统 MOC、存档系统 MOC…），`40_Design/` 放策划案/数值表/素材索引，`90_Logs/` 放每日与里程碑记录。

## 四、四种关联分别靠什么实现

| 想连起来的东西 | 机制 |
|---|---|
| 脚本 ↔ 脚本 | `[[脚本 · X]]` 双链；**只写一次**，目标笔记的反向链接面板自动出现「被谁调用」 |
| 脚本 ↔ 概念 | 概念笔记里不列清单，靠反链自动汇总；标签 `#机制/状态机` 做横向归类 |
| 脚本 ↔ 设计文档 / 素材 | YAML 属性：`design_doc:`、`asset:`、`scene:`、`code_path:` |
| 脚本 ↔ 时间 / 进度 | YAML 的 `created` / `modified` / `milestone` + `90_Logs/` 日志 + Dataview 汇总 |

## 五、Dataview：让网络自己汇报

在 `50_MOC/脚本总览.md` 里粘贴：

````markdown
```dataview
TABLE code_path AS "代码位置", milestone AS "里程碑", status AS "状态"
FROM "10_Scripts"
SORT file.mtime DESC
```
````

在 `50_MOC/孤岛检查.md` 里粘贴（每周看一次，没人链的笔记就是还没织进网）：

````markdown
```dataview
TABLE file.mtime AS "最后修改"
FROM "10_Scripts" OR "20_Concepts" OR "30_Flows"
WHERE length(file.inlinks) = 0
SORT file.mtime DESC
```
````

## 六、三条纪律（比插件重要）

1. **不复制整段代码进笔记**。只记方法名、职责、路径；要看实现回 VS Code 按文件名跳。两边各存一份必然不同步。
2. **概念笔记必须自己转述**。写不出来说明还没懂，正是要学的地方；AI 生成骨架可以，讲解别让 AI 代写。
3. **别为了连线而连线**。一句话里每个名词都加 `[[ ]]` 只会制造噪音；只链会反复出现、值得单独开一篇的东西。

## 七、文件清单

- `AGENTS.md` — 给 AI Agent 的长期工作规范（放在 Vault 根目录）
- `99_Templates/` — 脚本 / 概念 / 执行链三个模板（Obsidian 核心「模板」插件可直接用）
- `示例/` — 三类笔记各一篇真实示例，含 mermaid 执行顺序图
- `scan_scripts.py` — 扫描 Unity `.cs` 批量生成笔记骨架，不覆盖已有内容
- 其余空文件夹 — 直接当 Vault 的目录结构用
