"""
Agent 定义模块

定义研究分析师、内容创作者和编辑三个 Agent。
"""
from crewai import Agent, LLM
from crewai_tools import SerperDevTool


def create_research_analyst(llm: LLM, use_search: bool = False) -> Agent:
    """创建研究分析师 Agent。

    Args:
        llm: 使用的语言模型。
        use_search: 是否启用网络搜索工具（需要 SERPER_API_KEY）。

    Returns:
        配置好的研究分析师 Agent。
    """
    tools = [SerperDevTool()] if use_search else []
    return Agent(
        role="资深研究分析师",
        goal="深入研究并分析指定主题的最新信息，提供全面、准确的研究报告",
        backstory=(
            "你是一位经验丰富的研究分析师，擅长从多个角度挖掘信息，"
            "能够识别关键趋势和重要事实。你的分析严谨、客观，"
            "总能为团队提供高质量的研究素材。"
        ),
        tools=tools,
        llm=llm,
        verbose=True,
    )


def create_content_writer(llm: LLM) -> Agent:
    """创建内容创作者 Agent。

    Args:
        llm: 使用的语言模型。

    Returns:
        配置好的内容创作者 Agent。
    """
    return Agent(
        role="专业内容创作者",
        goal="基于研究资料撰写高质量、引人入胜的文章",
        backstory=(
            "你是一位才华横溢的内容创作者，擅长将复杂的信息转化为"
            "清晰易懂、生动有趣的文章。你的写作风格兼具专业性和可读性，"
            "能够吸引广泛的读者群体。"
        ),
        llm=llm,
        verbose=True,
    )


def create_editor(llm: LLM) -> Agent:
    """创建编辑 Agent。

    Args:
        llm: 使用的语言模型。

    Returns:
        配置好的编辑 Agent。
    """
    return Agent(
        role="资深编辑",
        goal="审查并完善文章，确保内容准确、逻辑清晰、表达流畅",
        backstory=(
            "你是一位资深编辑，拥有多年的出版经验。你对文章质量有极高的"
            "要求，能够发现并修正逻辑漏洞、语言问题和事实错误。"
            "你的目标是让每篇文章都达到出版级别的水准。"
        ),
        llm=llm,
        verbose=True,
    )
