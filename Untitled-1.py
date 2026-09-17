# 但是创建Path对象并不意味着已经读取PDF，甚至不保证这个文件一定存在。PDF_pages空列表用来存放之后整理出的“页码+文字”。
# pdfplumber.open(PDF_path)打开地址指向的文件，得到一个PDF对象。 pdf.pages取出pdf这个对象的页面列表。
# for page_number,page in enumerate(pdf.pages,start=1):第一轮for循环输出的是(1,第一页对象)
# page.extract_text()获取页面内容，返回字符串内容。
# 接着是search_pdf函数，接收参数为query，query是大模型简短的关键词，比如说“止损/平仓/止盈/头寸”等。
# 首先将keywords小写且.split()方法将字符串拆成列表，接着搞一个空列表叫results。
# 接着对于PDF_pages里面的元素(也就是字典)，page["text"]赋给变量text。
# 接着是text.lower().count(word) for word in keywords，意思是对于keyowrds里面的元素，.count()方法计算其在小写的text内容里面出现的次数
# 外面再包裹一个sum函数，同来统计不同关键词在该页面中一共出现的次数。
# 如果score大于0，弄一个字典添加到空列表results里面，字典的元素包括页码page，内容text，不同关键词出现的总次数score。
# 接着使用.sort()方法对results按照score关键词求和数从大到小进行排序。
# 最后search_PDF函数返回字典，其中PDF_path.name表示该Path对象的名字，"results"对应的value选取整个results列表前4个元素。
# 然后就是手打的3个字符串，我理解也是给大模型看的：告诉大模型首先从第一页开始计算页码，然后可能跟书中标注的页码冲突，并且说明了仅仅提取文字，未识别到图片。
# 接着就是给大模型看的工具函数调用说明Tool_Schema。
# 然后把search_pdf这个功能函数也通过append方法添加进去。接着搞一个字典Registry。
# 接着是run_tool函数，接收name和arguments2个参数，如果传入的name找不到对应的func，报错。
# 如果传入run_tool函数的arguments不是dict，报错arguments必须是dict。
# 使用**解包操作符将arguments输进func函数里面，得到结果result。
# 最终run_tool函数返回result。
# 接着还是像之前一样：搞一个空列表叫trace，一个log函数、show_trace函数，再制作一个print_json辅助函数
# 接着写的是DEMO_TOOL_CALL和DEMO_FINAL_ANSWER两个模拟大模型返回function calling和输出最终答案。
# 以DeepSeek为例，其"id"返回的字符串长度为36。"object"确实写的是"chat.completion","created"也写的是Unix时间。
# 但是像我其实塞进requests.post()里面的是"deepseek-v4.1-flash-expires-on-0910"，但实际其响应的"model"是"deepseek-flash",
# "choices"里面除了"index"/"message"/"finish_reason"外还多了一个"logprobs"，你可以理解为大模型生成内容的自信程度吧？以及"reasoning_content"，
# 然后"usage"里面更加细分，包括了"prompt_cache_hit_tokens"和"prompt_cache_miss_tokens"，可用于计算缓存命中率。
# 然后DeepSeek真实返回的"system_fingerprint"，表示后端配置指纹
# 接着就是新增的hide_api_keys函数，接收text作为参数。里面有一个for循环，如果大模型的API KEY、finnhub的API KEY、FRED的API KEY逐个进行检查。
# text=text.replace(key,"[密钥已隐藏]")意味着将key替换为[密钥已隐藏]。
# 然后我看了一下，在call_llm函数中，当requests.post()方法将大模型返回的内容赋给resp变量时，还有一个resp.ok判断请求是否成功。接着送进hide_api_keys()里面的参数是resp.text。
# .ok和.text是resp自带的属性。然后就是call_llm函数，还是接收messages和tools2个参数，其中tools没有的话默认为None。首先将大模型API_KEY赋给api_key变量。
# 如果不为空的话，就是requests.post将API_URL、headers、json、timeout打包发送到大模型远程服务器里去。如果resp.ok为None，将resp.status_code属性打印出来，同时将上面提到的hide_api_keys(resp.text)打印出来
# 然后是make_system_message()函数，函数里首先定义了一个空列表catalog_line，然后在SKILL_CATALOG.items()里面开启for循环，.items()遍历外层字典的key和value。按照上面的SKILL_CATALOG内容，name="us-equity-fundamentals",info={"description":xxx,"path":xxx}
# 接下来我也没看懂:"\n".join(catalog_lines)，目前SKILL_CATALOG只有一个元素，.join()方法作用是拼接/n+字符串
# 然后return一个字典，字典里面是似乎是在模拟Agent系统提示词？"content"里面soul拼接字符串再拼接catalog_text字符串，然后又拼接了几句话。
# 然后就是本会话历史已经包含该技能正文时，可以直接沿用，无需重复读取——我理解就是如果之前的聊天内容里面已经有了比如甲SKILL的说明及用法，就不需要重复让大模型去function calling。
# 接着才是read_skill()函数，接收skill_name作为参数。首先是获取SKILL_CATALOG里面的skill_name对应的value，并将value赋给info变量，这里我们知道info变量是一个字典。
# list(SKILL_CATALOG)得到所有key组成的列表，["us-equity-fundamentals"]
# 接着是新增的会话保存与恢复函数。首先是SESSION_DIR存放的是PROJECR_DIR拼接"sessions",我实际找到了，是D:\codex-test\hands_on_AI_Agent\sessions文件
# SESSION_DIR是Path对象 SESSION_FILE是Path对象。
# 然后就是save_session函数，接收参数messages。首先是SESSION_DIR表示D:\codex-test\hands_on_AI_Agent\sessions，这里.mkdir(exist_ok=True)表示创建这个目录，如果目录已经存在，因为“已经存在”而报错，但仍可能因权限不足等原因失败
# json.dumps()将messages内容从python列表转换为字符串，indent=2表示2个缩进。
# text.replace()是字符串内容替换，temporary_file.replace()是文件移动/替换。
# 接着是load_session()函数，.exist()方法返回布尔值。

