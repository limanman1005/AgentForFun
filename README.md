# AgentForFun

一些好玩的 Agent 🤖

## 研究写作多 Agent 系统

基于 [crewAI](https://www.crewai.com/) 框架构建的多 Agent 协作系统，能够自动完成**研究 → 写作 → 编辑**的完整内容创作流程。

### 系统架构

```
用户输入主题
     │
     ▼
┌─────────────────┐
│  研究分析师 Agent │  → 深入研究主题，收集关键信息
└────────┬────────┘
         │ 研究报告
         ▼
┌─────────────────┐
│ 内容创作者 Agent │  → 基于研究撰写高质量文章
└────────┬────────┘
         │ 初稿文章
         ▼
┌─────────────────┐
│    编辑 Agent    │  → 审查、优化，输出最终版本
└────────┬────────┘
         │
         ▼
    最终文章（Markdown）
```

### 快速开始

#### 1. 安装依赖

```bash
pip install -r requirements.txt
```

#### 2. 配置 API Key

```bash
cp .env.example .env
# 编辑 .env 文件，填入您的 OPENAI_API_KEY
```

#### 3. 运行系统

```bash
# 基本用法
python main.py --topic "人工智能的发展现状"

# 指定输出文件
python main.py --topic "量子计算" --output quantum.md

# 使用更强大的模型
python main.py --topic "Web3 技术" --model gpt-4o

# 启用网络搜索（需要 SERPER_API_KEY）
python main.py --topic "最新 AI 新闻" --search
```

### 命令行参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--topic` | 研究和写作的主题（必填） | - |
| `--output` | 输出文件路径 | `output.md` |
| `--model` | 使用的 LLM 模型 | `gpt-4o-mini` |
| `--search` | 启用网络搜索 | 关闭 |

### 项目结构

```
AgentForFun/
├── main.py              # 命令行入口
├── requirements.txt     # 项目依赖
├── .env.example         # 环境变量示例
└── src/
    └── crew/
        ├── __init__.py
        ├── agents.py    # Agent 定义
        ├── tasks.py     # Task 定义
        ├── crew.py      # Crew 编排
        └── config/
            ├── agents.yaml  # Agent 配置
            └── tasks.yaml   # Task 配置
```

### 环境变量

| 变量名 | 说明 | 是否必填 |
|--------|------|----------|
| `OPENAI_API_KEY` | OpenAI API 密钥 | ✅ 必填 |
| `OPENAI_MODEL_NAME` | 默认使用的模型 | ❌ 可选 |
| `SERPER_API_KEY` | Serper 搜索 API 密钥 | ❌ 可选（启用网络搜索时需要） |
