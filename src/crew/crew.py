"""
Crew 编排模块

将 Agent 和 Task 组合成一个协作的 Crew，实现研究、写作、编辑的完整流程。
"""
import os

from crewai import Crew, LLM, Process

from .agents import create_content_writer, create_editor, create_research_analyst
from .tasks import create_edit_task, create_research_task, create_write_task


def build_crew(
    topic: str,
    output_file: str = "output.md",
    model: str = "gpt-4o-mini",
    use_search: bool = False,
) -> Crew:
    """构建研究写作 Crew。

    Args:
        topic: 研究和写作的主题。
        output_file: 最终文章的输出文件路径。
        model: 使用的 LLM 模型名称。
        use_search: 是否启用网络搜索（需要 SERPER_API_KEY 环境变量）。

    Returns:
        配置好的 Crew 实例。
    """
    llm = LLM(model=model)

    # 如果设置了 SERPER_API_KEY，自动启用搜索功能
    if os.getenv("SERPER_API_KEY"):
        use_search = True

    # 创建 Agents
    research_analyst = create_research_analyst(llm, use_search=use_search)
    content_writer = create_content_writer(llm)
    editor = create_editor(llm)

    # 创建 Tasks
    research_task = create_research_task(research_analyst, topic)
    write_task = create_write_task(content_writer, topic)
    edit_task = create_edit_task(editor, topic, output_file=output_file)

    # 组建 Crew（顺序执行流程）
    crew = Crew(
        agents=[research_analyst, content_writer, editor],
        tasks=[research_task, write_task, edit_task],
        process=Process.sequential,
        verbose=True,
    )

    return crew


def run_crew(
    topic: str,
    output_file: str = "output.md",
    model: str = "gpt-4o-mini",
    use_search: bool = False,
) -> str:
    """运行研究写作 Crew 并返回结果。

    Args:
        topic: 研究和写作的主题。
        output_file: 最终文章的输出文件路径。
        model: 使用的 LLM 模型名称。
        use_search: 是否启用网络搜索（需要 SERPER_API_KEY 环境变量）。

    Returns:
        最终编辑完成的文章内容。
    """
    crew = build_crew(topic, output_file=output_file, model=model, use_search=use_search)
    result = crew.kickoff()
    return str(result)
