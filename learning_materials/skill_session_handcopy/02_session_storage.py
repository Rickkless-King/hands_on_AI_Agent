"""手敲片段 2：保存和恢复一个会话。

抄到 main() 前面。使用原程序已有的 json 和 PROJECT_DIR。
保存的是 messages，而不是 API Key、Python 全部变量或模型的 KV Cache。
"""

# 第一版只管理一个文件，不引入会话列表、数据库和复杂命名。
SESSION_DIR = PROJECT_DIR / "sessions"
SESSION_FILE = SESSION_DIR / "current.json"


def save_session(messages):
    # 一个完整回合结束后调用本函数。
    # 工具循环中途不要保存：assistant 发起的工具调用可能还没有全部结果。
    try:
        # exist_ok=True 表示文件夹已有时不报错。
        SESSION_DIR.mkdir(exist_ok=True)
        text = json.dumps(messages, ensure_ascii=False, indent=2)

        # 先写临时文件，再替换正式文件；减少写到一半留下损坏JSON的机会。
        # 这是单进程学习版，不支持两个程序同时写同一个会话。
        temporary_file = SESSION_DIR / "current.tmp"
        temporary_file.write_text(text, encoding="utf-8")
        temporary_file.replace(SESSION_FILE)
    except (OSError, TypeError, ValueError):
        print("会话保存失败，请检查目录权限或消息格式。")
        return False
    return True


def load_session():
    # None 表示没有恢复成功；不自动覆盖磁盘上的旧文件。
    if not SESSION_FILE.exists():
        print("没有找到已保存的会话。")
        return None

    try:
        text = SESSION_FILE.read_text(encoding="utf-8")
        messages = json.loads(text)
    except (OSError, UnicodeError, json.JSONDecodeError):
        print("会话读取失败：文件无法读取或JSON格式已损坏；原文件保留。")
        return None

    # 这是基础格式检查，不是完整的聊天协议校验器。
    # 当前只恢复本程序保存的完整回合，不拿任意外部JSON当会话。
    if not isinstance(messages, list) or not messages:
        print("会话必须是非空的消息列表。")
        return None
    for message in messages:
        if not isinstance(message, dict):
            print("每条消息都必须是字典。")
            return None
        if message.get("role") not in ("system", "user", "assistant", "tool"):
            print("消息角色无效。")
            return None
        if "content" not in message:
            print("消息缺少content字段。")
            return None

    if messages[0].get("role") != "system":
        print("第一条消息应当是system消息。")
        return None

    # 系统消息单独存在表示新会话；否则必须以最终assistant回答结束。
    last = messages[-1]
    if len(messages) > 1 and (
        last.get("role") != "assistant" or last.get("tool_calls")
    ):
        print("这份会话没有停在完整回答之后，暂不恢复。")
        return None

    return messages