# SESSION_FILE.exists()返回布尔值。即如果D:\codex-test\hands_on_AI_Agent\sessions\current.json存在，那么在用户正式输入前提示“发现上次会话，输入y恢复，其他输入开始新会话:”
# 如果用户输入了y，即choices=="y"，load_session()函数返回messages并将其赋给变量restored。如果resotred为空，直接返回？
# 如果为空，将restored赋给变量messages。然后打印，已恢复xx条消息。
# 如果用户输入的内容不是"y"，打印"新会话下一次保存时会替换旧会话"。如果SESSION_FILE文件不存在，
# while True开启持续循环以便用户随时能够继续与大模型对话。使用user_input获取用户输入，如果user_input为空，continue这里的意思是跳过剩下的循环里的内容，直接开启下一次用户输入的循环
# 将用户输入小写赋给command变量，如果用户输入的是"trace",直接show_trace，跳过循环里接下来的部分。如果用户输入的是"/save",调用save_session保存对话，并继续continue跳过剩余部分。
# 如果用户输入的是“/load”，将load_session()也就是return得到的messages赋给变量restored，并且如果messages不为空的话，再将restored赋给messages。打印"会话已恢复"。
# 接着如果用户输入的command是quit/q/exit这三个字符串里的其中之一，接着调用save_session(messages)打印“已保存，再见”break结束while循环，执行了break就不会执行while。
# 接着获取messages的长度并将其赋给round_start。接着使用log函数进行记录，然后往messages里面添加用户的输入内容。调用call_llm函数并将其返回给变量msg。
# 当msg对应"tool_calls"有value时，将msg["tool_calls"]赋给变量tool_call。然后接着将msg直接添加到messages里面。
# 接着开始tool_calls的for循环，首先获取function calling里工具函数的名字name，然后将里面的参数通过json.loads转换为python字典args？
# 使用log函数进行记录。然后调用run_tool函数得到工具函数调用结果result，继续使用log函数进行记录。接着打印工具函数调用名称。

