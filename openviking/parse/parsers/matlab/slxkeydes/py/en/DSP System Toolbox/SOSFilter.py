# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Filtering/Filter Implementations/Second_Order_Section_Filter.md
"""块描述：SOSFilter（DSP System Toolbox，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SOSFilter"
TITLE = "Second-Order Section Filter"
TOOLBOX = "DSP System Toolbox"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Filter Implementations/Second_Order_Section_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement cascade of second-order section filters"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Second-Order Section Filter block implements a cascade of second-order section (SOS) filters in Simulink®."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Input signal vector | matrix"),
    ("Num", "input", "Numerator coefficients P -by-3 matrix"),
    ("Den", "input", "Denominator coefficients P -by-3 matrix | P -by-2 matrix"),
    ("g", "input", "Scale values for each second-order section scalar | vector"),
    ("Out", "output", "Filtered output vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Filter structure", "Filter structure", "Filter structure Direct form", "choice", "II transposed"),
    ("Coefficient source", "Coefficient source", "Filter coefficient source", "choice", "Dialog parameters"),
    ("Numerator", "Numerator", "Numerator coefficients of filter", "value", "[ 0.0975 0.195 0.0975 ]"),
    ("Denominator", "Denominator", "Denominator coefficients of filter", "value", "[ 1 -0.9428 0.3333 ]"),
    ("Specify scale values", "Specify scale values", "Specify if filter has scale values for each section", "toggle", "off"),
    ("Scale Values", "Scale Values", "Scale values for each second-order section", "value", "[ 1 1 ]"),
    ("Input processing", "Input processing", "Method to process input Columns as channels", "choice", "(frame based)"),
    ("View Filter Response", "View Filter Response", "View filter response button", "action", None),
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
    # Filter structure：选择量，按文档取值分支
    _v = _get(values, "Filter structure")
    if _v is None:
        parts.append("Filter structure Direct form = II transposed")
    elif _same(_v, "II transposed"):
        parts.append("Filter structure Direct form = II transposed")
    elif _same(_v, "Direct form I"):
        parts.append("Filter structure Direct form = Direct form I")
    elif _same(_v, "Direct form I transposed"):
        parts.append("Filter structure Direct form = Direct form I transposed")
    elif _same(_v, "Direct form II"):
        parts.append("Filter structure Direct form = Direct form II")
    else:
        parts.append("Filter structure Direct form = " + _one(_v))
    # Coefficient source：选择量，按文档取值分支
    _v = _get(values, "Coefficient source")
    if _v is None:
        parts.append("Filter coefficient source = Dialog parameters")
    elif _same(_v, "Dialog parameters"):
        parts.append("Filter coefficient source = Dialog parameters")
    elif _same(_v, "Input ports"):
        parts.append("Filter coefficient source = Input ports")
    else:
        parts.append("Filter coefficient source = " + _one(_v))
    # Numerator：要填值或数据，取实例值或占位符
    _v = _get(values, "Numerator")
    if _v in (None, ''):
        parts.append("Numerator coefficients of filter = [ 0.0975 0.195 0.0975 ]")
    else:
        parts.append("Numerator coefficients of filter = " + _one(_v))
    # Denominator：要填值或数据，取实例值或占位符
    _v = _get(values, "Denominator")
    if _v in (None, ''):
        parts.append("Denominator coefficients of filter = [ 1 -0.9428 0.3333 ]")
    else:
        parts.append("Denominator coefficients of filter = " + _one(_v))
    # Specify scale values：开关量，if/else 分支
    _v = _get(values, "Specify scale values")
    if _v is None:
        parts.append("Specify if filter has scale values for each section = off")
    elif _on(_v):
        parts.append("Specify if filter has scale values for each section = on")
    else:
        parts.append("Specify if filter has scale values for each section = off")
    # Scale Values：要填值或数据，取实例值或占位符
    _v = _get(values, "Scale Values")
    if _v in (None, ''):
        parts.append("Scale values for each second-order section = [ 1 1 ]")
    else:
        parts.append("Scale values for each second-order section = " + _one(_v))
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("Method to process input Columns as channels = (frame based)")
    elif _same(_v, "(frame based)"):
        parts.append("Method to process input Columns as channels = (frame based)")
    elif _same(_v, "Elements as channels (sample based)"):
        parts.append("Method to process input Columns as channels = Elements as channels (sample based)")
    else:
        parts.append("Method to process input Columns as channels = " + _one(_v))
    # View Filter Response：按钮型，只有帮助说明
    parts.append("View filter response")

