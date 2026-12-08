# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Signal Operations/Peak_Finder.md
"""块描述：Peak Finder（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Peak Finder"
TITLE = "Peak Finder"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Operations/Peak_Finder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Determine whether each value of input signal is local minimum or maximum"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Peak Finder block counts the number of local extrema in each column of a real-valued input signal. The block outputs the number of local extrema at the Cnt port."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Data input column vector of at least three rows | matrix with at least three rows"),
    ("Cnt", "output", "Number of peak values scalar | row vector"),
    ("Idx", "output", "Indices of the peak values column vector | matrix"),
    ("Val", "output", "Peak values column vector | matrix"),
    ("Pol", "output", "Peak value polarity column vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Peak type(s)", "Peak type(s)", "Type of peaks to identify Maxima and", "choice", "Minima"),
    ("Index base", "Index base", "Index base", "choice", "Zero"),
    ("Output peak indices", "Output peak indices", "Enable output of peak indices", "toggle", "off"),
    ("Output peak values", "Output peak values", "Enable output of peak values", "toggle", "off"),
    ("Maximum number of peaks to find", "Maximum number of peaks to find", "Maximum number of peak values to identify", "value", "10"),
    ("Ignore peaks within threshold of neighboring values", "Ignore peaks within threshold of neighboring values", "Ignore peaks below a threshold", "toggle", "off"),
    ("Threshold", "Threshold", "Threshold below which peaks are ignored", "value", "0"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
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
    # Peak type(s)：选择量，按文档取值分支
    _v = _get(values, "Peak type(s)")
    if _v is None:
        parts.append("Type of peaks to identify Maxima and = Minima")
    elif _same(_v, "Minima"):
        parts.append("Type of peaks to identify Maxima and = Minima")
    elif _same(_v, "Maxima"):
        parts.append("Type of peaks to identify Maxima and = Maxima")
    else:
        parts.append("Type of peaks to identify Maxima and = " + _one(_v))
    # Index base：选择量，按文档取值分支
    _v = _get(values, "Index base")
    if _v is None:
        parts.append("Index base = Zero")
    elif _same(_v, "Zero"):
        parts.append("Index base = Zero")
    elif _same(_v, "One"):
        parts.append("Index base = One")
    else:
        parts.append("Index base = " + _one(_v))
    # Output peak indices：开关量，if/else 分支
    _v = _get(values, "Output peak indices")
    if _v is None:
        parts.append("Enable output of peak indices = off")
    elif _on(_v):
        parts.append("Enable output of peak indices = on")
    else:
        parts.append("Enable output of peak indices = off")
    # Output peak values：开关量，if/else 分支
    _v = _get(values, "Output peak values")
    if _v is None:
        parts.append("Enable output of peak values = off")
    elif _on(_v):
        parts.append("Enable output of peak values = on")
    else:
        parts.append("Enable output of peak values = off")
    # Maximum number of peaks to find：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of peaks to find")
    if _v in (None, ''):
        parts.append("Maximum number of peak values to identify = 10")
    else:
        parts.append("Maximum number of peak values to identify = " + _one(_v))
    # Ignore peaks within threshold of neighboring values：开关量，if/else 分支
    _v = _get(values, "Ignore peaks within threshold of neighboring values")
    if _v is None:
        parts.append("Ignore peaks below a threshold = off")
    elif _on(_v):
        parts.append("Ignore peaks below a threshold = on")
    else:
        parts.append("Ignore peaks below a threshold = off")
    # Threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold")
    if _v in (None, ''):
        parts.append("Threshold below which peaks are ignored = 0")
    else:
        parts.append("Threshold below which peaks are ignored = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Method of overflow action = off")
    elif _on(_v):
        parts.append("Method of overflow action = on")
    else:
        parts.append("Method of overflow action = off")

