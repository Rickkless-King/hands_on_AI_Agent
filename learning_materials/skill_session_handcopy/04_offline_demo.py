"""可独立运行的演示：不用API、不读取.env、不执行金融工具。

在本文件所在文件夹运行：python 04_offline_demo.py
本文件是验证教材的辅助脚本，不需要抄进Untitled-1.py。
runpy、临时目录这些部分暂时跳过，先观察终端输出即可。
"""

import json
import runpy
import tempfile
from pathlib import Path


MATERIAL_DIR = Path(__file__).resolve().parent


def demonstrate():
    # 临时目录模拟你的项目；退出后自动清理，不影响真实会话。
    with tempfile.TemporaryDirectory() as folder:
        project_dir = Path(folder)
        common = {"PROJECT_DIR": project_dir, "json": json}
        skill_code = runpy.run_path(
            str(MATERIAL_DIR / "01_skill_loading.py"),
            init_globals={**common, "SOUL": "你是学习助手。", "TOOLS": [], "Registry": {}},
        )
        session_code = runpy.run_path(
            str(MATERIAL_DIR / "02_session_storage.py"), init_globals=common,
        )

        system_message = skill_code["make_system_message"]()
        # 文件尚不存在，但目录构建成功，证明启动没有读取正文。
        print("1. 技能文件尚未创建，system仍能生成：只需名称和描述。")
        print(system_message["content"])
        missing = skill_code["read_skill"]("us-equity-fundamentals")
        assert missing["ok"] is False
        unknown = skill_code["read_skill"]("unknown")
        assert unknown["ok"] is False

        skill_file = project_dir / "fundamental_analysis.skill.md"
        skill_file.write_text("教学正文：先核验来源，再比较期间，最后给结论。", encoding="utf-8")
        loaded = skill_code["read_skill"]("us-equity-fundamentals")
        assert loaded["ok"] is True
        assert "教学正文" not in system_message["content"]
        print("\n2. 模拟模型选择read_skill，读取成功：", loaded["content"])

        # 这里手工构造模型消息，只演示协议；并未测试真实模型的工具选择。
        messages = [
            system_message,
            {"role": "user", "content": "请使用基本面方法。我的学习项目叫海龟研究助手。"},
            {"role": "assistant", "content": None, "tool_calls": [{
                "id": "demo_1", "type": "function", "function": {
                    "name": "read_skill",
                    "arguments": json.dumps({"skill_name": "us-equity-fundamentals"}),
                },
            }]},
            {"role": "tool", "tool_call_id": "demo_1",
             "content": json.dumps(loaded, ensure_ascii=False)},
            {"role": "assistant", "content": "已读取方法，并记下项目名字。"},
        ]
        assert session_code["save_session"](messages)
        print("\n3. 完整回合已写入临时sessions/current.json。")
        messages = []  # 模拟进程内的历史消失。
        messages = session_code["load_session"]()
        assert messages is not None and len(messages) == 5
        assert messages[2]["tool_calls"][0]["id"] == messages[3]["tool_call_id"]
        assert "教学正文" in messages[3]["content"]
        print("4. 恢复", len(messages), "条消息；项目名、工具调用ID、skill正文都保留。")

        broken_file = session_code["SESSION_FILE"]
        broken_file.write_text("这不是JSON", encoding="utf-8")
        assert session_code["load_session"]() is None
        assert broken_file.read_text(encoding="utf-8") == "这不是JSON"
        print("5. 损坏JSON被拒绝，文件没有被自动覆盖。")
        print("\n离线验证通过。真实模型是否按需调用skill，请按README手工验收。")


if __name__ == "__main__":
    demonstrate()
