# 总结一下目前的agent:
# 首先还是先import os、requests、json 以及load_dotenv用来加载本地.env文件
# 在开头写好常量，后续修改起来方便很多，写好包括使用什么模型、api url、超时时间、以及从.env中获取大模型的API KEY
# 在真实的Agent中，Agent的性格或者说角色都是单独使用SOUL.md进行定义，而非仅仅在role:system,content里面简单写几句话
# 这里用字符串来代替真实的SOUL.md。SOUL里面包括【身份】比如你是什么，擅长什么、【性格】：一般来说写专业、简洁、可靠，回答问题时先给结论，再给数据支撑、
# 【行为准则】我理解这个例子里面只有get_stock_change和get_stock_price两个工具函数，所以写的一一对应，比如用户想要查询股价时，调用get_stock_price进行查询，用户想要查询涨跌幅时，调用get_stock_change进行查询。
# 然后说明如果工具函数查不到的数据，不能编造，如实告知用户没有查到。这里就有个问题：我不知道在真实Agent比如workbuddy中，真的是每有一个工具函数，就写一条对应的行为准则吗？很多通用性Agent不得写上几百条？
# 除了【行为准则】外，还规定了【能力边界】，只能查询价格和涨跌幅两类数据，这个我理解也是因为例子中工具函数只有get_stock_change和get_stock_price2种？但真实Agent中应该是怎么写呢？
# 这一点需要你去看包括workbuddy、OpenCode等市面上的Agent后回答我。
# 然后就是2个工具函数：get_stock_change和get_stock_price，这里写死了2个fake_db数据库，后续可以从腾讯财经、雅虎财经、Finnhub、AlphaVantage等数据源直接获取数据
# 在真实的agent中，有许多.skill.md文件，比如dd.skill.md。
# skill里面包含5个字段：【name】技能名称、【description】干什么、【when_to_use】什么时候使用、【function】真正的python函数、【parameters】需要哪些参数
# “下面的build_tools()从这里生成【说明书Tools】，Registry从这里生成【注册表】，以后加新技能只改这一处”，这句话我其实是没有看懂的
# 具体来看SKILLS是一个列表，里面的元素是字典，不知道真实的SKILLS里面长什么样？
# 字典里面的key分别为："name"对应的value为"get_stock_price"，“description”对应的value为“查询A股美股某只股票的当前价格”，“when_to_use”：对应的value为“当用户询问股票价格、股价、多少钱时”，
# “function”对应的value为get_stock_price，参数“parameters”对应的value是一个子字典，子字典里面写的是“stock_code”，对应的value为描述“股票代码、例如600519、300750等”。
# 总之我看下来感觉这个字典就是一个tool schema的增强版，写法跟tool schema类似？
# 接着是定义一个叫build_tools的函数，接收参数skills，按照字符串里面的描述，意思是在上面的SKILLS列表里面写了类似tool schema的字典，
# 然后根据上面写的字典，能够自动生成真正的tool schema？然后你告诉我.skill.md的工程化价值，在于能够批量生成tool schema?
# 继续往下具体看：首先搞一个叫tools的空列表，然后开始skills里的for循环：首先搞一个空字典properties，然后在里面继续进行一个for循环：
# 但是目前看到这里我不是很懂这个s["parameters"].items()有什么、是什么意思？
# 然后我也看不懂这个properties[pname]={"type":"string","description":pdesc}
# 接下来就是在for循环里循环构建tool schema工具说明书了，接着就是TOOLS=build_tools(SKILLS)
# 将SKILLS列表作为参数传入build_tools函数中，
# 如果是将SKILLS传入到build_tools函数中去，相当于build_tools函数里面的第一个for循环中的s就是一个字典，
# 那么s["parameters"]对应的就是字典{"stock_code": "股票代码，例如 600519（贵州茅台）、300750（宁德时代）"},
# 这里不知道.items()方法是什么意思，我估计就是分别取出两个字符串“stock_code”和“股票代码，例如 600519（贵州茅台）、300750（宁德时代）”吧
# 然后往properties空字典里面添加key和value。按照我的理解就分别是“stock_code”和“股票代码，例如 600519（贵州茅台）、300750（宁德时代）”了。
# 即properties字典里面的第一个元素是“stock_code”：{“type":"string","description":"股票代码，例如 600519（贵州茅台）、300750（宁德时代）"}
# 接着就是往空列表tools里面进行添加字典，字典完全仿照tool schema的格式，for循环全部都添加完之后，将添加好的tools列表返回
# 接着是注册函数Registry，用了一个推导式，相当于往空字典Registry里面添加了key-value字符串，其中key为字符串，value为真正的工具函数名。
# 接着定义了工具调度器函数run_tool，接收2个参数，分别为name、arguments
# 通过Registry.get()方法将真正工具函数返回到func，并使用func(**arguments)解包操作，但是具体什么是解包，我有些忘记了。。。
# 接着就是记录一切的trace及相关函数。先搞一个空列表trace，
# 定义一个log函数并接收参数event_type和detail。然后往trace里面添加字典元素，
# “stpe”对应value为trace列表的长度+1，“type”即为event_type，“detail”对应的value为detail
# 然后定义一个show_trace()函数，里面搞了一个for循环，对于trace列表里的元素，直接打印对应的value吧，比如e["step"]/e["type"]/e["detail"]
# 接着定义了一个print_json函数，接收title和obj2个参数，打印出title，这里我不是很懂json.dumps是将python字典转换为json字符串？还是要看obj是什么东西？
# 接着就是DEMO_TOOL_CALL和DEMO_FINAL_ANSWER，这两个是没有api key时用来展示真实大模型返回结构用的，
# 注意，大模型在正式输出答案之前，一直在做的事情就是工具调用。
# 首先来看，DEMO_TOOL_CALL是一个json字符串？？或者是是python里面的字典？里面的key包括"id"/"object"/"created"，其中"id"算是本次tool_call的身份证号吧，具体"id"内容为"chatcmpl-demo-001",
# "object"在json字符串中对应python的字典，"chat.completion"包括API_URL里面的“xxx/chat/completion”都是OpenAI的规范或者说格式，即“chat completion”对话补全？我理解的对吧？
# "created"表示本次tool call的生成时间，1710000000表示从1970年1月1日0点开始进行计算。
# “model”不再解释，表示本次发出tool call的大模型是“deepseek-v4-flash"。
# 这里我其实有一个疑惑的地方，真实大模型返回的重要内容也是集中在"choices"对应的value里面吗？或者我的问题是，大模型真实会返回"choices"及其对应的key-value键值对吗？
# 继续分析"choices"对应的value是一个列表，里面里面的元素是字典，第一个字典里面的第一个键值对是"index":0，表示这是返回的第一条tool call?
# 我是不是可以理解大模型一次可能返回多个tool call，所以得有index编号？
# 从“message”里对应的value才是真正消耗token/花钱的内容？里面为tool call的具体内容，
# 首先是"role":"assistant"确认是大模型发出的，"content"为None，表示本次大模型没有直接输出内容，
# "tool_calls"对应的value为一个列表，列表里面的元素又是字典，其中"id"可以这么理解，大模型现在要进行工具调用，并且还附带给了一个编号"id"，
# 后续你工具调用结果返回的时候，也要返回这个“id”，来证明你返回的结果对应的是这个请求。
# 然后“type”说明这个“tool_calls”类型为函数function，具体调用了什么函数呢，在"function"的value里面写了具体是调用名叫get_stock_price、参数arguments为stock_code，但是我这里有点不明白为什么要跟一个600519？这是大模型在给工具函数举个例子吗？
# 还是说本身因为教学的缘故这么写？但我想问，实际情况如何呢？
# 接着是“finish_reason”，对应的value是"tool_calls",这里写的是大模型结束本次输出的原因，我理解一般来说有3种？第一种是“stop”、第二种是“tool_calls"、第三种情况是达到大模型最大能够生成的上下文长度了？out of length？
# 接着就是附带从大模型远程服务器发回来的统计，其实整个DEMO_TOOL_CALL里面，除了"choices"[0]["message"]里面的内容是消耗token的，其他的都不消耗token，包括“usage”都是顺带生成的
# "usage"里面第一个"prompt_tokens"表示表示像SOUL等system prompt+你的输入 user prompt一共输入是150token，然后本次tool call输出的messages里面的内容是25token，两者合计是175token，
# 但这里我又有一个疑问，缓存命中率是怎么计算的？根据上述3个数字，能计算得到缓存命中率吗？
# 讲了DEMO_TOOL_CALL之后，继续讲DEMO_FINAL_ANSWER，之前说过，大模型会一直返回tool call直到获取的信息足够支撑其输出最终答案。
# 首先还是“id"/"object"/"created"/"model"/这些大模型服务器自动顺带生成的内容，核心的还是"choices"里面的内容，
# “index”对应的key为0，表示这是第一条消息？但是这里我不太能理解：大模型有可能一次发出多条tool call,所以需要index编号进行区分顺序？
# 但已经到了大模型生成最终内容的阶段，为什么还需要"index":0表示是第一条回答？接着，还是"messages"里面是最终回答：
# "role":"assistant"表示内容是由大模型发出的，具体的"content"内容为xxxx。
# “finish_reason”写的是“stop”。所以如果大模型返回的是“content”，“finish_reason”就写“stop”？
# 接下来usage继续统计prompt_tokens(这里我其实很好奇，如果上一轮是工具调用的话，user没有新的输入，所以我理解上一轮的total tokens应该就是这一轮的prompt tokens，或者小于本轮的Promopt tokens？)、completion_tokens，两个相加就是total_tokens。
# 接着就是call_llm函数，接收参数包括messages和tools，如果没有tools，则默认值为None。
# 我之前其实没有接触过缓存优化，然后这里告诉我：DeepSeek会缓存请求里的公共前缀，命中缓存的token更便宜？这块其实我不是很懂，我需要你帮我解释？我其实一直不清楚什么叫缓存？什么又叫命中缓存？为什么命中缓存的token能更便宜？
# 这边提醒我：SOUL要放在最前面，因为其一直没有变，意思是让DeepSeek远程服务器缓存SOUL？这样每次把内容送进DeepSeek远程服务器的时候，就会命中SOUL的缓存，因而大幅节约成本？
# 接着说历史对话要放在SOUL的后面，我觉得这句话是不是忽略了.skill.md？我理解SOUL和.skill.md都应该放在最前面吧？
# 我理解的顺序不应该是SOUL.md、.skill.md以及tool schema这些固定不变的东西不应该都放在最前面吗？然后才是不断变多的历史对话？
# 接着看call_llm函数的具体内容：将从.env里获取到的api key添加到字符串“Bearer ”里面去，作为“Authorization”的value值。
# 接着Content-Type里面写application/json，我其实一直没搞懂headers为什么要写这两个东西？有什么用？
# 然后说payload的组织顺序就是缓存优化的体现？仔细看payload，是一个字典，里面是{"model":MODEL,"messages":messages}这里仅仅只能看出MODEL放在messages去前面。
# 然后tools我理解应该是tool schema工具函数调用说明书吧？然后往payload里面添加"tools":tools键值对。
# 然后print_json将payload内容打印出来？
# 如果api_key为空，那么not api_key为正，继续往下开始if判断，接着使用 messages[-1]["role"]判断是否为"tool",这里其实我还是不太懂，如果为tool，不是说明"role":"tool"吗？
# 意味着目前messages里面最后一个字典的组成是{"role":"tool",xxxx}?为什么就能判断接下来就应该是整理为最终答案DEMO_FINAL_ANSWER呢？
# 还是说因为如果是{"role":"assistant",xxxx}即≠“tool”，所以判断为DEMO_TOOL_CALL？
# 如果api_key为正的话，requests.post将api_url、headers、json化payload一起发送给DeepSeek的远程服务器
# 使用.raise_for_status()查询状态码？
# 然后.json()将获取到的json内容反序列化为python字典？
# 然后整个call_llm函数返回 data["choices"][0]["message"]里的内容。
# 接着就是主函数main，将之前写的SOUL作为"role":"system","content"里面的内容，这里我就很好奇，如果是SOUL.md、.skill.md怎么插入作为“content”的内容呢？
# 首先把接下来的会话放进while True里面，这样用户想输入的时候可以一直输入，不想的时候可以break跳出While True的无限循环
# input获取用户的输入，如果用户输入的内容是trace，就调用show_trace函数，然后继续。
# 如果用户输入的是quit/q/exit，就直接break终止循环。
# 接下来，将"user_input"和user_input作为log函数的输入，其实就是event_type事件类型为"user_input"，具体内容为user_input
# 然后通过append方法将用户的输入放进messages里面，然后将messages和TOOLS也就是工具函数调用说明书作为参数放入call_llm函数里面去，并将返回的结果
# 放入msg里面。msg里面有"tool_calls"时，将msg里面“tool_calls”对应的value放入tool_calls变量中，
# 然后使用.append方法将其放入到messages里面。
# 接下来这个for循环是为了应付tool_calls里不止一个工具调用吗？我看获取name和args是为了将其存放进log函数里面用来记录
# 然后run_tool(name,args)用来获取工具函数调用后的结果，然后把工具函数调用结果打印出来。
# 最后把工具结果使用append方法添加进messages里面。
# 但我有点没看懂这个for x in tool_calls循环，意思是如果不止一个工具调用的话，都要一个个执行run_tool函数，然后把调用工具函数的结果都添加到messages里面去？
# 所以工具调用函数的结果都添加进messages之后，再执行call_llm，此时获取最终的结果，因为此时不满足while msg.get("tool_calls")，因为call_llm已经不会返回tool_calls了，只会返回content内容
# 因此用msg["content"]获取内容后放进变量reply里面。最后记录log("final_answer",reply)，并将最终回答继续添加进messages里面
# 为什么已经有了最终回答reply，还需要添加进messages里面？因为用户可能继续提问，那模型就得知道刚刚的回答是什么？
import os
import requests
import json
from dotenv import load_dotenv
from pathlib import Path
import finnhub
from fredapi import Fred

