"""Application configuration."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

def _detect_project_root() -> Path:
    candidate = Path(__file__).resolve().parents[2]
    if (candidate / "data").exists() or (candidate / "frontend").exists():
        return candidate
    return Path.cwd()


PROJECT_ROOT = _detect_project_root()
DATA_DIR = Path(os.environ.get("VALUATION_DATA_DIR", str(PROJECT_ROOT / "data")))
SEED_DIR = DATA_DIR / "seed"
DB_PATH = Path(os.environ.get("VALUATION_DB_PATH", str(DATA_DIR / "valuation.db")))
STATIC_DIST_DIR = Path(
    os.environ.get("VALUATION_FRONTEND_DIST", str(PROJECT_ROOT / "frontend" / "dist"))
)
SINGLEFILE_DIST_DIR = Path(
    os.environ.get(
        "VALUATION_SINGLEFILE_DIST", str(PROJECT_ROOT / "frontend" / "dist-singlefile")
    )
)
EXPORT_OUTPUT_PATH = Path(
    os.environ.get(
        "VALUATION_EXPORT_PATH",
        str(PROJECT_ROOT / "dist" / "ndx-valuation-snapshot.html"),
    )
)

DEFAULT_INSTRUMENT_SYMBOL = "NDX"
DEFAULT_INSTRUMENT_NAME = "纳指 100"

SEC_USER_AGENT: str = os.environ.get(
    "VALUATION_SEC_USER_AGENT",
    "ValuationDashboard/0.2 (valuation-dashboard@localhost)",
)
MAX_EQUITY_PE: float = float(os.environ.get("VALUATION_MAX_EQUITY_PE", "300.0"))

INSTRUMENTS: dict[str, dict[str, str]] = {
    "NDX": {
        "symbol": "NDX",
        "name": "纳指 100",
        "en_name": "Nasdaq-100",
        "kind": "index",
        "etf_ticker": "QQQ",
        "yahoo_index": "^NDX",
        "siblis_ticker": "NDX",
        "currency": "USD",
        "description": "日频追踪纳指 100 (QQQ) 权重加权前瞻 PE、滚动 PE 及 5 年 / 10 年 / 20 年历史估值分位",
        "source_tag": "qqq+yfinance",
        "seed_file": "ndx_pe_history.csv",
    },
    "SPY": {
        "symbol": "SPY",
        "name": "标普 500",
        "en_name": "S&P 500",
        "kind": "index",
        "etf_ticker": "SPY",
        "yahoo_index": "^GSPC",
        "currency": "USD",
        "description": "日频追踪标普 500 (SPY) 权重加权前瞻 PE、滚动 PE 及 5 年 / 10 年 / 20 年历史估值分位",
        "source_tag": "spy+yfinance",
        "seed_file": "spy_pe_history.csv",
    },
}

# Built-in US equity universe: large-cap non-financial names (banks, insurers, payment
# networks, asset managers and REITs are excluded because their P/E is easily distorted).
# The list is a superset of the market-cap Top 100 so consumers can rank by live
# `market_cap` and still get a full Top N after rank drift. Ordered by approximate market cap.
DEFAULT_EQUITY_GROUP_NAME = "Top 100 非金融市值"

_DEFAULT_EQUITY_ROWS: tuple[tuple[str, str, str, str], ...] = (
    ("NVDA", "英伟达", "NVIDIA", "半导体与 AI"),
    ("AAPL", "苹果", "Apple", "消费电子"),
    ("MSFT", "微软", "Microsoft", "云计算与软件"),
    ("AMZN", "亚马逊", "Amazon", "电商与云计算"),
    ("GOOGL", "谷歌", "Alphabet", "互联网与 AI"),
    ("META", "Meta", "Meta Platforms", "社交媒体与 AI"),
    ("AVGO", "博通", "Broadcom", "半导体与网络"),
    ("TSLA", "特斯拉", "Tesla", "电动车与能源"),
    ("LLY", "礼来", "Eli Lilly", "创新药"),
    ("WMT", "沃尔玛", "Walmart", "零售与消费"),
    ("ORCL", "甲骨文", "Oracle", "云计算与数据库"),
    ("XOM", "埃克森美孚", "Exxon Mobil", "石油天然气"),
    ("JNJ", "强生", "Johnson & Johnson", "医药与医疗器械"),
    ("NFLX", "奈飞", "Netflix", "流媒体"),
    ("COST", "好市多", "Costco", "仓储零售"),
    ("ABBV", "艾伯维", "AbbVie", "创新药"),
    ("HD", "家得宝", "Home Depot", "家居零售"),
    ("PLTR", "Palantir", "Palantir", "数据分析与 AI 软件"),
    ("PG", "宝洁", "Procter & Gamble", "日用消费品"),
    ("AMD", "超威半导体", "AMD", "半导体"),
    ("CVX", "雪佛龙", "Chevron", "石油天然气"),
    ("KO", "可口可乐", "Coca-Cola", "饮料"),
    ("CSCO", "思科", "Cisco", "网络设备"),
    ("UNH", "联合健康", "UnitedHealth", "医疗保险与服务"),
    ("GE", "GE 航空航天", "GE Aerospace", "航空发动机"),
    ("MU", "美光科技", "Micron", "存储芯片"),
    ("IBM", "IBM", "IBM", "IT 服务与软件"),
    ("TMUS", "T-Mobile 美国", "T-Mobile US", "电信"),
    ("PM", "菲利普莫里斯", "Philip Morris", "烟草"),
    ("CRM", "赛富时", "Salesforce", "企业软件"),
    ("ABT", "雅培", "Abbott", "医疗器械"),
    ("LRCX", "泛林集团", "Lam Research", "半导体设备"),
    ("MRK", "默沙东", "Merck", "创新药"),
    ("AMAT", "应用材料", "Applied Materials", "半导体设备"),
    ("INTC", "英特尔", "Intel", "半导体"),
    ("LIN", "林德", "Linde", "工业气体"),
    ("MCD", "麦当劳", "McDonald's", "餐饮"),
    ("RTX", "雷神技术", "RTX", "航空航天与国防"),
    ("PEP", "百事", "PepsiCo", "饮料与食品"),
    ("ISRG", "直觉外科", "Intuitive Surgical", "手术机器人"),
    ("CAT", "卡特彼勒", "Caterpillar", "工程机械"),
    ("UBER", "优步", "Uber", "出行与外卖"),
    ("NOW", "ServiceNow", "ServiceNow", "企业软件"),
    ("DIS", "迪士尼", "Disney", "媒体娱乐"),
    ("T", "AT&T", "AT&T", "电信"),
    ("INTU", "财捷", "Intuit", "财税软件"),
    ("TMO", "赛默飞", "Thermo Fisher", "生命科学工具"),
    ("QCOM", "高通", "Qualcomm", "半导体"),
    ("BKNG", "Booking", "Booking Holdings", "在线旅游"),
    ("VZ", "威瑞森", "Verizon", "电信"),
    ("KLAC", "科磊", "KLA", "半导体设备"),
    ("TXN", "德州仪器", "Texas Instruments", "模拟芯片"),
    ("APH", "安费诺", "Amphenol", "电子元件"),
    ("ADBE", "Adobe", "Adobe", "创意软件"),
    ("GEV", "GE Vernova", "GE Vernova", "电力设备"),
    ("AMGN", "安进", "Amgen", "生物制药"),
    ("BSX", "波士顿科学", "Boston Scientific", "医疗器械"),
    ("NEE", "新纪元能源", "NextEra Energy", "公用事业"),
    ("ANET", "Arista", "Arista Networks", "网络设备"),
    ("TJX", "TJX", "TJX Companies", "折扣零售"),
    ("DHR", "丹纳赫", "Danaher", "生命科学工具"),
    ("LOW", "劳氏", "Lowe's", "家居零售"),
    ("PFE", "辉瑞", "Pfizer", "制药"),
    ("GILD", "吉利德", "Gilead Sciences", "生物制药"),
    ("UNP", "联合太平洋", "Union Pacific", "铁路运输"),
    ("ETN", "伊顿", "Eaton", "电气设备"),
    ("HON", "霍尼韦尔", "Honeywell", "工业集团"),
    ("ADI", "亚德诺", "Analog Devices", "模拟芯片"),
    ("BA", "波音", "Boeing", "航空航天"),
    ("DE", "迪尔", "Deere", "农业机械"),
    ("PANW", "派拓网络", "Palo Alto Networks", "网络安全"),
    ("CRWD", "CrowdStrike", "CrowdStrike", "网络安全"),
    ("SYK", "史赛克", "Stryker", "医疗器械"),
    ("LMT", "洛克希德马丁", "Lockheed Martin", "国防军工"),
    ("MDT", "美敦力", "Medtronic", "医疗器械"),
    ("CMCSA", "康卡斯特", "Comcast", "有线与媒体"),
    ("VRTX", "福泰制药", "Vertex Pharmaceuticals", "生物制药"),
    ("APP", "AppLovin", "AppLovin", "广告技术"),
    ("COP", "康菲石油", "ConocoPhillips", "油气开采"),
    ("CEG", "星座能源", "Constellation Energy", "核电"),
    ("MO", "奥驰亚", "Altria", "烟草"),
    ("SBUX", "星巴克", "Starbucks", "餐饮"),
    ("NKE", "耐克", "Nike", "运动服饰"),
    ("ADP", "自动数据处理", "ADP", "人力资源服务"),
    ("SO", "南方电力", "Southern Company", "公用事业"),
    ("DUK", "杜克能源", "Duke Energy", "公用事业"),
    ("MCK", "麦克森", "McKesson", "医药分销"),
    ("CVS", "CVS 健康", "CVS Health", "医药零售与保险"),
    ("BMY", "百时美施贵宝", "Bristol-Myers Squibb", "制药"),
    ("NOC", "诺斯罗普格鲁曼", "Northrop Grumman", "国防军工"),
    ("GD", "通用动力", "General Dynamics", "国防军工"),
    ("SNPS", "新思科技", "Synopsys", "EDA 软件"),
    ("CDNS", "楷登电子", "Cadence Design", "EDA 软件"),
    ("DELL", "戴尔", "Dell Technologies", "IT 硬件"),
    ("MMM", "3M", "3M", "工业集团"),
    ("SHW", "宣伟", "Sherwin-Williams", "涂料"),
    ("HCA", "HCA 医疗", "HCA Healthcare", "医院运营"),
    ("WM", "废物管理", "Waste Management", "环保服务"),
    ("ORLY", "奥莱利", "O'Reilly Automotive", "汽车零部件零售"),
    ("CTAS", "信达思", "Cintas", "企业服务"),
    ("MAR", "万豪", "Marriott", "酒店"),
    ("ABNB", "爱彼迎", "Airbnb", "在线旅游"),
    ("FTNT", "飞塔", "Fortinet", "网络安全"),
    ("TT", "特灵科技", "Trane Technologies", "暖通空调"),
    ("PH", "派克汉尼汾", "Parker-Hannifin", "工业机械"),
    ("MRVL", "迈威尔", "Marvell", "半导体"),
    ("DASH", "DoorDash", "DoorDash", "外卖平台"),
    ("EMR", "艾默生", "Emerson", "工业自动化"),
    ("CL", "高露洁", "Colgate-Palmolive", "日用消费品"),
    ("ZTS", "硕腾", "Zoetis", "动物保健"),
    ("ECL", "艺康", "Ecolab", "化学品"),
    ("UPS", "联合包裹", "UPS", "物流"),
    ("CI", "信诺", "Cigna", "医疗保险"),
    ("ELV", "Elevance", "Elevance Health", "医疗保险"),
    ("REGN", "再生元", "Regeneron", "生物制药"),
    ("MDLZ", "亿滋", "Mondelez", "食品"),
    ("MSI", "摩托罗拉系统", "Motorola Solutions", "通信设备"),
    ("ITW", "伊利诺伊工具", "Illinois Tool Works", "工业机械"),
    ("RCL", "皇家加勒比", "Royal Caribbean", "邮轮"),
    ("HWM", "豪梅特", "Howmet Aerospace", "航空零部件"),
    ("WDC", "西部数据", "Western Digital", "存储"),
    ("STX", "希捷", "Seagate", "存储"),
    ("VST", "维斯特拉", "Vistra", "电力"),
    ("CMG", "Chipotle", "Chipotle", "餐饮"),
    ("MNST", "怪物饮料", "Monster Beverage", "饮料"),
    ("AZO", "汽车地带", "AutoZone", "汽车零部件零售"),
    ("TDG", "TransDigm", "TransDigm", "航空零部件"),
    ("NEM", "纽蒙特", "Newmont", "黄金矿业"),
    ("FCX", "自由港", "Freeport-McMoRan", "铜矿"),
    ("EOG", "EOG", "EOG Resources", "油气开采"),
    ("WDAY", "Workday", "Workday", "企业软件"),
    ("ADSK", "欧特克", "Autodesk", "设计软件"),
    ("ROP", "罗珀科技", "Roper Technologies", "工业软件"),
    ("CSX", "CSX", "CSX", "铁路运输"),
    ("FDX", "联邦快递", "FedEx", "物流"),
    ("GM", "通用汽车", "General Motors", "汽车"),
)

_DEFAULT_EQUITY_DESCRIPTIONS: dict[str, str] = {
    "NVDA": "全球 AI 计算与 GPU 龙头，日频追踪滚动 PE、前瞻 PE 及历史分位",
    "AAPL": "全球消费电子与生态服务巨头，日频追踪滚动 PE、前瞻 PE 及历史分位",
    "MSFT": "企业级软件、Azure 云与 AI 平台龙头，日频追踪滚动 PE、前瞻 PE 及历史分位",
    "AMZN": "北美电商与 AWS 云计算领导者，日频追踪滚动 PE、前瞻 PE 及历史分位",
    "GOOGL": "数字搜索、YouTube 与云及 AI 平台龙头，日频追踪滚动 PE、前瞻 PE 及历史分位",
    "META": "全球社交网络与数字广告巨头，日频追踪滚动 PE、前瞻 PE 及历史分位",
    "AVGO": "定制 AI 芯片、网络半导体与企业软件巨头，日频追踪滚动 PE、前瞻 PE 及历史分位",
    "TSLA": "电动汽车、储能与自动驾驶领军企业，日频追踪滚动 PE、前瞻 PE 及历史分位",
    "LLY": "全球代谢疾病与肿瘤创新药龙头，日频追踪滚动 PE、前瞻 PE 及历史分位",
    "WMT": "全球商超零售与全渠道消费龙头，日频追踪滚动 PE、前瞻 PE 及历史分位",
}

DEFAULT_EQUITIES: list[dict[str, str]] = [
    {
        "symbol": symbol,
        "name": name,
        "en_name": en_name,
        "sector": sector,
        "group_name": DEFAULT_EQUITY_GROUP_NAME,
        "currency": "USD",
        "kind": "equity",
        "description": _DEFAULT_EQUITY_DESCRIPTIONS.get(
            symbol, f"{sector}代表公司，日频追踪滚动 PE、前瞻 PE 及历史分位"
        ),
    }
    for symbol, name, en_name, sector in _DEFAULT_EQUITY_ROWS
]

DATA_SOURCES: dict[str, dict[str, Any]] = {
    "computed": {
        "id": "computed",
        "name": "实时计算",
        "tier": "free",
        "kind": "live",
        "applies_to": "all",
        "default_enabled": True,
        "requires_env": None,
        "description": "基于 ETF 成分股权重或个股股价与 EPS 实时计算（完全免费）",
    },
    "qqq+yfinance": {
        "id": "qqq+yfinance",
        "name": "QQQ + yfinance",
        "tier": "free",
        "kind": "live_constituents",
        "applies_to": "index",
        "default_enabled": True,
        "requires_env": None,
        "description": "Invesco QQQ 持仓权重 + yfinance 成分股盈利与股价",
    },
    "spy+yfinance": {
        "id": "spy+yfinance",
        "name": "SPY + yfinance",
        "tier": "free",
        "kind": "live_constituents",
        "applies_to": "index",
        "default_enabled": True,
        "requires_env": None,
        "description": "Slickcharts 标普 500 持仓权重 + yfinance 成分股盈利与股价",
    },
    "equity+yfinance": {
        "id": "equity+yfinance",
        "name": "个股 yfinance 实时",
        "tier": "free",
        "kind": "live_equity",
        "applies_to": "equity",
        "default_enabled": True,
        "requires_env": None,
        "description": "通过 yfinance（优先复用当日指数成分股快照）获取个股股价与 EPS",
    },
    "siblis_free": {
        "id": "siblis_free",
        "name": "Siblis Research (免费层)",
        "tier": "free",
        "kind": "history_api",
        "applies_to": "index",
        "default_enabled": True,
        "requires_env": None,
        "description": "Siblis Research 免密钥公开历史 PE 接口（支持 NDX）",
    },
    "multpl": {
        "id": "multpl",
        "name": "Multpl S&P 500",
        "tier": "free",
        "kind": "history_web",
        "applies_to": "index",
        "default_enabled": True,
        "requires_env": None,
        "description": "Multpl 公开标普 500 百年月频 PE 历史，结合 ^GSPC 收盘价展开为日频",
    },
    "shiller": {
        "id": "shiller",
        "name": "Shiller 历史数据库",
        "tier": "free",
        "kind": "history_web",
        "applies_to": "index",
        "default_enabled": True,
        "requires_env": None,
        "description": "Robert Shiller 公开数据集（SP500 / Earnings），作为 Multpl 的免费备源",
    },
    "sec_edgar": {
        "id": "sec_edgar",
        "name": "SEC EDGAR 官方财报 (免费)",
        "tier": "free",
        "kind": "history_api",
        "applies_to": "equity",
        "default_enabled": True,
        "requires_env": None,
        "description": "SEC EDGAR CompanyFacts 官方 10-Q/10-K 稀释 EPS（含拆股对齐）结合 Yahoo 日收盘价，支持 10–15 年滚动 PE",
    },
    "yfinance_history": {
        "id": "yfinance_history",
        "name": "Yahoo 财报历史 (免费)",
        "tier": "free",
        "kind": "history_api",
        "applies_to": "equity",
        "default_enabled": True,
        "requires_env": None,
        "description": "yfinance 季度/年度利润表 EPS 结合历史收盘价合成滚动 PE（约 4–5 年兜底）",
    },
    "csv_import": {
        "id": "csv_import",
        "name": "自定义 CSV 导入",
        "tier": "external_csv",
        "kind": "csv",
        "applies_to": "all",
        "default_enabled": True,
        "requires_env": None,
        "description": "通过页面上传或 import-csv 导入的外部历史估值 CSV",
    },
    "gurufocus_csv": {
        "id": "gurufocus_csv",
        "name": "GuruFocus CSV",
        "tier": "external_csv",
        "kind": "csv",
        "applies_to": "all",
        "default_enabled": True,
        "requires_env": None,
        "description": "从 GuruFocus 导出的历史估值 CSV",
    },
    "macromicro_csv": {
        "id": "macromicro_csv",
        "name": "MacroMicro CSV",
        "tier": "external_csv",
        "kind": "csv",
        "applies_to": "all",
        "default_enabled": True,
        "requires_env": None,
        "description": "从财经 M 平方（MacroMicro）导出的历史估值 CSV",
    },
    "bloomberg_csv": {
        "id": "bloomberg_csv",
        "name": "Bloomberg CSV",
        "tier": "paid",
        "kind": "csv",
        "applies_to": "all",
        "default_enabled": True,
        "requires_env": None,
        "description": "从 Bloomberg 终端导出的专业历史估值序列",
    },
    "wind_csv": {
        "id": "wind_csv",
        "name": "Wind / Choice CSV",
        "tier": "paid",
        "kind": "csv",
        "applies_to": "all",
        "default_enabled": True,
        "requires_env": None,
        "description": "从 Wind 或东方财富 Choice 导出的历史估值序列",
    },
    "siblis_paid": {
        "id": "siblis_paid",
        "name": "Siblis Research (付费版)",
        "tier": "paid",
        "kind": "history_api",
        "applies_to": "index",
        "default_enabled": False,
        "requires_env": "SIBLIS_API_KEY",
        "description": "Siblis Research 完整历史付费 API（需配置 SIBLIS_API_KEY 并显式开启）",
    },
    "seed_csv": {
        "id": "seed_csv",
        "name": "内置 20 年基准种子",
        "tier": "free",
        "kind": "seed",
        "applies_to": "index",
        "default_enabled": True,
        "requires_env": None,
        "description": "随仓库分发的 2006 至今内置参考基准序列（零网络兜底）",
    },
}

SOURCE_PRIORITY_PROFILES: dict[str, dict[str, Any]] = {
    "free_first": {
        "id": "free_first",
        "label": "免费源优先（默认）",
        "description": "优先采用免费实时计算与免费公开历史源（Siblis / Multpl / Shiller / SEC EDGAR / Yahoo 财报），外部导入 CSV 补充缺口，内置 20 年种子兜底。",
        "priority": [
            "computed",
            "qqq+yfinance",
            "spy+yfinance",
            "equity+yfinance",
            "siblis_free",
            "multpl",
            "shiller",
            "sec_edgar",
            "yfinance_history",
            "csv_import",
            "gurufocus_csv",
            "macromicro_csv",
            "bloomberg_csv",
            "wind_csv",
            "siblis_paid",
            "seed_csv",
        ],
    },
    "external_first": {
        "id": "external_first",
        "label": "外部/付费源优先",
        "description": "保留实时行情计算为最高优先级，历史区间优先采用 Bloomberg / Wind / Siblis 付费版 / GuruFocus 等外部数据，免费公开源与内置种子顺延。",
        "priority": [
            "computed",
            "qqq+yfinance",
            "spy+yfinance",
            "equity+yfinance",
            "bloomberg_csv",
            "wind_csv",
            "siblis_paid",
            "gurufocus_csv",
            "macromicro_csv",
            "csv_import",
            "siblis_free",
            "multpl",
            "shiller",
            "sec_edgar",
            "yfinance_history",
            "seed_csv",
        ],
    },
}

_raw_profile = os.environ.get("VALUATION_SOURCE_PROFILE", "free_first").strip().lower()
DEFAULT_SOURCE_PROFILE: str = (
    _raw_profile if _raw_profile in SOURCE_PRIORITY_PROFILES else "free_first"
)
SIBLIS_API_KEY: str | None = os.environ.get("SIBLIS_API_KEY", "").strip() or None


def resolve_default_source_priority() -> tuple[str, list[str]]:
    """Return `(profile_id, priority_list)` from environment or default `free_first`."""
    env_priority = os.environ.get("VALUATION_SOURCE_PRIORITY", "").strip()
    if env_priority:
        parsed = list(
            dict.fromkeys(item.strip() for item in env_priority.split(",") if item.strip())
        )
        if parsed:
            return "custom", parsed
    profile = SOURCE_PRIORITY_PROFILES[DEFAULT_SOURCE_PROFILE]
    return DEFAULT_SOURCE_PROFILE, list(profile["priority"])


# Higher priority comes earlier in the list.
# When the same series has multiple sources on the same date, the first matching source wins.
SOURCE_PRIORITY: list[str] = resolve_default_source_priority()[1]

# Missing constituent weight threshold above which a daily calculated PE is flagged "不完整".
INCOMPLETE_WEIGHT_THRESHOLD: float = 0.05

# Daily scheduler defaults (US Eastern market close + buffer: 18:00 America/New_York, Mon-Fri)
SCHEDULE_ENABLED: bool = os.environ.get("VALUATION_SCHEDULE_ENABLED", "true").lower() in {
    "1",
    "true",
    "yes",
}
SCHEDULE_CRON_HOUR: int = int(os.environ.get("VALUATION_SCHEDULE_HOUR", "18"))
SCHEDULE_CRON_MINUTE: int = int(os.environ.get("VALUATION_SCHEDULE_MINUTE", "30"))
SCHEDULE_TIMEZONE: str = os.environ.get("VALUATION_SCHEDULE_TZ", "America/New_York")

# Live fetch settings
YFINANCE_MAX_WORKERS: int = int(os.environ.get("VALUATION_YF_WORKERS", "8"))
HTTP_TIMEOUT_SECONDS: float = float(os.environ.get("VALUATION_HTTP_TIMEOUT", "20"))
