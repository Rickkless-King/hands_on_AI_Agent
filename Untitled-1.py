# 想要使用这个最小agent需要import2个包，一个是requests，用于发送网络请求，把消息发给DeepSeek服务器。
# 另外一个包是json，用于处理json数据，具体来说，使用json.dumps()将Python字典内容转换为json字符串。
# 使用json.loads()将JSON字符串转换为python字典。
import requests
import json
import os
from pathlib import Path


def read_env_file(path):
    """读取项目根目录下的本地 .env，环境变量优先。"""
    values = {}
    if not path.exists():
        return values
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


_ENV = read_env_file(Path(__file__).with_name(".env"))


def config_value(name, default=""):
    return os.environ.get(name, _ENV.get(name, default))

# 之所以这里先搞2个变量来存下具体使用DS什么模型+包括具体api_url的原因在于
# 当你直接把这2个常量写在开头的时候，后续你想要进行修改，你直接就能在开头修改。

MODEL=config_value("MODEL_ID", "deepseek-chat")
API_BASE_URL=config_value("MODEL_BASE_URL", "https://api.deepseek.com/v1").rstrip("/")
API_URL=f"{API_BASE_URL}/chat/completions"
API_KEY=config_value("MODEL_API_KEY")
TIMEOUT_SECONDS=float(config_value("MODEL_TIMEOUT_SECONDS", "60"))

def get_stock_price(stock_code):
    """
    查询A股某只股票的当前价格
    输入 code-股票代码，例如600519
    输出 查到的价格(字符串)
    """
    fake_db={
        "600519":1850.33,
        "300750":1744.23
    }
    # 这里搞一个字典作为假的数据库，用户通过.get()方法就能获取key对应的value。
    price=fake_db.get(stock_code)

    # 并用if来判断price是否为空，如果为空，返回没有查到那支股票价格，不为空的话返回那只股票价格。
    if price is None:
        return f"没查到股票{stock_code}价格"
    return f"股票{stock_code}的价格是{price}元"

# tool schema是给模型看的调用工具的说明书，tool_schema和messages一样，本质上也是一个列表
tool_schema=[
    {
        "type": "function",
        # 声明「这是一个函数类型的工具」（固定写法）。
        "function": {
            "name": "get_stock_price",
            # 工具名字（需要和之前定义的工具名字一样）
            "description": "查询 A 股某只股票的当前价格。当用户询问某只股票的价格、股价、多少钱时，调用这个工具。",
            # 工具描述：大模型就是靠这一段描述来判断什么时候使用该工具，工具描述地越清楚，大模型越知道什么时候使用该工具
            "parameters": {
                # 工具需要哪些参数
                "type": "object",
                # 参数类型是一个对象
                "properties": {
                    # properties里面指导大模型"stock_code"里需要填写字符串，并且用description告诉大模型这个字符串是股票代码
                    "stock_code": {
                        "type": "string",
                        # code参数是字符串类型。
                        "description": "股票代码，例如 600519 表示贵州茅台。",
                        # 参数的含义，帮助模型填对值。
                    }
                },
                "required": ["stock_code"],
                # 并且告诉大模型，哪些参数是必须填的，必须填写stock_code
                # 规范规定了required的值必须是列表。
            }
        }
    }
]

def run_tool(name,arguments):
    """
    工具调度器：模型只告诉我们要调用哪个工具(name)+什么参数(arguments)，
    真正执行python函数的，是工具调度器
    输入：
       name：工具名字(字符串)，来自大模型
       arguments：参数字典，例如{"stock_code":"600519"}也是来自于大模型
    输出：工具函数返回的结果(字符串)
    """
    if name=="get_stock_price":# 这个if充当了Registry注册表，把大模型“点名要”的工具函数名get_stock_price跟真正的get_stock_price函数联系起来
        stock_code=arguments.get("stock_code","")
        # .get()方法从arguments里面获取key
        return get_stock_price(stock_code)# 直接返回调用函数的结果。

    return f"未知工具:{name}"# 如果名字不是我们定义的get_stock_price，那么报错未知工具。

def call_llm(messages,tools=None):# tools=None是给tools取默认值，不传tools时它就是None。

    api_key=API_KEY  # 从 .env 或环境变量读取密钥，避免将真实密钥写入源代码
    if not api_key:# 这里判断api_key是否为空
        return mock_llm(messages,tools)# 则返回假大模型mock_llm()

    headers={# 想要通过API Key的方式将内容送进大模型里面，就需要headers
        "Authorization":f"Bearer {api_key}", # Bearer 后面必须加一个空格，拼接成"Bearer <your-key>"
        "content-Type":"application/json"# Content-Type对应的value说明送入大模型里的内容是json格式
    }
    payload={
        "model":MODEL,
        "messages":messages
    }
    if tools:# 如果传入的tools不为空
        payload["tools"]=tools # 将"tools":tools作为key-value添加进payload。

    resp=requests.post(API_URL,headers=headers,json=payload,timeout=TIMEOUT_SECONDS)
    # 这里使用requests.post()将api_url、headers送进DeepSeek网页中，
    # json=payload等价于：data=json.dumps(payload),headers={"Content-Type":"application/json"}
    # 即把payload这个字典通过json.dumps()方法转换为json内容，算是序列化
    resp.raise_for_status()
    # .raise_for_status()检查请求是否成功，如果服务器返回错误(状态码4xx/5xx,比如401就是key错了)
    # 你可以理解.raise_for_status()方法就是一个报错开关
    data=resp.json()
    # 服务器返回的resp是一段JSON字符串，.json()将其转换为python字典，算是反序列化

    return data["choices"][0]["message"]
    # 这里返回的是整个message，而不是上一版的["content"]，因为message里可能包含tool_calls(工具调用命令)
    # 需要拿到完整结构才能判断模型到底想干啥