import datetime
import math
import pandas as pd

# 常量
MODEL = "deepseek-v4-flash"
API_URL = "https://api.deepseek.com/v1/chat/completions"
TIMEOUT_SECONDS = 90

load_dotenv()
API_KEY=os.getenv("MODEL_API_KEY")
finnhub_api_key=os.getenv("FINNHUB_API_KEY")
finnhub_client=finnhub.Client(api_key=finnhub_api_key)
fred_api_key=os.getenv("FRED_API_KEY")
fred_client=Fred(api_key=fred_api_key)

PROJECT_DIR = Path(__file__).resolve().parent

SOUL = (PROJECT_DIR / "SOUL.md").read_text(encoding="utf-8")
SKILL = (
    PROJECT_DIR / "fundamental_analysis.skill.md"
).read_text(encoding="utf-8")


# 开始从FRED和Finnhub获取宏观经济和美股相关数据信息
# FRED小辅助函数：最新值去掉缺失项；同比按日期找去年同期，避免错位。
def read_fred_series(series_id, observation_start):
    series = fred_client.get_series(series_id, observation_start=observation_start)
    series = series.dropna().sort_index()
    series = series[series.map(lambda value: math.isfinite(float(value)))]
    if series.empty:
        raise ValueError("没有有效的FRED观测值")
    return series


