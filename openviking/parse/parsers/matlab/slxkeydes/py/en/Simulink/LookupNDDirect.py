# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Lookup Tables/Direct_Lookup_Table_n_D.md
"""块描述：LookupNDDirect（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "LookupNDDirect"
TITLE = "Direct Lookup Table (n-D)"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Lookup Tables/Direct_Lookup_Table_n_D.md",
    "HDL Coder/Lookup Tables/Direct_Lookup_Table_n_D.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Index into n-dimensional table to retrieve element, vector, or 2-D matrix"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Direct Lookup Table (n-D) block indexes into an n-dimensional table to retrieve an element, vector, or 2-D matrix. The first selection index corresponds to the top (or left) input port."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Index i1 input values scalar | vector"),
    ("Port_N", "input", "Index N input values scalar | vector"),
    ("T", "input", "Table data vector | matrix | N-D array"),
    ("Port_1", "output", "Output element, vector, or 2-D matrix scalar | vector | 2-D matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough", "Multidimensional Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of table dimensions", "Number of table dimensions", "Number of dimensions of table data", "choice", "2"),
    ("Make table an input", "Make table an input", "Provide table data as a block input", "toggle", "off"),
    ("Table data", "Table data", "Table of output values", "value", "[4 5 6; 16 19 20; 10 18 23]"),
    ("Inputs select this object from table", "Inputs select this object from table", "Specify whether output is an element, vector, or 2-D matrix", "value", "Element"),
    ("Diagnostic for out-of-range input", "Diagnostic for out-of-range input", "Block action when input is out of range", "choice", "Warning"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Interval between samples", "value", "-1"),
    ("Remove protection against out-of-range input in generated code", "Remove protection against out-of-range input in generated code", "Remove code that checks for out-of-range input values", "toggle", "off"),
    ("Table minimum", "Table minimum", "Minimum value table data can have", "value", "[]"),
    ("Table maximum", "Table maximum", "Maximum value table data can have", "value", "[]"),
    ("Table data type", "Table data type", "Data type of table data Inherit: Inherit from", "value", "'Table data'"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "Prevent fixed-point tools from overriding data types", "toggle", "off"),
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
    # Number of table dimensions：选择量，按文档取值分支
    _v = _get(values, "Number of table dimensions")
    if _v is None:
        parts.append("Number of dimensions of table data = 2")
    elif _same(_v, "2"):
        parts.append("Number of dimensions of table data = 2")
    elif _same(_v, "1"):
        parts.append("Number of dimensions of table data = 1")
    elif _same(_v, "3"):
        parts.append("Number of dimensions of table data = 3")
    elif _same(_v, "4"):
        parts.append("Number of dimensions of table data = 4")
    else:
        parts.append("Number of dimensions of table data = " + _one(_v))
    # Make table an input：开关量，if/else 分支
    _v = _get(values, "Make table an input")
    if _v is None:
        parts.append("Provide table data as a block input = off")
    elif _on(_v):
        parts.append("Provide table data as a block input = on")
    else:
        parts.append("Provide table data as a block input = off")
    # Table data：要填值或数据，取实例值或占位符
    _v = _get(values, "Table data")
    if _v in (None, ''):
        parts.append("Table of output values = [4 5 6; 16 19 20; 10 18 23]")
    else:
        parts.append("Table of output values = " + _one(_v))
    # Inputs select this object from table：要填值或数据，取实例值或占位符
    _v = _get(values, "Inputs select this object from table")
    if _v in (None, ''):
        parts.append("Specify whether output is an element, vector, or 2-D matrix = Element")
    else:
        parts.append("Specify whether output is an element, vector, or 2-D matrix = " + _one(_v))
    # Diagnostic for out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Diagnostic for out-of-range input")
    if _v is None:
        parts.append("Block action when input is out of range = Warning")
    elif _same(_v, "Warning"):
        parts.append("Block action when input is out of range = Warning")
    elif _same(_v, "None"):
        parts.append("Block action when input is out of range = None")
    elif _same(_v, "Error"):
        parts.append("Block action when input is out of range = Error")
    else:
        parts.append("Block action when input is out of range = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Interval between samples = -1")
    else:
        parts.append("Interval between samples = " + _one(_v))
    # Remove protection against out-of-range input in generated code：开关量，if/else 分支
    _v = _get(values, "Remove protection against out-of-range input in generated code")
    if _v is None:
        parts.append("Remove code that checks for out-of-range input values = off")
    elif _on(_v):
        parts.append("Remove code that checks for out-of-range input values = on")
    else:
        parts.append("Remove code that checks for out-of-range input values = off")
    # Table minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Table minimum")
    if _v in (None, ''):
        parts.append("Minimum value table data can have = []")
    else:
        parts.append("Minimum value table data can have = " + _one(_v))
    # Table maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Table maximum")
    if _v in (None, ''):
        parts.append("Maximum value table data can have = []")
    else:
        parts.append("Maximum value table data can have = " + _one(_v))
    # Table data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Table data type")
    if _v in (None, ''):
        parts.append("Data type of table data Inherit: Inherit from = 'Table data'")
    else:
        parts.append("Data type of table data Inherit: Inherit from = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")