# 但是为什么是直接del messages[round_start:]是撤销这一轮追加的消息，删除下标从round_start开始直到末尾的元素。原因是：这一轮没有完成，先恢复上一轮成功结束时的状态，否则下次输入新问题时，可能带着未完成的工具链。
# 然后打印本轮未完成，已撤回本轮消息，错误类型:",type(error)我理解是错误类型，__name__是类名字字符串比如RuntimeError


import os
from dotenv import load_dotenv
import requests
import json
from pathlib import Path
import finnhub
from fredapi import Fred

import datetime
import math
import pandas as pd
import pdfplumber

# 常量
MODEL="deepseek-flash"
API_URL="https://api.deepseek.com/chat/completions"
TIMEOUT_SECONDS=90

load_dotenv()
API_KEY=os.getenv("MODEL_API_KEY")
finnhub_api_key=os.getenv("FINNHUB_API_KEY")
finnhub_client=finnhub.Client(api_key=finnhub_api_key)
fred_api_key=os.getenv("FRED_API_KEY")
fred_client=Fred(api_key=fred_api_key)

PROJECT_DIR=Path(__file__).resolve().parent

SOUL=(PROJECT_DIR/"SOUL.md").read_text(encoding="utf-8")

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

PDF_path=Path(r"C:\Users\ROG\OneDrive\Desktop\原版海龟交易法则.pdf")
# 程序启动时读一次PDF，按页保存文字
# 注意：保存在python内存，不代表已经全部发给大模型

PDF_pages=[]
with pdfplumber.open(PDF_path) as pdf:
    for page_number,page in enumerate(pdf.pages,start=1):
        text=page.extract_text() or ""

        if text.strip():
            PDF_pages.append({
                "page":page_number,
                "text":text
            })

def search_pdf(query):
    # 模型传入简短关键词，例如“止损”或“头寸 规模”
    keywords=query.lower().split()
    if not keywords:
        return {"error":"请提供检索关键词"}
    results=[]

    for page in PDF_pages:
        text=page['text']

        score=sum(text.lower().count(word) for word in keywords)
        if score >0:
            results.append({"page":page["page"],"text":text,"score":score})

    results.sort(key=lambda item:item["score"],reverse=True)

    return {
        "source":PDF_path.name,
        "results":results[:4],
        "note":(
            "页码为PDF文件页序，从封面算第1页",
            "不一定等于书上印刷页码",
            "仅提取文字，未识别图片，没有命中不代表书中没有"
        )
    }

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

Tool_Schema.append({
    "type":"function",
    "function":{
        "name":"search_pdf",
        "description":"检索《原版海龟交易法则》PDF中的文字，返回相关页面原文和页码，用户询问这本书的规则、头寸、入市、止损、推出等内容时使用。请提炼简短关键词，不要把整句问题作为关键词，多个关键词用空格隔开，例如头寸、规模",
        "parameters":{
            "type":"object",
            "properties":{
                "query":{
                    "type":"string",
                    "description":"检索关键词，例如：止损"
                }
            },
            "required":["query"],
            "additionalProperties":False
        }
    }
})

TOOLS=Tool_Schema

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
    "get_stock_filings": get_stock_filings,
    "search_pdf":search_pdf
}

def run_tool(name,arguments):
    # 通过工具名称name，找到真正的python函数
    func=Registry.get(name)

    if func is None:
        return json.dumps({
            "error":"未知工具，请使用已提供的工具名称。"
        })
    if not isinstance(arguments,dict):
        return json.dumps({
            "error":"工具参数必须是字典"
        })

    try:
        # 将参数字典展开，传给函数
        result=func(**arguments)

        # 转成字符串，供主循环回填到tool消息中
        return json.dumps(result,ensure_ascii=False)
    except Exception as e:
        # 不直接输出可能包含密钥或请求地址的原始异常
        return json.dumps({
            "error":"工具执行或结果转换失败",
            "error_type":type(e).__name__
        })

# trace用来记录
trace=[]

def log(event_type,detail):
    trace.append({'step':len(trace)+1,'type':event_type,'detail':detail})