def fred_previous_value(series, months):
    # 月度同比传12，季度同比也传12；月度变化传1。
    previous_date = series.index[-1] - pd.DateOffset(months=months)
    if previous_date not in series.index:
        return None
    return float(series.loc[previous_date])


def fred_yoy(series):
    previous = fred_previous_value(series, 12)
    if previous is None or previous == 0:
        return None
    return round((float(series.iloc[-1]) / previous - 1) * 100, 2)


def get_macro_economic_data():
    """
    获取美国宏观经济数据：
    返回包含以下数据的字典
    - 汇率(美元兑人民币、日元、欧元)
    - 利率(联邦基金目标利率)
    - 通胀(CPI、核心CPI、核心PCE)
    - GDP(名义GDP、实际GDP、GDP平减指数)
    """
    macro_data={}#用一个空字典来存储宏观经济数据

    # 汇率数据
    try:
        # 美元兑人民币(DEXCHUS)
        usd_cny=read_fred_series('DEXCHUS',observation_start='2024-01-01')
        # 调用fred_client中的get_series()方法，请求FRED数据库中序列为DEXCHUS(对应美元兑人民币汇率)的数据，
        # 且仅获取2024-01-01之后的观测值，返回的usd_cny是一个带日期索引的时间序列对象(通常是pandas series)
        macro_data['美元兑人民币']={# 在macro_data字典中创建一个'美元兑人民币'的子字典，用于存储该汇率的具体信息
            '最新值':round(usd_cny.iloc[-1],4),# iloc[-1]获取usd_cny序列的最后一个值(即最新的汇率数据)， round(xxx,4)将该值保留4位小数，作为'最新值'的内容存入子字典
            '观察日期':usd_cny.index[-1].strftime('%Y-%m-%d')# # index[-1]获取usd_cny序列的最后一个索引标签(即最新汇率数据对应的日期)，round(xxx,4)将该值保留4位小数
            # .strftime('%Y-%m-%d')将日期格式转化为'年-月-日'的字符串形式，作为‘更新日期’存入子字典中
            }
        # 美元兑日元(DEXJPUS)
        usd_jp=read_fred_series('DEXJPUS',observation_start='2024-01-01')
        macro_data['美元兑日元']={
            '最新值':round(usd_jp.iloc[-1],4),
            '观察日期':usd_jp.index[-1].strftime('%Y-%m-%d')
        }

        # 欧元兑美元(DEXUSEU)--注意，想要获得美元兑欧元需要去倒数
        eur_usd=read_fred_series('DEXUSEU',observation_start='2024-01-01')
        if float(eur_usd.iloc[-1]) == 0:
            raise ValueError('汇率为零，不能取倒数')
        macro_data['美元兑欧元']={
            '最新值':round(1/float(eur_usd.iloc[-1]),4),
            '观察日期':eur_usd.index[-1].strftime('%Y-%m-%d')
        }
    except Exception as e:
        print(f"获取汇率数据失败：{type(e).__name__}")
        macro_data['汇率数据']="获取失败"

    try:# 获取利率数据
        # 联邦基金目标利率上限(DFEDTARU)
        fed_rate_upper=read_fred_series('DFEDTARU',observation_start='2024-01-01')
        # 联邦基金目标利率下线(DFEDTARL)
        fed_rate_lower=read_fred_series('DFEDTARL',observation_start='2024-01-01')

        macro_data['联邦基金目标利率']={
            '利率区间':f"{fed_rate_lower.iloc[-1]:.2f}%-{fed_rate_upper.iloc[-1]:.2f}%",
            '上限观察日期':fed_rate_upper.index[-1].strftime('%Y-%m-%d'),
            '下限观察日期':fed_rate_lower.index[-1].strftime('%Y-%m-%d')
        }
    except Exception as e:
        print(f'利率数据获取失败：{type(e).__name__}')
        macro_data['联邦基金目标利率']='获取失败'

    try:# 就业数据
        # 非农就业人数(千人)(PAYEMS)
        payrolls=read_fred_series('PAYEMS',observation_start='2024-01-01')
        macro_data['非农就业人数']={
            '最新值':int(payrolls.iloc[-1]),
            '月度变化(千人)':(int(payrolls.iloc[-1]-fred_previous_value(payrolls,1))
                if fred_previous_value(payrolls,1) is not None else None),
            '观察日期':payrolls.index[-1].strftime('%Y-%m-%d')
        }
        # 失业率(UNRATE)
        unemployment=read_fred_series('UNRATE',observation_start='2024-01-01')
        macro_data['失业率']={
            '最新值(%)':round(float(unemployment.iloc[-1]),1),
            '观察日期':unemployment.index[-1].strftime('%Y-%m-%d')
        }
        # 平均时薪(美元/小时)(CES0500000003)
        hourly_earnings=read_fred_series('CES0500000003',observation_start='2024-01-01')
        macro_data['平均时薪']={
            '最新值(美元/小时)':round(hourly_earnings.iloc[-1],2),
            '同比增长':fred_yoy(hourly_earnings),
            '观察日期':hourly_earnings.index[-1].strftime('%Y-%m-%d')
        }
    except Exception as e:
        print(f"就业数据获取失败：{type(e).__name__}")
        macro_data['就业数据']='获取失败'

    try: # 通胀数据
        # 未季调CPI(CPIAUCNS)
        cpi=read_fred_series('CPIAUCNS',observation_start='2023-01-01')
        cpi_yoy=fred_yoy(cpi)

        # 核心CPI(不含食品和能源)(CPILFESL)
        core_cpi=read_fred_series('CPILFESL',observation_start='2023-01-01')
        core_cpi_yoy=fred_yoy(core_cpi)

        # 核心PCE价格指数(PCEPILFE)
        core_pce=read_fred_series('PCEPILFE',observation_start='2023-01-01')
        core_pce_yoy=fred_yoy(core_pce)

        macro_data['通胀数据']={
            'CPI同比(%)':cpi_yoy,
            '核心CPI同比(%)':core_cpi_yoy,
            '核心PCE同比(%)':core_pce_yoy,
            'CPI观察日期':cpi.index[-1].strftime('%Y-%m-%d'),
            '核心CPI观察日期':core_cpi.index[-1].strftime('%Y-%m-%d'),
            '核心PCE观察日期':core_pce.index[-1].strftime('%Y-%m-%d')
        }
    except Exception as e:
        print(f'通胀数据获取失败:{type(e).__name__}')
        macro_data['通胀数据']="获取失败"

    try:
        # 名义GDP(十亿美元)(GDP)
        nominal_gdp=read_fred_series('GDP',observation_start='2023-01-01')

        # 实际GDP(2017年链式美元)(GDPC1)
        real_gdp=read_fred_series('GDPC1',observation_start='2023-01-01')

        # GDP平减指数(GDPDEF)
        gdp_deflator=read_fred_series('GDPDEF',observation_start='2023-01-01')

        # 计算同比增长率
        nominal_gdp_growth=fred_yoy(nominal_gdp)
        real_gdp_growth=fred_yoy(real_gdp)

        macro_data['GDP数据']={
            '名义GDP(十亿美元，季调年率)':round(nominal_gdp.iloc[-1],1),
            '名义GDP同比增长(%)':nominal_gdp_growth,
            '实际GDP(十亿2017年链式美元，季调年率)':round(real_gdp.iloc[-1],1),
            '实际GDP同比增长(%)':real_gdp_growth,
            'GDP平减指数':round(gdp_deflator.iloc[-1],2),
            '名义GDP观察日期':nominal_gdp.index[-1].strftime('%Y-%m-%d'),
            '实际GDP观察日期':real_gdp.index[-1].strftime('%Y-%m-%d'),
            'GDP平减指数观察日期':gdp_deflator.index[-1].strftime('%Y-%m-%d')
        }
    except Exception as e:
        print(f"GDP数据获取失败:{type(e).__name__}")
        macro_data['GDP数据']='获取失败'
    macro_data['来源']='FRED'
    macro_data['说明']='观察日期不是发布日期；同比或月度变化为null表示缺少对应期间数据或有效分母。'
    return macro_data

