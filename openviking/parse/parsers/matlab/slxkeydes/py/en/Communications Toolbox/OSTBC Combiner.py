# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox/MIMO/OSTBC_Combiner.md
"""块描述：OSTBC Combiner（Communications Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "OSTBC Combiner"
TITLE = "OSTBC Combiner"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox/MIMO/OSTBC_Combiner.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Combine inputs using orthogonal space-time block code"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The OSTBC Combiner block combines the input signal (from all of the receive antennas) and the channel estimate signal to extract the soft information of the symbols encoded by an orthogonal space-time block code (OSTBC)."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Rx", "input", "Received signal column vector | matrix | 3-D array"),
    ("cEst", "input", "Channel estimate matrix | 3-D array | 4-D array"),
    ("Out", "output", "Output data matrix | 3-D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of transmit antennas", "Number of transmit antennas", "Number of transmit antennas", "choice", "2"),
    ("Rate", "Rate", "Symbol rate", "choice", "3/4"),
    ("Number of receive antennas", "Number of receive antennas", "Number of receive antennas", "value", "1"),
    ("Rounding mode", "Rounding mode", "Rounding mode for fixed-point calculations", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Option to saturate on integer overflow", "toggle", "off"),
    ("Product Output", "Product Output", "Complex product in numerator for diversity combining", "choice", "Inherit: Inherit via internal rule"),
    ("Accumulator", "Accumulator", "Summation in numerator for diversity combining", "choice", "Inherit: Inherit via internal rule"),
    ("Energy product output", "Energy product output", "Complex product in denominator", "choice", "Inherit: Inherit via internal rule"),
    ("Energy accumulator", "Energy accumulator", "Summation in denominator for calculating total energy in MIMO channel", "choice", "Inherit: Inherit via internal rule"),
    ("Division output", "Division output", "Normalized diversity combining by total energy in MIMO channel", "choice", "Inherit: Same as accumulator"),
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
    # Number of transmit antennas：选择量，按文档取值分支
    _v = _get(values, "Number of transmit antennas")
    if _v is None:
        parts.append("Number of transmit antennas = 2")
    elif _same(_v, "2"):
        parts.append("Number of transmit antennas = 2")
    elif _same(_v, "3"):
        parts.append("Number of transmit antennas = 3")
    elif _same(_v, "4"):
        parts.append("Number of transmit antennas = 4")
    else:
        parts.append("Number of transmit antennas = " + _one(_v))
    # Rate：选择量，按文档取值分支
    _v = _get(values, "Rate")
    if _v is None:
        parts.append("Symbol rate = 3/4")
    elif _same(_v, "3/4"):
        parts.append("Symbol rate = 3/4")
    elif _same(_v, "1/2"):
        parts.append("Symbol rate = 1/2")
    else:
        parts.append("Symbol rate = " + _one(_v))
    # Number of receive antennas：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of receive antennas")
    if _v in (None, ''):
        parts.append("Number of receive antennas = 1")
    else:
        parts.append("Number of receive antennas = " + _one(_v))
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode for fixed-point calculations = Floor")
    else:
        parts.append("Rounding mode for fixed-point calculations = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Option to saturate on integer overflow = off")
    elif _on(_v):
        parts.append("Option to saturate on integer overflow = on")
    else:
        parts.append("Option to saturate on integer overflow = off")
    # Product Output：选择量，按文档取值分支
    _v = _get(values, "Product Output")
    if _v is None:
        parts.append("Complex product in numerator for diversity combining = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Complex product in numerator for diversity combining = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("Complex product in numerator for diversity combining = Inherit: Same as product output")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Complex product in numerator for diversity combining = fixdt(1,16,0)")
    else:
        parts.append("Complex product in numerator for diversity combining = " + _one(_v))
    # Accumulator：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("Summation in numerator for diversity combining = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Summation in numerator for diversity combining = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("Summation in numerator for diversity combining = Inherit: Same as product output")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Summation in numerator for diversity combining = fixdt(1,16,0)")
    else:
        parts.append("Summation in numerator for diversity combining = " + _one(_v))
    # Energy product output：选择量，按文档取值分支
    _v = _get(values, "Energy product output")
    if _v is None:
        parts.append("Complex product in denominator = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Complex product in denominator = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("Complex product in denominator = Inherit: Same as product output")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Complex product in denominator = fixdt(1,16,0)")
    else:
        parts.append("Complex product in denominator = " + _one(_v))
    # Energy accumulator：选择量，按文档取值分支
    _v = _get(values, "Energy accumulator")
    if _v is None:
        parts.append("Summation in denominator for calculating total energy in MIMO channel = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Summation in denominator for calculating total energy in MIMO channel = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("Summation in denominator for calculating total energy in MIMO channel = Inherit: Same as accumulator")
    elif _same(_v, "Inherit: Same as energy product output"):
        parts.append("Summation in denominator for calculating total energy in MIMO channel = Inherit: Same as energy product output")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Summation in denominator for calculating total energy in MIMO channel = fixdt(1,16,0)")
    else:
        parts.append("Summation in denominator for calculating total energy in MIMO channel = " + _one(_v))
    # Division output：选择量，按文档取值分支
    _v = _get(values, "Division output")
    if _v is None:
        parts.append("Normalized diversity combining by total energy in MIMO channel = Inherit: Same as accumulator")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("Normalized diversity combining by total energy in MIMO channel = Inherit: Same as accumulator")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Normalized diversity combining by total energy in MIMO channel = fixdt(1,16,0)")
    else:
        parts.append("Normalized diversity combining by total energy in MIMO channel = " + _one(_v))

