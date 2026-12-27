# Textbook Drill

一个面向 Codex 的项目级学习 skill：先圈定教材与考试范围，再按“一次一题、你写我改”的节奏带练；课堂笔记优先，逐字纠正定义与符号，并把进度、错题和口径差异保存到本地文件。

## 核心能力

- **一次一题**：每轮只出一道题，等用户作答后再讲评和继续。
- **课堂口径优先**：课堂笔记 > 教材 > 通用写法。
- **先追问再讲解**：错题先定位、搭桥，两轮后仍卡住才给完整答案。
- **符号逐字核对**：下标、希腊字母、量词顺序、条件、定义域与证明格式均纳入检查。
- **本地学习记录**：自动组织范围进度、默写卷、错题本和教材/课堂口径对照表。
- **数学分析专用清单**：覆盖 ε-N、ε-δ、定理条件、确界、一致连续、中值定理等高频扣分点。

## 安装到 Codex 项目

在目标项目根目录运行：

```powershell
New-Item -ItemType Directory -Force .agents/skills
if (Test-Path .agents/skills/textbook-drill) { throw "目标目录已存在" }
git clone https://github.com/code-lenovo-2027/textbook-drill.git .agents/skills/textbook-drill
```

重启或刷新 Codex 会话后，项目技能列表应出现 `textbook-drill`。

## 使用示例

```text
使用 $textbook-drill 带我复习数学分析第 1 章。
教材是华东师大版《数学分析》上册第六版，以我的课堂笔记符号为准。
一次一题，我先写，你再改，课本题完成后才拓展综合题。
```

也可以先初始化学习目录：

```powershell
python scripts/init_workspace.py 数学分析 --dir 带练
```

生成结构：

```text
带练/数学分析/
  00-范围与进度.md
  01-默写卷/
    模板-默写卷.md
  02-错题本.md
  03-口径对照.md
```

## 仓库结构

```text
SKILL.md
assets/                           初始学习记录模板
references/question-design.md    出题规则与难度分级
references/correction-protocol.md 错因分类与追问协议
references/math-analysis-checklist.md  数学分析口径清单
references/workspace-layout.md   本地记录格式
scripts/init_workspace.py        初始化课程带练目录
```

## 注意

这个 skill 用来组织练习、纠错和记录，不替代教材、教师要求或课堂笔记。不会凭空补写遗漏的定理条件；不确定的出处会标记为待核对。