def get_stock_profile(symbol):
    profile=finnhub_client.company_profile2(symbol=symbol) or {}
    if not profile:
        return {"提示": "没有返回公司资料", "股票代码": symbol}
    return {
        "名称":profile.get('name'),#约定使用.get()方法获取，Finnhub会返回key_value这种键值对。
        "行业":profile.get('finnhubIndustry'),
        "ipo时间":profile.get('ipo'),
        "币种":profile.get("currency"),
        "来源":"Finnhub",
        "市值(百万，币种见返回字段)":profile.get('marketCapitalization'),
        "官网":profile.get('weburl'),
        "描述":profile.get('description')
    }

def get_real_time_data(symbol):# 最新可得报价，不硬编码延迟分钟数
    real_time_data=finnhub_client.quote(symbol=symbol) or {}
    timestamp=real_time_data.get('t')
    if timestamp is None or timestamp <= 0 or real_time_data.get('c') is None:
        return {'提示': '没有有效报价或数据时间', '股票代码': symbol}
    # 明确使用UTC时区，避免把电脑时间误认为美东时间。
    local_time=datetime.datetime.fromtimestamp(timestamp, tz=datetime.timezone.utc)
    # 格式化输出
    formatted_local_time=local_time.isoformat()
    return{
        "最新可得价格":real_time_data.get('c'),
        "当日最高价":real_time_data.get('h'),
        "当日最低价":real_time_data.get('l'),
        "当日开盘价":real_time_data.get('o'),
        "前一个交易日的收盘价":real_time_data.get('pc'),
        # "上述数据的更新时间":real_time_data.get('t')#注意，这里Finnhub返回的是Unix时间戳，可通过datetime模板转换为具体的日期时间
        "上述数据的更新时间":formatted_local_time,
        "股票代码":symbol,
        "来源":"Finnhub",
        "时效说明":"以返回的数据时间为准，未核实实时或延迟权限"
    }

