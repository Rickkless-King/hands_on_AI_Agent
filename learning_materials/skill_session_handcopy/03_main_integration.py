"""手敲片段 3：完整的 main() 替换参考。

先完成01与02，再把这个main函数抄入原文件，替换旧main。
原来的 call_llm / run_tool / log / show_trace / TOOLS 等继续使用。
不要把三个片段文件逐个运行；它们是供手敲的接入材料。
"""


def main():
    messages = [make_system_message()]

    # 主动选择恢复，避免你以为是新对话，实际却带着上次上下文。
    if SESSION_FILE.exists():
        choice = input("发现上次会话。输入 y 恢复，其他输入开始新会话：").strip().lower()
        if choice == "y":
            restored = load_session()
            if restored is None:
                # 读坏文件时停止，避免下一次自动保存覆盖待排查的文件。
                return
            messages = restored
            print("已恢复", len(messages), "条消息（包含系统和工具消息）。")
        else:
            print("新会话下一次保存时会替换旧会话；这是单会话学习版。")

    print("输入 /save 保存，/load 恢复，trace 查看本次运行日志，quit 保存并退出。")

    while True:
        user_input = input("用户输入：").strip()
        if not user_input:
            continue  # 空输入不调用模型。

        command = user_input.lower()
        if command == "trace":
            show_trace()
            continue
        if command == "/save":
            if save_session(messages):
                print("会话已保存。")
            continue
        if command == "/load":
            restored = load_session()
            if restored is not None:
                messages = restored  # 替换整个历史，而不是append重复历史。
                print("会话已恢复。")
            continue
        if command in ("quit", "q", "exit"):
            if save_session(messages):
                print("已保存，再见。")
                break
            # 保存失败留在程序里，方便重试。
            continue

        # 记录本轮前的长度。失败时删掉未完成回合，防止保存半截工具链。
        # 这里安全是因为本轮只追加消息，没有修改旧消息的内容。
        round_start = len(messages)
        try:
            log("user_input", user_input)
            messages.append({"role": "user", "content": user_input})
            msg = call_llm(messages, tools=TOOLS)

            while msg.get("tool_calls"):
                tool_calls = msg["tool_calls"]
                # 保留模型消息的附加字段，例如返回的reasoning_content。
                # role=assistant和tool_calls中的调用ID需要与后面的tool结果配对。
                messages.append(msg)

                for call in tool_calls:
                    name = call["function"]["name"]
                    args = json.loads(call["function"]["arguments"])
                    log("tool_call", f"调用{name}，参数{args}")
                    result = run_tool(name, args)
                    log("tool_result", result)
                    print(f"[工具调用] {name}")
                    messages.append({
                        "role": "tool",
                        "tool_call_id": call["id"],
                        "content": result,
                    })

                msg = call_llm(messages, tools=TOOLS)

            reply = msg.get("content") or ""
            messages.append(msg)
            log("final_answer", reply)
            print("大模型的回答：", reply)
        except (Exception, KeyboardInterrupt) as error:
            # 学习版在回合边界统一处理失败；不是自动重试机制。
            # Ctrl+C中断本轮后也会返回输入位置。
            del messages[round_start:]
            print("本轮未完成，已撤回本轮消息。错误类型：", type(error).__name__)
            continue

        # 自动保存放在工具循环全部结束、最终回答已加入messages之后。
        if save_session(messages):
            print("[会话已自动保存]")


# 原文件末尾保留一次即可，不要重复添加。
if __name__ == "__main__":
    main()