def show_trace():
    print("Trace回放")
    for e in trace:
        print(f"[{e['step']:02d}]{e['type']:12s}→{e['detail']}")
    print("="*60)

# 打印辅助函数
def print_json(title,obj):
    print(title)
    print(json.dumps(obj,ensure_ascii=False,indent=2))

# 演示数据   data["choices"][0]["message"]
DEMO_TOOL_CALL={
    "id":"chatcmpl-demo-001",
    "object":"chat.completion",
    "created":1710000000,
    "model":MODEL,
    "choices":[{
        "index":0,# 你当前每次只接收1个候选回答，所以看到的通常都是0
        "message":{# "message"里面的内容计completion_tokens，用户发的message+sOUL.md/.skill.md计prompt_tokens
            "role":"assistant",
            "content":None,
            "tool_calls":[{# 大模型返回几个工具调用，tool_calls列表里面就有几个字典元素
                "id":"call_demo_001",
                "type":"function",
                "function":{
                    "name":"get_stock_price",
                    "arguments":'{"stock_code":"600519"}'# 当用户询问“请为我查询600519的价格”时，大模型会从这句话里面抽取出股票代码600519作为stock_code的参数
                },
            }]
        },
        "finish_reason":"tool_calls",# finish_reason主要有4种：stop/tool_calls/length/content_filter
    }],
    "usage":{"prompt_tokens":150,"completion_tokens":25,"total_tokens":175},
    # "usage"里面的prompt_tokens、completion_tokens、total_tokens都是普通统计，不包含缓存拆分，
    # 要计算缓存命中率还需要prompt_cache_hit_tokens命中缓存的输入token和prompt_cache_miss_tokens未命中缓存的输入tokens
    # DeepSeek服务器把你prompt的开头部分(前缀)算过一次后“存起来”，下次如果开头一样，就直接复用上次的计算结果，不用重新算。省了GPU算力，所以打折。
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

# 【新增】错误输出的小辅助函数：只遮蔽已配置的密钥，不改变原始错误。
# HTTP响应或异常有时会回显请求内容，因此不直接打印headers或密钥。
def hide_api_keys(text):
    for key in (API_KEY, finnhub_api_key, fred_api_key):
        if key:
            text = text.replace(key, "[密钥已隐藏]")
    return text

# 大脑函数
def call_llm(messages,tools=None):
    api_key=API_KEY

    headers={
        "Authorization":f"Bearer {api_key}",
        "Content-Type":"application/json"
    }# Authorization身份凭证，Content-Type说明请求体格式

    payload={"model":MODEL,"messages":messages}
    if tools:
        payload["tools"]=tools

    print_json("发出去的payload",payload)

    if not api_key:
        print("演示模式：未检测到API KEY，展示官方真实结构示例")
        if messages[-1]["role"]=="tool":
            data=DEMO_TOOL_CALL
        else:
            data=DEMO_FINAL_ANSWER
    else:
        try:
            resp=requests.post(API_URL,headers=headers,json=payload,timeout=TIMEOUT_SECONDS)
            # 【新增】服务端拒绝请求时，先显示状态码与原因，再抛出异常。
            # 原先只看到RuntimeError，无法区分模型名、鉴权或其他请求问题。
            if not resp.ok:
                print("HTTP状态码:", resp.status_code)
                print("服务端返回:", hide_api_keys(resp.text))
            resp.raise_for_status()
            data=resp.json()
        except requests.RequestException as e:
            raise RuntimeError(f"大模型API请求失败:{e}") from e
    print_json("收回来的data",data)
    return data["choices"][0]["message"]

# 【新增】：技能目录、按需读取与工具注册
# 目录只记录名称、用途和文件位置：此时没有读取skill正文
# 如果只有一个skill，用普通字典就够了，不需要学习目录扫描或YAML解析
SKILL_CATALOG={
    "us-equity-fundamentals":{
        "description":"用于深入分析美股公司的基本面：单独查报价、新闻或解释概念时不用。",
        "path":PROJECT_DIR/"fundamental_analysis.skill.md"
        # /在这里表示把文件名拼接到文件夹路径后面
    }
}

def make_system_message():
    # 每次新建会话时，只把SOUL、使用规则和skill的目录交给模型
    # 原先SOUL+SKILL的全文拼接删除掉，以达到按需加载的目的
    catalog_lines=[]
    for name,info in SKILL_CATALOG.items():
        catalog_lines.append(name+":"+info["description"])

    # join把多行列表用换行符连接成一个字符串
    catalog_text="\n".join(catalog_lines)
    return{
        "role":"system",
        "content":SOUL+"\n\n可用技能目录:\n"+catalog_text
        +"\n 需要基本面分析时，先调用 read_skill 读取对应方法，再按方法开展分析。"
        +"\n 本会话历史已经包含该技能正文时，可以直接沿用，无需重复读取。"
        +"\n read_skill 返回开发者维护的方法文件，其他工具资料仍只作为证据"
    }

def read_skill(skill_name):
    info=SKILL_CATALOG.get(skill_name)
    if info is None:
        return {"ok":False,"error":"没有这个技能","available":list(SKILL_CATALOG)}
    try:
        # 只有执行到这里，才真正打开文件、读取正文
        content=info["path"].read_text(encoding="utf-8")
    except (OSError,UnicodeError):
        return {"ok":False,"error":"技能文件不存在、无法读取或不是UTF-8编码"}

    # 返回字典：原来的run_tool会用json.dumps转为字符串
    # 原主循环再把字符串放进 role=tool 消息，模型才真正看到正文
    return {"ok":True,"skill_name":skill_name,"content":content}


# 【新增】：读取技能的工具
READ_SKILL_SCHEMA={
    "type":"function",
    "function":{
        "name":"read_skill",
        "description":"读取技能目录中的完整操作方法，需要基本面分析且历史未加载该技能时使用。",
        "parameters":{
            "type":"object",
            "properties":{
                "skill_name":{
                    "type":"string",
                    "description":"技能目录中的名称",
                    "enum":list(SKILL_CATALOG),
                }
            },
            "required":["skill_name"],
            "additionalProperties":False,
        },
    },
}

TOOLS.append(READ_SKILL_SCHEMA)
Registry["read_skill"]=read_skill


# 【新增】会话保存与恢复函数
# 目前只管理一个文件，不引入会话列表、数据库和复杂命名
SESSION_DIR=PROJECT_DIR/"sessions"
SESSION_FILE=SESSION_DIR/"current.json"

def save_session(messages):
    # 一个完整回合结束后调用本函数
    # 工具循环中途不要保存：assistant发起的工具调用可能还没有全部结果
    try:
        # exist_ok=True 表示文件夹已有时不报错
        SESSION_DIR.mkdir(exist_ok=True)
        text=json.dumps(messages,ensure_ascii=False,indent=2)

        # 先写临时文件，再替换正式文件；减少写到一半留下损坏JSON的机会
        # 这是单进程版，不支持2个程序同时写同一个会话
        temporary_file=SESSION_DIR/"current.tmp"
        temporary_file.write_text(text,encoding="utf-8")
        temporary_file.replace(SESSION_FILE)
    except (OSError,TypeError,ValueError):
        print("会话保存失败，请检查目录权限或消息格式")
        return False
    return True

def load_session():
    # None表示没有恢复成功，不自动覆盖磁盘上的旧文件
    if not SESSION_FILE.exists():
        print("没有找到已保存的会话")
        return None

    try:
        text=SESSION_FILE.read_text(encoding="utf-8")
        messages=json.loads(text)
    # 【修改】JSONDecodeError才是JSON解析失败的异常；JSONDecoder是解析器类。
    except(OSError,UnicodeError,json.JSONDecodeError):
        print("会话读取失败：文件无法读取或JSON格式已损坏；原文件保留")
        return None

    # 下面是基础格式检查，不是完整的聊天协议校验器
    # 当前只恢复本程序保存的完整回合，不拿任何外部JSON当会话
    if not isinstance(messages,list) or not messages:
        print("会话必须是非空的消息列表")
        return None
    for x in messages:
        if not isinstance(x,dict):
            print("每条消息都必须是字典")
            return None
        if x.get("role") not in ("system","user","assistant","tool"):
            print("消息角色无效")
            return None
        if "content" not in x:
            print("消息缺少content字段")
            return None

    if messages[0].get("role")!="system":
        print("第一条消息应当是system消息")
        return None

    # 系统消息单独存在表示新会话，否则必须会以最终assistant回答结束
    last=messages[-1]
    if len(messages) > 1 and (
        last.get("role") !="assistant" or last.get("tool_calls")
    ):
        print("这份会话没有停在完整回答之后，暂不恢复")
        return None

    # 【新增】检查通过后，把消息列表交还调用者。
    # 缺少return时，Python默认返回None，主程序会误以为恢复失败。
    return messages

# 修改：已整合新增功能的完整主循环
def main():
    messages=[make_system_message()]

    # 主动选择恢复，避免你以为是新对话，实际却带着上一次的上下文
    if SESSION_FILE.exists():
        choice=input("发现上次会话，输入y恢复，其他输入开始新会话:").strip().lower()
        if choice=="y":
            restored=load_session()
            if restored is None:
                # 读文件时停止，避免下一次自动保存覆盖待排查文件
                return
            messages=restored
            print("已恢复",len(messages),"条消息(包含系统和工具消息)。")
        else:
            print("新会话下一次保存时会替换旧会话")
    print("输入 /save 保存，/load 恢复，trace查看本次运行日志，quit保存并退出")

    while True:
        user_input=input("用户输入:").strip()
        if not user_input:
            continue # 空输入不调用模型

        command=user_input.lower()
        if command=="trace":
            show_trace()
            continue
        if command=="/save":
            if save_session(messages):
                print("会话已保存")
            continue
        if command=="/load":
            restored=load_session()
            if restored is not None:
                messages=restored
                print("会话已恢复")
            continue
        if command in ("quit","q","exit"):
            if save_session(messages):
                print("已保存，再见")
                break
            # 保存失败留在程序里，方便重试
            continue

        # 记录本轮前的长度，失败时删掉未完成回合，防止保存半截工具链
        # 这里安全是因为本轮只追加消息，没有修改旧消息的内容
        round_start=len(messages)
        try:
            log("user_input",user_input)
            messages.append({"role":"user","content":user_input})
            msg=call_llm(messages,tools=TOOLS)

            while msg.get("tool_calls"):
                tool_calls=msg["tool_calls"]
                # 保留模型消息的附加字段，例如返回的reasoning_content
                # role=assistant和tool_calls中的调用ID需要与后面的tool结果配对
                messages.append(msg)

                for call in tool_calls:
                    name=call["function"]["name"]
                    args=json.loads(call["function"]["arguments"])
                    log("tool_call",f"调用{name},参数{args}")
                    result=run_tool(name,args)
                    log("tool_result",result)
                    print(f"[工具调用]{name}")
                    messages.append({
                        'role':"tool",
                        "tool_call_id":call["id"],
                        "content":result
                    })
                msg=call_llm(messages,tools=TOOLS)

            reply=msg.get("content") or ""
            messages.append(msg)
            log("final_answer",reply)
            print("大模型的回答是：",reply)
        except (Exception,KeyboardInterrupt) as error:
            # 目前在回合边界统一处理失败，不是自动重试机制
            # Ctrl+C中断本轮后也返回输入位置
            del messages[round_start:]
            print("本轮未完成，已撤回本轮消息，错误类型:",type(error).__name__)
            # 【新增】类型只是错误名称；详情才包含导致失败的具体原因。
            # 显示前遮蔽本程序的密钥，避免异常文本意外带出凭证。
            print("错误详情:", hide_api_keys(str(error)))
            continue

        # 自动保存放在工具循环全部结束，最终回答已加入messages之后
        if save_session(messages):
            print("会话已自动保存")

if __name__=="__main__":
    main()
