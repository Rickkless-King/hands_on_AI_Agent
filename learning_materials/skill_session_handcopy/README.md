# 手敲学习：Skill按需加载、会话保存与恢复

本材料针对你当前约910行的 Untitled-1.py。原文件没有被修改。
这些.py文件是有详细注释的手敲片段，不能当成三个独立Agent运行。
不需要安装新依赖：沿用原文件的 json、Path、PROJECT_DIR。

## 先理解这两条数据流

按需加载：

    新会话：SOUL + 技能名称/描述
       ↓ 用户要求基本面分析
    模型请求 read_skill("us-equity-fundamentals")
       ↓ Python查字典、打开指定文件
    技能正文作为tool结果加入messages
       ↓ 再调用模型
    模型看到方法，再进行数据查询与分析

保存恢复：

    完整messages列表 → json.dumps → sessions/current.json
    sessions/current.json → json.loads → messages列表 → 下一次模型请求

SOUL中写“请阅读技能”不会让模型自动获得磁盘访问能力。
read_skill函数才是模型和本地方法文件之间的桥梁。
模型决定是否调用；程序负责执行。提示词能引导，但不保证每次都选对。

## 第一课：先只抄按需加载

1. 保留原来的 SOUL 文件读取，以及 import json、from pathlib import Path、PROJECT_DIR。
2. 删除启动处这整个赋值：

       SKILL = (
           PROJECT_DIR / "fundamental_analysis.skill.md"
       ).read_text(encoding="utf-8")

3. 抄01文件中的 SKILL_CATALOG、make_system_message、read_skill，放在SOUL读取之后、工具Schema之前。
4. 抄01文件的 READ_SKILL_SCHEMA 和最后两行注册代码，放在原 TOOLS、Registry 都定义好之后。只抄一次。
5. 此时先不抄03。只把旧main开头的 SOUL + ... + SKILL 拼接替换为：

       messages = [make_system_message()]

6. 保留原工具执行循环：它已经能把read_skill结果写回tool消息，无需单独写一套循环。
7. 现有 fundamental_analysis.skill.md 完全可以继续使用，不需要另写一份。它开头的name/description在这一版没有自动解析，目录信息手动填写，方便学习。

对应关系：SKILL_CATALOG是技能目录，TOOLS是工具说明书，Registry是工具名到Python函数的映射。
目录中的 us-equity-fundamentals 是技能名；read_skill 是工具名；两个名字承担不同角色。

验收时先退出并重启，确保是全新会话：

- 问“AAPL最新可得报价是多少”：检查发出去的payload，system只有技能简介；通常不应调用read_skill。
- 问“请按基本面分析流程研究AAPL”：观察[工具调用] read_skill，随后payload应有包含完整方法的tool消息。
- 可搜索正文里的“第七步：风险、反证与结论”：新会话的system不该包含它，成功读取技能后的tool内容才包含。
- 无需每次跑完全部研究流程来测试加载；看到read_skill返回和下一次请求回填即可确认机制。
- 如果模型没调用read_skill，输入“先读取us-equity-fundamentals技能”。这能区分工具接入故障与模型选择问题。

按需加载不等于加载后自动卸载。正文进入messages后，在当前历史未裁剪前，后续请求仍携带它。
因此测试“报价不加载”要用新会话，不能在已经加载过技能的历史上测试。
模型可能重复读取；这一版靠提示词减少重复，不引入额外loaded_skills状态。

## 第二课：再抄会话保存

把02文件里的目录常量和两个函数抄到main前面。
sessions/current.json由程序第一次保存时自动创建，不用你手敲JSON。
在项目根目录.gitignore中自己增加一行：

    /sessions/

会话会保存用户文字、工具结果和已加载技能正文，应保留在本地。
本教材没有替你修改.gitignore。不要把.env、Authorization或API_KEY加入messages。

先理解四个转换：

| 代码 | 输入 | 输出 |
|---|---|---|
| json.dumps(messages) | Python列表 | JSON字符串 |
| write_text(text) | 字符串 | 磁盘文件 |
| read_text() | 磁盘文件 | 字符串 |
| json.loads(text) | JSON字符串 | Python列表 |

为什么不只保存用户和最终回答？工具调用、调用ID、工具结果也是上下文。
尤其read_skill正文就在tool消息里；删掉它会丢掉已经加载的方法。

temporary_file是临时文件：先把完整内容写好，再replace正式文件，避免普通写入中断时破坏上一份快照。
这不是备份系统，也不支持两个Agent进程同时保存同一个文件。

## 第三课：把两项功能接进主循环

完成01和02后，按03文件替换旧main函数；其他金融工具、call_llm继续保留。
原文件末尾的 if __name__ == "__main__" 只保留一份。

你要看懂的几个位置：

1. 启动：make_system_message只装目录；存在快照时询问是否恢复。
2. 本地命令：/save和/load先拦截，用continue回到输入位置，不送给大模型。
3. 模型/工具调用：保留assistant消息、tool_calls和对应tool结果。
4. 回合完成：先追加最终assistant消息，再保存；不能在工具链中间保存。
5. 回合失败：用round_start回滚本轮追加的消息，磁盘保留上一完整回合。

恢复后第一次提问仍会向API发送历史messages。恢复没有让服务端永久记住你。
保存文件不包含模型KV Cache；是否命中DeepSeek前缀缓存取决于服务端，不能承诺重启后命中。
也没有恢复Python的trace列表：trace是本次进程的调试记录，messages是发给模型的对话上下文。

这版保留快照里的旧system和旧skill正文，便于忠实恢复。
如果你改了SOUL或skill文件，旧快照不会自动更新。开始新会话来体验新版方法。
它只有一个保存槽：选择新会话后，下次保存会替换旧快照；/load会替换当前内存历史。

## 手工验收：每次只验证一个行为

1. 新会话输入“我的学习项目叫海龟研究助手，请记住这个名字”，等完整回答及自动保存提示。
2. 输入quit，确认保存退出；重新运行，在恢复问题中输入y。
3. 问“我的学习项目叫什么”，观察是否沿用历史。
4. 查看current.json，确认有system、user、assistant；使用过工具时还有tool_calls和tool消息。
5. 加载一次技能，完成一轮后退出恢复，查看快照中的正文是否保留。
6. 输入/save，再输入/load，确认它们不产生大模型请求。
7. 在测试副本中破坏JSON，确认恢复失败会提示并保留坏文件，不静默清空覆盖。

## 原版本中会影响练习的前置问题

- 模型名包含expires-on-0910，请先确认你现在的API能正常回答，避免把模型问题误认为会话问题。
- 原程序启动时就初始化FRED/Finnhub并打开桌面PDF；缺少密钥或PDF时，main尚未执行便可能失败。
- 演示分支仍使用旧get_stock_price工具，不能用这个分支来验收按需skill加载。
- 原call_llm只返回message，不检查finish_reason；本练习的“完整回合”指工具协议已经闭合，不保证答案没有因输出上限被截断。
- 这次未引入工具轮数上限，若模型持续调用工具，可以Ctrl+C中断本轮。
- 不运行上述金融API也可以看04离线演示，先理解两项机制本身。

建议先手敲第一课并记录“目录/正文/工具回填”的区别，再做第二、三课。
