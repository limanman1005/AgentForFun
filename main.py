"""
主入口模块

提供命令行接口来运行研究写作多 Agent 系统。
"""
import argparse
import os
import sys

from dotenv import load_dotenv

# 加载 .env 文件中的环境变量
load_dotenv()


def main() -> None:
    """命令行入口函数。"""
    parser = argparse.ArgumentParser(
        description="AgentForFun - 基于 crewAI 的研究写作多 Agent 系统",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python main.py --topic "人工智能的发展现状"
  python main.py --topic "量子计算" --output quantum.md --model gpt-4o
  python main.py --topic "Web3 技术" --search
        """,
    )
    parser.add_argument(
        "--topic",
        type=str,
        required=True,
        help="研究和写作的主题",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="output.md",
        help="最终文章的输出文件路径（默认：output.md）",
    )
    parser.add_argument(
        "--model",
        type=str,
        default="gpt-4o-mini",
        help="使用的 LLM 模型（默认：gpt-4o-mini）",
    )
    parser.add_argument(
        "--search",
        action="store_true",
        help="启用网络搜索功能（需要设置 SERPER_API_KEY 环境变量）",
    )

    args = parser.parse_args()

    # 检查必要的环境变量
    if not os.getenv("OPENAI_API_KEY"):
        print("错误：请设置 OPENAI_API_KEY 环境变量", file=sys.stderr)
        print("提示：复制 .env.example 为 .env 并填入您的 API Key", file=sys.stderr)
        sys.exit(1)

    if args.search and not os.getenv("SERPER_API_KEY"):
        print("警告：未设置 SERPER_API_KEY，将禁用网络搜索功能", file=sys.stderr)

    print(f"\n🚀 启动 AgentForFun 多 Agent 系统")
    print(f"📝 研究主题：{args.topic}")
    print(f"🤖 使用模型：{args.model}")
    print(f"🔍 网络搜索：{'已启用' if args.search else '未启用'}")
    print(f"📄 输出文件：{args.output}\n")
    print("=" * 60)

    # 延迟导入以避免在环境变量检查前加载 crewai
    from src.crew.crew import run_crew

    result = run_crew(
        topic=args.topic,
        output_file=args.output,
        model=args.model,
        use_search=args.search,
    )

    print("\n" + "=" * 60)
    print(f"\n✅ 完成！文章已保存至：{args.output}")
    print("\n📖 文章预览：\n")
    print(result[:500] + "..." if len(result) > 500 else result)


if __name__ == "__main__":
    main()