def get_company_news(symbol,str_time,end_time):
    company_news=finnhub_client.company_news(symbol,_from=str_time,to=end_time)
    return company_news

def get_company_peers(symbol):
    company_peers=finnhub_client.company_peers(symbol)
    return company_peers

def get_earnings_calendar(str_time,end_time,symbol):
    earnings_calendar=finnhub_client.earnings_calendar(_from=str_time,to=end_time,symbol=symbol,international=False)
    report_list=earnings_calendar.get('earningsCalendar') or []#获取最外面字典里面的列表
    if not report_list:
        return {"提示": "查询没有返回财报日历记录", "股票代码": symbol}
    report=report_list[0]#上面代码获取的report_list是一个列表，不能直接.get()方法，因此需要进入到列表里面，里面才是字典
    return{
        "股票代码":report.get('symbol'),
        "报告区间":f"{report.get('year')}年第{report.get('quarter')}季",
        "财报发布时间":report.get('date'),
        "预计营收(单位；亿美元)":(report.get('revenueEstimate')/100000000 if report.get('revenueEstimate') is not None else None),
        "实际营收(单位；亿美元)":(report.get('revenueActual')/100000000 if report.get('revenueActual') is not None else None),
        "预期EPS":report.get('epsEstimate'),
        "实际EPS":report.get('epsActual'),
        "发布时间":report.get('hour')
    }

