# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox HDL Support/Comm Sinks/Error_Rate_Calculation.md
"""块描述：Error Rate Calculation（Communications Toolbox HDL Support，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Error Rate Calculation"
TITLE = "Error Rate Calculation"
TOOLBOX = "Communications Toolbox HDL Support"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox HDL Support/Comm Sinks/Error_Rate_Calculation.md",
    "Communications Toolbox/Comm Sinks/Error_Rate_Calculation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute bit error rate or symbol error rate of input data"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Error Rate Calculation block compares input data from a transmitter with input data from a receiver."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Tx", "input", "Transmitted data scalar | column vector"),
    ("Rx", "input", "Received data scalar | column vector"),
    ("Sel", "input", "Sample indices positive integer | column vector of positive integers"),
    ("Rst", "input", "Reset error count scalar"),
    ("Out", "output", "Difference between transmitted and received data column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Receive delay", "Receive delay", "Received signal delay", "value", "0"),
    ("Computation delay", "Computation delay", "Computation delay", "value", "0"),
    ("Computation mode", "Computation mode", "Samples to consider", "choice", "Entire frame"),
    ("Selected samples from frame", "Selected samples from frame", "Sample indices", "value", "[]"),
    ("Output data", "Output data", "Output data location", "choice", "Workspace"),
    ("Variable name", "Variable name", "Output data variable name", "value", "ErrorVec"),
    ("Reset port", "Reset port", "Option to add Rst input port", "toggle", "off"),
    ("Stop simulation", "Stop simulation", "Option to stop simulation after specified number of errors or comparisons", "toggle", "off"),
    ("Target number of errors", "Target number of errors", "Option to stop simulation after specified number of errors", "value", "100"),
    ("Maximum number of symbols", "Maximum number of symbols", "Option to stop simulation after comparing specified number of symbols", "value", "1e6"),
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
    # Receive delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Receive delay")
    if _v in (None, ''):
        parts.append("Received signal delay = 0")
    else:
        parts.append("Received signal delay = " + _one(_v))
    # Computation delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Computation delay")
    if _v in (None, ''):
        parts.append("Computation delay = 0")
    else:
        parts.append("Computation delay = " + _one(_v))
    # Computation mode：选择量，按文档取值分支
    _v = _get(values, "Computation mode")
    if _v is None:
        parts.append("Samples to consider = Entire frame")
    elif _same(_v, "Entire frame"):
        parts.append("Samples to consider = Entire frame")
    elif _same(_v, "Select samples from mask"):
        parts.append("Samples to consider = Select samples from mask")
    elif _same(_v, "Select samples from port"):
        parts.append("Samples to consider = Select samples from port")
    else:
        parts.append("Samples to consider = " + _one(_v))
    # Selected samples from frame：要填值或数据，取实例值或占位符
    _v = _get(values, "Selected samples from frame")
    if _v in (None, ''):
        parts.append("Sample indices = []")
    else:
        parts.append("Sample indices = " + _one(_v))
    # Output data：选择量，按文档取值分支
    _v = _get(values, "Output data")
    if _v is None:
        parts.append("Output data location = Workspace")
    elif _same(_v, "Workspace"):
        parts.append("Output data location = Workspace")
    elif _same(_v, "Port"):
        parts.append("Output data location = Port")
    else:
        parts.append("Output data location = " + _one(_v))
    # Variable name：要填值或数据，取实例值或占位符
    _v = _get(values, "Variable name")
    if _v in (None, ''):
        parts.append("Output data variable name = ErrorVec")
    else:
        parts.append("Output data variable name = " + _one(_v))
    # Reset port：开关量，if/else 分支
    _v = _get(values, "Reset port")
    if _v is None:
        parts.append("Option to add Rst input port = off")
    elif _on(_v):
        parts.append("Option to add Rst input port = on")
    else:
        parts.append("Option to add Rst input port = off")
    # Stop simulation：开关量，if/else 分支
    _v = _get(values, "Stop simulation")
    if _v is None:
        parts.append("Option to stop simulation after specified number of errors or comparisons = off")
    elif _on(_v):
        parts.append("Option to stop simulation after specified number of errors or comparisons = on")
    else:
        parts.append("Option to stop simulation after specified number of errors or comparisons = off")
    # Target number of errors：要填值或数据，取实例值或占位符
    _v = _get(values, "Target number of errors")
    if _v in (None, ''):
        parts.append("Option to stop simulation after specified number of errors = 100")
    else:
        parts.append("Option to stop simulation after specified number of errors = " + _one(_v))
    # Maximum number of symbols：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of symbols")
    if _v in (None, ''):
        parts.append("Option to stop simulation after comparing specified number of symbols = 1e6")
    else:
        parts.append("Option to stop simulation after comparing specified number of symbols = " + _one(_v))

