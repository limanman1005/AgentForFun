"""
Task 定义模块

定义研究、写作和编辑三个 Task。
"""
from crewai import Agent, Task


def create_research_task(agent: Agent, topic: str) -> Task:
    """创建研究任务。

    Args:
        agent: 执行该任务的 Agent。
        topic: 研究主题。

    Returns:
        配置好的研究任务。
    """
    return Task(
        description=(
            f"对【{topic}】进行深入研究。收集并整理以下方面的信息：\n"
            "1. 背景介绍和基本概念\n"
            "2. 最新发展趋势和重要进展\n"
            "3. 主要挑战和机遇\n"
            "4. 典型案例或实际应用\n"
            "5. 未来展望\n\n"
            "请确保信息的准确性和全面性，为后续的写作提供充分的素材。"
        ),
        expected_output=(
            f"一份结构清晰的研究报告，包含关于【{topic}】的背景、"
            "趋势、挑战、案例和展望等方面的详细信息，字数不少于 500 字。"
        ),
        agent=agent,
    )


def create_write_task(agent: Agent, topic: str) -> Task:
    """创建写作任务。

    Args:
        agent: 执行该任务的 Agent。
        topic: 文章主题。

    Returns:
        配置好的写作任务。
    """
    return Task(
        description=(
            f"基于研究分析师提供的研究报告，撰写一篇关于【{topic}】的\n"
            "高质量文章。文章需要：\n"
            "1. 有吸引人的标题和引言\n"
            "2. 内容结构清晰，逻辑连贯\n"
            "3. 语言生动，易于理解\n"
            "4. 包含具体的例子和数据支撑\n"
            "5. 有有力的结论和总结\n\n"
            "目标读者为对该主题感兴趣的普通大众。"
        ),
        expected_output=(
            "一篇完整的文章，包含标题、引言、正文（多个小节）和结论，"
            "总字数不少于 800 字，使用 Markdown 格式。"
        ),
        agent=agent,
    )


def create_edit_task(agent: Agent, topic: str, output_file: str = "output.md") -> Task:
    """创建编辑任务。

    Args:
        agent: 执行该任务的 Agent。
        topic: 文章主题。
        output_file: 输出文件路径。

    Returns:
        配置好的编辑任务。
    """
    return Task(
        description=(
            f"仔细审查内容创作者撰写的关于【{topic}】的文章，进行以下工作：\n"
            "1. 检查并纠正事实错误\n"
            "2. 改善文章结构和逻辑流程\n"
            "3. 优化语言表达，提升可读性\n"
            "4. 确保标题和各节标题吸引人\n"
            "5. 添加必要的过渡句，使文章更流畅\n\n"
            "输出最终版本的文章，保持 Markdown 格式。"
        ),
        expected_output=(
            "经过专业编辑的最终版文章，内容准确、结构清晰、语言流畅，"
            "达到出版级别的质量标准，使用 Markdown 格式。"
        ),
        agent=agent,
        output_file=output_file,
    )