def get_specific_time_period_earings_calendar(str_time,end_time):
    specific_time_period_earings_calendar=finnhub_client.earnings_calendar(_from=str_time,to=end_time,symbol="",international=False)
    # 上述代码不指定特定时间区间内的股票，因此返回的大字典里面为 "earningsCalendar"：[{字典1}，{字典2},...]
    report_list=specific_time_period_earings_calendar.get("earningsCalendar") or []# get方法默认返回None，report_list为None后续做遍历的话会报错TypeError
    all_reports=[]
    for i in range(len(report_list)):
        report=report_list[i]
        formatted_report={
        "股票代码":report.get('symbol'),
        "报告区间":f"{report.get('year')}年第{report.get('quarter')}季",
        "财报发布时间":report.get('date'),
        "预计营收(单位；美元)":report.get('revenueEstimate'),#有些股票不知道为什么，预计营收/实际应收Finnhub返回都是None，因此不能像上面那样直接除
        "实际营收(单位；美元)":report.get('revenueActual'),
        "预期EPS":report.get('epsEstimate'),
        "实际EPS":report.get('epsActual'),
        "发布时间":report.get('hour')
        }
        all_reports.append(formatted_report)
    return all_reports #返回所有财报的解析结果


# 定义获取公司基本财务信息(比如PE、PS、52周最高/低价、流动比率、净利率、美股营收额)的函数
# 优化一下我写的内容：比如一些.get()方法应当返回一个默认空字典{}，同时针对series/annual这种多层嵌套字典，尝试.get().get()方法
def get_company_basic_financials(symbol_1,symbol_2):
    company_basic_financials=finnhub_client.company_basic_financials(symbol_1,symbol_2)
    company_basic_financials_metricType=company_basic_financials.get("metricType")
    company_basic_financials_symbol=company_basic_financials.get("symbol")
    company_basic_financials_metric=company_basic_financials.get("metric") or {}#通过.get()方法获取“metric”字典的value值

    company_basic_financials_serires=company_basic_financials.get("series") or {}# 通过.get()方法获取一系列基础财务数据,返回的是“annual”字典的value值

    annual=company_basic_financials_serires.get("annual") or {}
    company_annual_currentRatio=annual.get("currentRatio") or []
    company_annual_salesPerShare=annual.get("salesPerShare") or []
    company_annual_netMargin=annual.get("netMargin") or []
    return{
        "股票代码":company_basic_financials_symbol,
        "本次输出数据范围":company_basic_financials_metricType,
        "最近10个交易日平均交易量":company_basic_financials_metric.get("10DayAverageTradingVolume"),
        "52周最高":company_basic_financials_metric.get("52WeekHigh"),
        "52周最低":company_basic_financials_metric.get("52WeekLow"),
        "52周内最低点发生日期":company_basic_financials_metric.get("52WeekLowDate"),
        "基于过去52周每日收盘价计算的价格回报率":company_basic_financials_metric.get("52WeekPriceReturnDaily"),
        "Beta系数":company_basic_financials_metric.get("beta"),
        "流动比率历史变化情况":company_annual_currentRatio,
        "每股对应销售额历史变化情况":company_annual_salesPerShare,
        "净利润率历史变化情况":company_annual_netMargin
    }

# 定义获取公司内部人士增/减持股票的函数(每次调用最多不能超过100笔交易)
def get_stock_inside_transactions(symbol,str_time,end_time):
    stock_inside_transactions=finnhub_client.stock_insider_transactions(symbol,str_time,end_time)
    all_inside_transactions_data=[]
    data=stock_inside_transactions.get("data") or []
    for i in range(len(data)):
        inside_transactions_data={
            "股票代码":stock_inside_transactions.get("symbol"),
            "交易人姓名":data[i].get("name"),
            "交易后持有的股份":data[i].get("share"),
            "相较于上次披露，股份变化(正数表示增持，负数表示减持)":data[i].get("change"),
            "提交日期":data[i].get("filingDate"),
            "交易日期":data[i].get("transactionDate"),
            "交易代码":data[i].get("transactionCode"),
            "平均交易价格":data[i].get("transactionPrice"),
        }
        all_inside_transactions_data.append(inside_transactions_data)
    return all_inside_transactions_data

# 获取已报告的财务数据
def get_financials_reported(symbol,freq_time):
    financials_reported=finnhub_client.financials_reported(symbol=symbol,freq=freq_time)
    financial_reported_details={
        "股票代码":financials_reported.get("symbol"),
        "对应的CIK编码为":financials_reported.get("cik"),
        "具体的财务数据如下":financials_reported.get("data")
    }
    return financial_reported_details

# 获取上市公司在SEC备案文件(一次最多不超过250份)
def get_stock_filings(symbol,str_time,end_time):
    stock_filings=finnhub_client.filings(symbol=symbol,_from=str_time,to=end_time)
    return stock_filings

