import os
import re
from pathlib import Path

from dotenv import load_dotenv

from src.llm_client import OpenAICompatibleClient
from src.tool.tools_dict import available_tools

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROMPT_PATH = PROJECT_ROOT / "src" / "prompts" / "agent_system_prompt.md"

load_dotenv(PROJECT_ROOT / ".env")

AGENT_SYSTEM_PROMPT = PROMPT_PATH.read_text(encoding="utf-8")
BASE_URL = "https://api.deepseek.com"
MODEL_ID = "deepseek-v4-pro"


def create_llm_client() -> OpenAICompatibleClient:
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    return OpenAICompatibleClient(
        model=MODEL_ID,
        api_key=api_key,
        base_url=BASE_URL,
    )


def truncate_extra_actions(llm_output: str) -> str:
    match = re.search(
        r"(Thought:.*?Action:.*?)(?=\n\s*(?:Thought:|Action:|Observation:)|\Z)",
        llm_output,
        re.DOTALL,
    )
    if not match:
        return llm_output
    return match.group(1).strip()


def parse_tool_action(action_str: str) -> tuple[str | None, dict[str, str]]:
    tool_match = re.search(r"(\w+)\(", action_str)
    args_match = re.search(r"\((.*)\)", action_str)
    if not tool_match or not args_match:
        return None, {}

    tool_name = tool_match.group(1)
    args_str = args_match.group(1)
    kwargs = dict(re.findall(r'(\w+)="([^"]*)"', args_str))
    return tool_name, kwargs


def run_agent(user_prompt: str, max_iterations: int = 5) -> dict:
    llm = create_llm_client()
    prompt_history = [f"用户请求: {user_prompt}"]
    steps = []

    for i in range(max_iterations):
        full_prompt = "\n".join(prompt_history)
        llm_output = llm.generate(full_prompt, system_prompt=AGENT_SYSTEM_PROMPT)
        truncated_output = truncate_extra_actions(llm_output)
        if truncated_output != llm_output.strip():
            llm_output = truncated_output

        prompt_history.append(llm_output)

        action_match = re.search(r"Action: (.*)", llm_output, re.DOTALL)
        if not action_match:
            observation = "错误: 未能解析到 Action 字段。请确保你的回复严格遵循 'Thought: ...Action: ...' 的格式。"
            prompt_history.append(f"Observation: {observation}")
            steps.append(
                {
                    "iteration": i + 1,
                    "llm_output": llm_output,
                    "observation": observation,
                }
            )
            continue

        action_str = action_match.group(1).strip()

        if action_str.startswith("Finish["):
            finish_match = re.match(r"Finish\[(.*)\]", action_str, re.DOTALL)
            final_answer = finish_match.group(1) if finish_match else action_str
            steps.append(
                {
                    "iteration": i + 1,
                    "llm_output": llm_output,
                    "final_answer": final_answer,
                }
            )
            return {
                "success": True,
                "answer": final_answer,
                "steps": steps,
            }

        tool_name, kwargs = parse_tool_action(action_str)
        if not tool_name:
            observation = f"错误: 无法解析工具调用 '{action_str}'"
        elif tool_name in available_tools:
            observation = available_tools[tool_name](**kwargs)
        else:
            observation = f"错误:未定义的工具 '{tool_name}'"

        prompt_history.append(f"Observation: {observation}")
        steps.append(
            {
                "iteration": i + 1,
                "llm_output": llm_output,
                "action": action_str,
                "observation": observation,
            }
        )

    return {
        "success": False,
        "answer": "达到最大循环次数，任务未完成。",
        "steps": steps,
    }
