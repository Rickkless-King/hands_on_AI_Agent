# 总结一下目前的agent:
# 首先还是import包括os、requests、json，然后想要os.getenv()，得先 from dotenv，然后再load_dotenv()加载本地的环境变量？
# from pathlib import Path，这个我理解是为了获取本地的其他文件，比如SOUL.md、fundamental_analysis.skill.md。
# finnhub和fredapi是为了获取Finnhub和FRED里面关于美国宏观经济数据以及美国股票数据。
# import pdfplumber是为了解析那本PDF书籍
# 目前没有看到需要用到datetime/math/pandas的地方
# 首先还是在开头写好常量，后续这样修改好修改一点
# 我不是很懂有时候需要load_dotenv()才能获取环境变量，有时候又不需要？
# 这个PROJECT_DIR = Path(__file__).resolve().parent 我理解是获取同一个文件夹下的其他文件的方式？因为python里面区分A文件夹和B文件夹的方式是，如果目前在B文件夹而想要引用A文件夹里面的内容，就得from A import xxx，同时A文件夹里面还会有一个__pycache__的空文件进行区分？
# .parent()只限定了在当前文件Untitled-1.py的父文件夹里面去寻找？
# 寻找到了SOUL.md及fundamental_analysis.skill.md后，使用.read_text()方法读取相关内容，encoding=utf-8意味着转换为utf-8格式的内容？并将内容分别赋值给SOUL和SKILL变量?所以此时SOUL和SKILL这两个变量里面就是字符串？
# 然后就是开始定义具体的工具函数：1.read_fred_series接收参数series_id和observation_start。
# 包括fred_previous_value接收series和months参数。fred_yoy接收series参数，目前看到这里我其实不知道这三个参数的作用是什么？
# 接着是get_macro_economic_data()函数，返回包含汇率、利率、通胀和GDP在内不同数据的字典。
# 然后是get_stock_profile(symbol)函数，接收股票代码作为输入参数，返回包含名称、行业、ipo时间、币种、来源、市值、官网、描述在内的字典。
# 接着是get_real_time_data(symbol)函数，接收股票代码作为输入参数，返回最新获取价格、当日最高价/最低价、开盘价、以及前一个交易日的收盘价，包括上述数据更新的时间。
# 然后就是get_company_news获取symbol公司从str_time到end_time时间段内的公司新闻。
# get_company_peers获取symbol公司的竞争对手。get_earning_calendar获取symbol公司从str_time到end_time之间的营收情况，具体来看，包括股票代码、报告区间、财报发布时间、预计营收、实际营收、预期EPS、实际EPS和发布时间。
# get_specific_time_period_earnings_calendar获取str_time和end_time之间的数据，这个函数会返回特定时间段之内所有披露财报的公司的相关数据。
# get_company_basic_financials(symbol_1,symbol_2)，光看这个函数名称，其实不太理解为什么其需要symbol_1和symbol_2这两个参数。
# 然后这个函数返回股票代码、本次输出数据范围、最近10个交易日平均交易量、52周最高、52周最低、52周最低点发生日期、基于过去52周每日收盘价计算的价格回报率。
# Beta系数、流动比率历史变化情况、每股对应销售额历史变化情况、净利润历史变化情况。
# get_stock_inside_transactions获取在特定日期内symbol公司内部人士增持/减持股票情况，返回包括股票代码、交易人姓名、交易后持有的股份、相较于上一次披露，股份变化情况，提交日期、交易日期、交易代码、平均交易价格等信息的字典
# get_financials_reported获取已报告的财务数据，symbol我理解是股票代码，但是这里freq_time指的是什么？然后返回股票代码、对应的CIK编码和具体的财务数据。
# get_stock_fillings获取symbol公司在str_time和end_time期间在SEC备案文件。
# 接着就是PDF_path，我理解这里Path()方法获取的内容是字符串？
# 然后定义了一个PDF_pages空列表，with pdfplumber.open(PDF_path) as pdf这个函数我都没看懂，我猜一下：首先是从第一页开始使用for循环，
# 用.extract_text()方法获取pdf里面的内容并存放在text变量里面，page_number从1开始计数，
# 然后将每一页的内容连同页码一同添加到PDF_pages这个空列表里面。
# 除了将pdf内容连同页码一同添加到PDF_pages这个空列表里面外，还定义了一个search_pdf的函数，接收参数query，
# 后续通过.append()方法将search_pdf功能函数添加到tool schema工具函数调用说明里面。其中说明了参数为query，是检索关键词，例如“止损”，
# 结合其description描述，我理解就是当用户的问题涉及《原版海龟交易法则》这本书的内容且问题里带有“止损”这样的字眼时，大模型返回function calling时，其参数为query(比如说“止损”)。
# 继续返回search_pdf函数，query.lower()我理解是无关大小写统一变成小写,但.split()方法什么意思我不太清楚，
# 如果not keywords为True，说keywords是空的，就报错。如果keywords不为空的话，results变量里装一个空列表，
# PDF_pages列表里面装的是字典元素，然后又把文本内容拿出来赋给变量text，
# 接着看外层的score=sum()，这是一个求和函数，即刚才拿出来text内容通过.lower()方法变为小写，但是.count(word) for word in keywors 我理解这里是一个推导式。
# 但是这里又有之前.split()方法的问题了，大模型传入的query如果就是“止损”这样精简的字样，那么.split()方法有什么用？
# 还有就是如果query就是一个词比如说“止损”的话，那么for word in keywords这种循环似乎也没有意义了吧？所以我还是需要你告诉我keywords究竟是什么？
# 如果求和的结果score大于0，表示keywords出现不止一次？然后通过.append()方法构造一个列表，列表里面的元素是字典，字典的构成包括页码数page、内容text和score出现次数。
# 这results.sort()我是没看懂，key=lambda item:item["score"]我也没有看懂，reverse=True是什么意思呢？
# 最终，search_pdf函数返回的是PDF_path，我理解这不是返回一个字符串吗？.name是什么意思？
# results[：4]不是取到倒数第四个吗？然后你搞一段note的字典，里面写三句话是啥意思？
# 接着就是在tool schema里面写好工具函数调用说明，写好Registry，将字符串转换为真正的工具函数。
# 但是在run_tool函数里面，又有一个我看不懂的地方了：一般来说func is None，直接return 错误就行了，为什么还要json.dumps()呢？
# 接着 isinstance(arguments,dict)我理解判断arguments是否为dict类型，即是否为字典类型？
# result=func(**arguments)是解包操作，获取的结果不是本来也是python字典吗？为什么还return json.dumps()感觉好像是python字典转换为了json字符串？
# try except里面的e写的太复杂了，直接return f"失败原因是{e}"不就行了吗？
# trace、log、show_trace这些不变，还是没太懂这个print_json函数
# DEMO_TOOL_CALL和DEMO_FINAL_ANSWER这两个字典不说了，就是给我看结构的，我大概都懂了
# 然后就是call_llm函数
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
import pdfplumber

# 常量
MODEL = "deepseek-v4.1-flash-expires-on-0910"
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

PDF_path=Path(r"C:\Users\ROG\OneDrive\Desktop\原版海龟交易法则.pdf")
# 程序启动时读一次PDF，按页保存文字。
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
    # 模型传入简短关键词，例如"止损”或“头寸 规模"
    keywords=query.lower().split()
    if not keywords:
        return {"error":"请提供检索关键词"}
    results=[]

    for page in PDF_pages:
        text=page['text']

        # 关键词出现次数越多，暂时认为这一页越相关
        score=sum(
            text.lower().count(word)
            for word in keywords
        )
        if score >0:
            results.append({
                "page":page["page"],
                "text":text,
                "score":score
            })
    results.sort(
        key=lambda item :item["score"],
        reverse=True
    )
    # 只把最相关的页面返回给模型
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
    "get_stock_filings": get_stock_filings,
    "search_pdf":search_pdf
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
    }# Authorization身份凭证，Content-Type说明请求体格式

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