Tool_Schema = [
    {
        "type": "function",
        "function": {
            "name": "get_macro_economic_data",
            "description": (
                "查询美国宏观经济概览，包括汇率、利率、就业、通胀和GDP。"
                "涉及多次FRED请求，各指标日期可能不同。"
            ),
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_stock_profile",
            "description": "查询美股公司的名称、行业、上市日期、市值和官网等基本资料",
            "parameters": {
                "type": "object",
                "properties": {
                    "symbol": {
                        "type": "string",
                        "description": "美股代码，例如AAPL、MSFT、NVDA"
                    }
                },
                "required": ["symbol"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_real_time_data",
            "description": (
                "查询美股最新可得报价，包括最新价、开盘价、"
                "最高价、最低价、前收盘价和数据时间。"
                "不要仅根据工具名宣称数据实时。"
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "symbol": {
                        "type": "string",
                        "description": "美股代码，例如AAPL、MSFT、NVDA"
                    }
                },
                "required": ["symbol"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_company_news",
            "description": "查询指定美股公司在日期范围内的新闻",
            "parameters": {
                "type": "object",
                "properties": {
                    "symbol": {
                        "type": "string",
                        "description": "美股代码，例如AAPL"
                    },
                    "str_time": {
                        "type": "string",
                        "description": "开始日期，格式YYYY-MM-DD"
                    },
                    "end_time": {
                        "type": "string",
                        "description": "结束日期，格式YYYY-MM-DD"
                    }
                },
                "required": ["symbol", "str_time", "end_time"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_company_peers",
            "description": "查询公司的候选同行股票代码列表，不直接返回财务对比",
            "parameters": {
                "type": "object",
                "properties": {
                    "symbol": {
                        "type": "string",
                        "description": "美股代码，例如AAPL"
                    }
                },
                "required": ["symbol"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_earnings_calendar",
            "description": (
                "查询指定公司的财报日历。"
                "当前函数只返回日期范围内的第一条记录。"
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "str_time": {
                        "type": "string",
                        "description": "开始日期，格式YYYY-MM-DD"
                    },
                    "end_time": {
                        "type": "string",
                        "description": "结束日期，格式YYYY-MM-DD"
                    },
                    "symbol": {
                        "type": "string",
                        "description": "美股代码，例如AAPL"
                    }
                },
                "required": ["str_time", "end_time", "symbol"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_specific_time_period_earings_calendar",
            "description": (
                "查询日期范围内不限定股票代码的财报日历。"
                "用于多家公司财报事件概览，返回结果可能较多。"
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "str_time": {
                        "type": "string",
                        "description": "开始日期，格式YYYY-MM-DD"
                    },
                    "end_time": {
                        "type": "string",
                        "description": "结束日期，格式YYYY-MM-DD"
                    }
                },
                "required": ["str_time", "end_time"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_company_basic_financials",
            "description": "查询一家公司的基本财务指标和部分年度指标序列",
            "parameters": {
                "type": "object",
                "properties": {
                    "symbol_1": {
                        "type": "string",
                        "description": "美股代码，例如AAPL"
                    },
                    "symbol_2": {
                        "type": "string",
                        "description": "指标范围，固定填写all；不是第二只股票",
                        "enum": ["all"]
                    }
                },
                "required": ["symbol_1", "symbol_2"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_stock_inside_transactions",
            "description": (
                "查询公司内部人士在日期范围内的交易披露。"
                "需区分增持、减持及其他交易类型。"
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "symbol": {
                        "type": "string",
                        "description": "美股代码，例如AAPL"
                    },
                    "str_time": {
                        "type": "string",
                        "description": "开始日期，格式YYYY-MM-DD"
                    },
                    "end_time": {
                        "type": "string",
                        "description": "结束日期，格式YYYY-MM-DD"
                    }
                },
                "required": ["symbol", "str_time", "end_time"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_financials_reported",
            "description": "查询公司已披露的年度或季度财务报表数据，结果可能较大",
            "parameters": {
                "type": "object",
                "properties": {
                    "symbol": {
                        "type": "string",
                        "description": "美股代码，例如AAPL"
                    },
                    "freq_time": {
                        "type": "string",
                        "description": "报表频率：annual为年度，quarterly为季度",
                        "enum": ["annual", "quarterly"]
                    }
                },
                "required": ["symbol", "freq_time"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_stock_filings",
            "description": (
                "查询公司在日期范围内的SEC申报记录。"
                "返回记录或链接，不代表已经读取文件正文。"
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "symbol": {
                        "type": "string",
                        "description": "美股代码，例如AAPL"
                    },
                    "str_time": {
                        "type": "string",
                        "description": "开始日期，格式YYYY-MM-DD"
                    },
                    "end_time": {
                        "type": "string",
                        "description": "结束日期，格式YYYY-MM-DD"
                    }
                },
                "required": ["symbol", "str_time", "end_time"],
                "additionalProperties": False
            }
        }
    }
]

# 保留你主循环原来使用的 TOOLS 名称
TOOLS = Tool_Schema

Registry = {
    "get_macro_economic_data": get_macro_economic_data,
    "get_stock_profile": get_stock_profile,
    "get_real_time_data": get_real_time_data,
    "get_company_news": get_company_news,
    "get_company_peers": get_company_peers,
    "get_earnings_calendar": get_earnings_calendar,
    "get_specific_time_period_earings_calendar":get_specific_time_period_earings_calendar,
    "get_company_basic_financials": get_company_basic_financials,
    "get_stock_inside_transactions": get_stock_inside_transactions,
    "get_financials_reported": get_financials_reported,
    "get_stock_filings": get_stock_filings
}

def run_tool(name, arguments):
    # 通过工具名称，找到真正的Python函数
    func = Registry.get(name)

    if func is None:
        return json.dumps({
            "error": "未知工具，请使用已提供的工具名称"
        }, ensure_ascii=False)

    if not isinstance(arguments, dict):
        return json.dumps({
            "error": "工具参数必须是字典"
        }, ensure_ascii=False)

    try:
        # 将参数字典展开，传给函数
        result = func(**arguments)

        # 转成字符串，供主循环回填到tool消息中
        return json.dumps(result, ensure_ascii=False)

    except Exception as e:
        # 不直接输出可能包含密钥或请求地址的原始异常
        return json.dumps({
            "error": "工具执行或结果转换失败",
            "error_type": type(e).__name__
        }, ensure_ascii=False)



# trace用来记录
trace=[]

def log(event_type,detail):
    trace.append({'step':len(trace)+1,'type':event_type,"detail":detail})

def show_trace():
    print("Trace回放")
    for e in trace:
        print(f"[{e['step']:02d}]{e['type']:12s}→{e['detail']}")
    print("="*60)

# 打印辅助函数
def print_json(title,obj):
    print(title)
    print(json.dumps(obj,ensure_ascii=False,indent=2))

# 演示数据
DEMO_TOOL_CALL={
    "id":"chatcmpl-demo-001",
    "object":"chat.completion",
    "created":1710000000,
    "model":MODEL,
    "choices":[{
        "index":0,
        "message":{
            "role":"assistant",
            "content":None,
            "tool_calls":[{
                "id":"call_demo_001",
                "type":"function",
                "function":{
                    "name":"get_stock_price",
                    "arguments":'{"stock_code":"600519"}'
                },
            }]
        },
        "finish_reason":"tool_calls",
    }],
    "usage":{"prompt_tokens":150,"completion_tokens":25,"total_tokens":175},
}

DEMO_FINAL_ANSWER={
    "id":"chatcmpl-demo-002",
    "object":"chat.completion",
    "created":1710000000,
    "model":MODEL,
    "choices":[{
        "index":0,
        "message":{
            "role":"assistant",
            "content":"600519的股票价格是519.5元"
        },
        "finish_reason":"stop"
    }],
    "usage":{"prompt_tokens":250,"completion_tokens":30,"total_tokens":280}
}

# 大脑函数 含缓存优化的payload组织
def call_llm(messages,tools=None):
    """
    大脑函数
    【缓存优化的关键】
    DeepSeek会缓存请求里的【公共前缀】。命中缓存的token更便宜。
    所以要：
    1.SOUL(system消息)放在messages最前面 -其永远不变
    2.对话历史放在SOUL后面 -每一轮都在变
    3.tools也是稳定的 -方面
    这样每轮请求，开头那段(SOUL+tools)都一样→缓存命中率高→省钱
    """
    api_key = API_KEY

    headers={
        "Authorization":f"Bearer {api_key}",
        "Content-Type":"application/json"
    }

    # payload的组织顺序就是缓存优化的体现
    # model(固定)→messages(SOUL开头)→tools
    payload={"model":MODEL,"messages":messages}
    if tools:
        payload["tools"]=tools

    print_json("发出去的payload",payload)

    if not api_key:
        print("演示模式：未检测到API KEY，展示官方真实结构示例")
        if messages[-1]["role"]=="tool":
            data=DEMO_FINAL_ANSWER
        else:
            data=DEMO_TOOL_CALL
    else:
        try:
            resp=requests.post(API_URL,headers=headers,json=payload,timeout=TIMEOUT_SECONDS)
            resp.raise_for_status()
            data=resp.json()
        except requests.RequestException as exc:
            raise RuntimeError(f"大模型 API 请求失败：{exc}") from exc

    print_json("收回来的data",data)
    return data["choices"][0]["message"]

# 主函数
def main():
    # 关键：用SOUL作为system消息(而不是随手写一句)
    # SOUL是稳定前缀、放最前面→缓存命中的基础
    messages=[{"role":"system","content":SOUL+
               "\n\n只有用户要求基本面分析时，才使用以下流程；"
               +"简单查询直接调用对应工具。\n\n"+SKILL}]

    print("===Agent阶段2：灵魂+技能+省钱基础===")
    print("输入trace回放：输入quit退出 \n")

    while True:
        user_input=input("用户输入：").strip()

        if user_input.lower()=="trace":
            show_trace()
            continue
        if user_input.lower() in ("quit","q","exit"):
            show_trace()
            print("再见")
            break

        log("user_input",user_input)
        messages.append({"role":"user","content":user_input})

        msg=call_llm(messages,tools=TOOLS)

        while msg.get("tool_calls"):
            tool_calls=msg["tool_calls"]
            messages.append({"role":"assistant","content":None,"tool_calls":tool_calls})

            for x in tool_calls:
                name=x["function"]["name"]
                args=json.loads(x["function"]["arguments"])
                log("tool_call",f"调用{name},参数{args}")
                result=run_tool(name,args)
                log("tool_result",result)
                print(f"[工具调用]{name},参数{args}")
                print(f"[工具调用]{result}")
                messages.append({"role":"tool","tool_call_id":x["id"],"content":result})

            msg=call_llm(messages,tools=TOOLS)

        reply=msg["content"]
        log("final_answer",reply)
        messages.append({"role":"assistant","content":reply})
        print(f"\n 大模型的回答:{reply}\n")

if __name__=="__main__":
    main()