def mock_llm(messages,tools=None):
    """
    本地替身：不联网，用简单规则模拟模型决策
    用来演示[llm什么时候会调用工具]的完整流程

    这个例子规则规则简单：
    - 如果最后一条消息是user说的，且里面提到的价格相关词语，
      就假装模型决定用get_stock_price工具
    - 否则，就假装模型直接文字回复
    """
    last=messages[-1]# 取最后一条消息

    if last["role"]=="user":
        # 标准chat消息的role有system(系统)、user(用户)、assistant(模型的回答/工具调用指令)、tool(工具执行后的结果function calling专属)
        keywords=("价格","股价","多少钱","报价")
        if tools and any(k in last["content"] for k in keywords):
            # if and 要求前后2个均成立，即tools不为空，any(xxxx)是一个推导式，任一k得满足
            return{
                "role":"assistant",
                "content":None,
                # 因为这次模型不直接说话，而是要调工具
                "tool_calls":[
                    {
                        "id":"call_mock_001",
                        "type":"function",
                        "function":{
                            "name":"get_stock_price",
                            "arguments":json.dumps({"stock_code":"600519"},ensure_ascii=False),
                            # arguments本身就是参数的意思，json.dumps()将python字典转换为JSON字符串
                            # ensure_ascii=False让中文能正常显示，不被转义
                        }
                    }
                ]
            }
        # 没提到价格词→模拟普通文字回复
        return {"role":"assistant","content":f"[本地替身]收到了:[{last['content']}]"}
    # 最后一条不是user(说明是工具返回的结果)→模拟模型[把结果说出来]:
    return {"role":"assistant","content":f"[本地替身]我查到了：{last['content']}"}

def main():
    messages=[
        {"role":"system","content":"你是一个友好的金融助手，当用户问股票价格时，请调用工具查询"}
    ]
    print("===最小Agent已经启动(输入quit退出)===\n")

    while True:
        # while true做一个agent loop，模型反复调工具，直到判断信息够了，输出答案
        user_input=input("你:").strip()
        if user_input.lower()in ("quit","q","exit"):
            print("再见")
            break
        messages.append({"role":"user","content":user_input})# 如果用户没有输入quit/q/exit，那么就一直添加用户的输入。

        # 第一轮问模型，带上工具说明书，让模型决定[直接回答or调用工具]
        msg=call_llm(messages,tools=tool_schema)
        # 这里将系统+用户第一轮输入的messages和tool_schema一起输入进大模型里面
        # 其实在call_llm中，tool_shcema也是按照key-value方式添加进payload里面，然后json.dumps()转换为json序列送进了DeepSeek远端服务器
        # return data["choices"][0]["message"]模型返回的"messages"里面有tool_calls
        while msg.get("tool_calls"):
            # 当tool_calls里面的内容不为空时
            tool_call=msg["tool_calls"][0]
            # 取第一条工具调用(实战场景可能多个tool_call)

            fn=tool_call["function"]
            name=fn["name"]
            args=json.loads(fn["arguments"])#把JSON字符串反序列化成字典
            # 为什么要用json.loads()?因为模型返回的是arguments是json
            # json可能是"arguments":"{\"code\":\"600519\"}"

            # 我们要把其转回为Python字典，才能传回给工具函数使用

            print(f"[工具调用]模型想调用{name},参数{args}")

            result=run_tool(name,args)
            # 真正执行工具函数，拿到结果(比如“600519当前价格是1519.06元”)

            print(f"工具结果{result}")

            # ---把这次调用和结果都写回记忆，再问模型
            messages.append({
                "role":"assistant",
                "content":None,
                "tool_calls":[tool_call]
            })
            # 回填：告诉模型[你刚才发出了这条工具调用指令]

            messages.append({
                "role":"tool",
                "tool_call_id":tool_call["id"],
                "content":result
            })
            # 回填：告诉模型这个工具返回了这个结果
            # role是"tool"，而这里的"tool_call_id"要和上面那条对得上号

            msg=call_llm(messages,tools=tool_schema)
            # 再问一次模型：还是把messages和tool_schema一起喂给他
            # 当“tool_calls"不为空的时候就一直增加messages

        # 循环结束：模型不再请求工具，msg 就是最终文字回答
        reply=msg.get("content") or ""
        messages.append({"role":"assistant","content":reply})
        # 如果这里不append添加，下一轮你去问相关问题，模型就不记得自己上一轮回答了什么
        print(f"Bot:{reply}\n")


if __name__=="__main__":
    main()
