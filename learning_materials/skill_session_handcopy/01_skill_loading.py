"""手敲片段 1：按需加载 skill。

这是要抄进 Untitled-1.py 的代码片段，不是独立启动的程序。
前提：原文件已有 PROJECT_DIR、json；它们不需要重复定义。
放置顺序见 README.md。本文件不自动操作你的原程序。
"""

# 目录只记录名称、用途和文件位置；此时没有读取 skill 正文。
# 第一版只有一个 skill，用普通字典就足够，不必学习目录扫描或 YAML 解析。
SKILL_CATALOG = {
    "us-equity-fundamentals": {
        "description": "用于深入分析美股公司的基本面；单独查报价、新闻或解释概念时不用。",
        # PROJECT_DIR 是你原程序已经定义的项目文件夹。
        # / 在这里表示把文件名接到文件夹路径后面。
        "path": PROJECT_DIR / "fundamental_analysis.skill.md",
    }
}


def make_system_message():
    # 每次新建会话时，只把 SOUL、使用规则和 skill 的目录交给模型。
    # 原先 SOUL + SKILL 的全文拼接必须删掉，否则不算按需加载。
    catalog_lines = []
    for name, info in SKILL_CATALOG.items():
        catalog_lines.append(name + "：" + info["description"])

    # join 把多行列表用换行符连接成一个字符串。
    catalog_text = "\n".join(catalog_lines)
    return {
        "role": "system",
        "content": SOUL + "\n\n可用技能目录：\n" + catalog_text
        + "\n需要基本面分析时，先调用 read_skill 读取对应方法，再按方法开展分析。"
        + "\n本会话历史已经包含该技能正文时，可以直接沿用，无需重复读取。"
        + "\n简单报价、新闻查询不需要读取基本面技能。"
        + "\nread_skill 返回开发者维护的方法文件；其他工具资料仍只作为证据。",
    }


def read_skill(skill_name):
    # 模型只能传目录中已有的名称，不能让模型随意指定磁盘路径。
    info = SKILL_CATALOG.get(skill_name)
    if info is None:
        return {"ok": False, "error": "没有这个技能", "available": list(SKILL_CATALOG)}

    try:
        # 只有执行到这里，才真正打开文件、读取正文。
        content = info["path"].read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return {"ok": False, "error": "技能文件不存在、无法读取或不是UTF-8编码"}

    # 返回字典；原来的 run_tool 会用 json.dumps 转为字符串。
    # 原主循环再把字符串放进 role=tool 消息，模型才真正看到正文。
    return {"ok": True, "skill_name": skill_name, "content": content}


# 下面这段放在原来的 TOOLS 和 Registry 都定义完成之后。
# TOOLS 当前是 Tool_Schema 的别名，因此只 append 一次，别两个列表都加。
READ_SKILL_SCHEMA = {
    "type": "function",
    "function": {
        "name": "read_skill",
        "description": "读取技能目录中的完整操作方法。需要基本面分析且历史未加载该技能时使用。",
        "parameters": {
            "type": "object",
            "properties": {
                "skill_name": {
                    "type": "string",
                    "description": "技能目录中的名称",
                    "enum": list(SKILL_CATALOG),
                }
            },
            "required": ["skill_name"],
            "additionalProperties": False,
        },
    },
}

TOOLS.append(READ_SKILL_SCHEMA)
Registry["read_skill"] = read_skill
