# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Environment/Celestial Phenomena/Planetary_Ephemeris.md
"""块描述：PlanetaryEphem（Aerospace Blockset，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PlanetaryEphem"
TITLE = "Planetary Ephemeris"
TOOLBOX = "Aerospace Blockset"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Environment/Celestial Phenomena/Planetary_Ephemeris.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "实现天文对象的位置和速度"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "行星星历模块使用 Chebyshev 系数，针对给定儒略日实现目标对象相对于指定中心对象的位置和速度。Target 参数指定一个天文对象。该模块使用作为参考的天文对象的 Center 参数来实现星历。 该模块使用 NASA Jet Propulsion Laboratory 提供的 Chebyshev 系数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("T JD", "input", "儒略日 scalar | positive | between minimum and maximum Julian dates"),
    ("T0 JD", "input", "固定儒略日 scalar | positive"),
    ("ΔT JD", "input", "经过的儒略时间 scalar | positive"),
    ("X icrf1", "output", "质心位置 vector"),
    ("V icrf", "output", "速度 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "输出单位", "choice", "km,km/s"),
    ("Epoch", "Epoch", "历元", "choice", "Julian date"),
    ("Ephemeris model", "Ephemeris model", "星历模型", "choice", "DE405"),
    ("Center", "Center", "中心天体", "value", "Sun"),
    ("Target", "Target", "目标天体", "value", "Sun"),
    ("Limit ephemerides date range", "Limit ephemerides date range", "用于启用星历数据范围起始和结束的选项", "toggle", "off"),
    ("Start date (JD)", "Start date (JD)", "星历日期范围的起始日期 juliandate(2020, 1", "choice", "1)"),
    ("End date (JD)", "End date (JD)", "星历日期范围的结束日期 juliandate(2050, 1", "choice", "1)"),
    ("Action for out-of-range input", "Action for out-of-range input", "超出范围时的模块行为", "choice", "None"),
    ("Calculate velocity", "Calculate velocity", "计算目标质心的速率", "toggle", "on"),
)


def _get(values, name):
    """取实例参数值：参数名大小写、空白不敏感；没有就返回 None。"""
    for key, value in (values or {}).items():
        if str(key).strip().casefold() == name.casefold():
            return value
    return None


def _on(value):
    """开关量：实例里可能写 on/off、true/false、1/0。"""
    return value is True or str(value).strip().casefold() in ("on", "1", "true", "yes", "开")


def _same(value, wanted):
    """选择量比较：忽略空白和大小写，Slx 与对话框的写法可能有空格差。"""
    return "".join(str(value).split()).casefold() == "".join(wanted.split()).casefold()


def _one(value):
    """一个取值写进句子：压成一行，避免长表格把描述撑爆。"""
    text = " ".join(str(value).split())
    return text[:120].rstrip() + "…" if len(text) > 120 else text


def _ports_text():
    """端口一句：几个口、名字、方向与帮助原文的说明。"""
    if not PORTS:
        return "块无外部端口" if LANG == "zh" else "No external ports"
    if LANG == "zh":
        sides = {"input": "输入", "output": "输出", "conn": "连接输入", "lconn": "连接输入", "rconn": "连接输出"}
        head = f"{len(PORTS)} 个端口"
        joiner = "、"; sep = "；"
    else:
        sides = {"input": "input", "output": "output", "conn": "connection", "lconn": "connection", "rconn": "connection"}
        head = f"{len(PORTS)} port(s)"
        joiner = ", "; sep = "; "
    groups = []
    for name, direction, summary in PORTS:
        text = _cut(summary.split(" | ")[0].rstrip("，,、;； "))
        mark = (direction, text)
        if groups and groups[-1][0] == mark:
            groups[-1][1].append(name)
        else:
            groups.append([mark, [name]])
    detail = []
    for (direction, text), names in groups:
        side = sides.get(direction, direction)
        label = "、".join(names)
        if text:
            detail.append(f"{label}（{side}，{text}）" if LANG == "zh" else f"{label} ({side}: {text})")
        else:
            detail.append(f"{label}（{side}）" if LANG == "zh" else f"{label} ({side})")
    return head + sep + joiner.join(detail)


def _cut(text):
    """端口说明取头一段，超长按词边界截断，不从词中间切。"""
    if len(text) <= PORT_LIMIT:
        return text
    cut = text[:PORT_LIMIT]
    space = cut.rfind(" ")
    return cut[:space] if space > 12 else cut


def _traits_text():
    """特性一句：帮助页「模块特性」表里与行为有关的项。"""
    if not TRAITS:
        return ""
    return ("特性：" if LANG == "zh" else "Characteristics: ") + ("、".join(TRAITS) if LANG == "zh" else ", ".join(TRAITS))


def describe(values=None):
    """按这一实例的参数值返回模块表达式（一段话）。"""
    values = values or {}
    parts = []
    if SUMMARY:
        parts.append(SUMMARY)
    if ABOUT and ABOUT != SUMMARY:
        parts.append(ABOUT)
    parts.append(_ports_text())
    traits = _traits_text()
    if traits:
        parts.append(traits)
    _describe_params(values, parts)
    return _join(parts)


def _join(parts):
    """句间用分号，去掉重复的句末标点，压成一行。"""
    cleaned = []
    for part in parts:
        text = " ".join(str(part or "").split())
        for mark in "。！？；，、：":
            text = text.replace(mark + " ", mark)
        if text and text[-1] in "。．.;；,，、":
            if " = " not in text or text[-1] in "。．；，、":
                text = text[:-1].rstrip()
        if text:
            cleaned.append(text)
    if not cleaned:
        return ""
    sep = "；" if LANG == "zh" else "; "
    end = "。" if LANG == "zh" else "."
    return sep.join(cleaned) + end


def _describe_params(values, parts):
    """每个参数一段：开关量与选择量走文档取值分支，要填值的取实例值。"""
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("输出单位 = km,km/s")
    elif _same(_v, "km,km/s"):
        parts.append("输出单位 = km,km/s")
    elif _same(_v, "AU,AU/day"):
        parts.append("输出单位 = AU,AU/day")
    else:
        parts.append("输出单位 = " + _one(_v))
    # Epoch：选择量，按文档取值分支
    _v = _get(values, "Epoch")
    if _v is None:
        parts.append("历元 = Julian date")
    elif _same(_v, "Julian date"):
        parts.append("历元 = Julian date")
    elif _same(_v, "T0 and elapsed Julian time"):
        parts.append("历元 = T0 and elapsed Julian time")
    else:
        parts.append("历元 = " + _one(_v))
    # Ephemeris model：选择量，按文档取值分支
    _v = _get(values, "Ephemeris model")
    if _v is None:
        parts.append("星历模型 = DE405")
    elif _same(_v, "DE405"):
        parts.append("星历模型 = DE405")
    elif _same(_v, "DE421"):
        parts.append("星历模型 = DE421")
    elif _same(_v, "DE423"):
        parts.append("星历模型 = DE423")
    elif _same(_v, "DE430"):
        parts.append("星历模型 = DE430")
    elif _same(_v, "DE432t"):
        parts.append("星历模型 = DE432t")
    else:
        parts.append("星历模型 = " + _one(_v))
    # Center：要填值或数据，取实例值或占位符
    _v = _get(values, "Center")
    if _v in (None, ''):
        parts.append("中心天体 = Sun")
    else:
        parts.append("中心天体 = " + _one(_v))
    # Target：要填值或数据，取实例值或占位符
    _v = _get(values, "Target")
    if _v in (None, ''):
        parts.append("目标天体 = Sun")
    else:
        parts.append("目标天体 = " + _one(_v))
    # Limit ephemerides date range：开关量，if/else 分支
    _v = _get(values, "Limit ephemerides date range")
    if _v is None:
        parts.append("用于启用星历数据范围起始和结束的选项 = 关")
    elif _on(_v):
        parts.append("用于启用星历数据范围起始和结束的选项 = 开")
    else:
        parts.append("用于启用星历数据范围起始和结束的选项 = 关")
    # Start date (JD)：选择量，按文档取值分支
    _v = _get(values, "Start date (JD)")
    if _v is None:
        parts.append("星历日期范围的起始日期 juliandate(2020, 1 = 1)")
    elif _same(_v, "1)"):
        parts.append("星历日期范围的起始日期 juliandate(2020, 1 = 1)")
    elif _same(_v, "Julian date"):
        parts.append("星历日期范围的起始日期 juliandate(2020, 1 = Julian date")
    else:
        parts.append("星历日期范围的起始日期 juliandate(2020, 1 = " + _one(_v))
    # End date (JD)：选择量，按文档取值分支
    _v = _get(values, "End date (JD)")
    if _v is None:
        parts.append("星历日期范围的结束日期 juliandate(2050, 1 = 1)")
    elif _same(_v, "1)"):
        parts.append("星历日期范围的结束日期 juliandate(2050, 1 = 1)")
    elif _same(_v, "Julian date"):
        parts.append("星历日期范围的结束日期 juliandate(2050, 1 = Julian date")
    else:
        parts.append("星历日期范围的结束日期 juliandate(2050, 1 = " + _one(_v))
    # Action for out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Action for out-of-range input")
    if _v is None:
        parts.append("超出范围时的模块行为 = None")
    elif _same(_v, "None"):
        parts.append("超出范围时的模块行为 = None")
    elif _same(_v, "Warning"):
        parts.append("超出范围时的模块行为 = Warning")
    elif _same(_v, "Error"):
        parts.append("超出范围时的模块行为 = Error")
    else:
        parts.append("超出范围时的模块行为 = " + _one(_v))
    # Calculate velocity：开关量，if/else 分支
    _v = _get(values, "Calculate velocity")
    if _v is None:
        parts.append("计算目标质心的速率 = 开")
    elif _on(_v):
        parts.append("计算目标质心的速率 = 开")
    else:
        parts.append("计算目标质心的速率 = 关")

