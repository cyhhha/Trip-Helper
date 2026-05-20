from src.agent_runner import run_agent


def main() -> None:
    user_prompt = input("请输入你的旅行请求: ").strip()
    if not user_prompt:
        user_prompt = "你好，请帮我查询一下今天北京的天气，然后根据天气推荐一个合适的旅游景点。"

    print(f"用户输入: {user_prompt}\n" + "=" * 40)
    result = run_agent(user_prompt)

    for step in result["steps"]:
        print(f"--- 循环 {step['iteration']} ---\n")
        print(f"模型输出:\n{step['llm_output']}\n")
        if "observation" in step:
            print(f"Observation: {step['observation']}\n" + "=" * 40)

    print(f"最终结果: {result['answer']}")


if __name__ == "__main__":
    main()
