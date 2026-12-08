# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Signal Routing/Data_Store_Read.md
"""块描述：DataStoreRead（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DataStoreRead"
TITLE = "Data Store Read"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Signal Routing/Data_Store_Read.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Read data from data store"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Data Store Read block copies data from the named data store or a selected portion thereof to its output. More than one Data Store Read block can read from the same data store."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("IdxN", "input", "N th index signal scalar | vector"),
    ("Port_1", "output", "Values from specified data store scalar | vector | matrix | N-D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Data store name", "Data store name", "Name of data store from which block reads", "choice", "A"),
    ("Data store memory block", "Data store memory block", "Data Store Memory block name Read-only: block path", "value", None),
    ("Corresponding Data Store Write blocks", "Corresponding Data Store Write blocks", "List of corresponding Data Store Write blocks Read-only: block path", "value", None),
    ("Sample time", "Sample time", "Sample time", "value", "-1"),
    ("Elements in the array (Signals in the bus)", "Elements in the array (Signals in the bus)", "Elements in associated data store character vector", "value", None),
    ("Specify element(s) to select", "Specify element(s) to select", "MATLAB expression that defines element to select character vector", "value", None),
    ("Selected element(s)", "Selected element(s)", "List of selected elements character vector", "value", None),
    ("Enable indexing", "Enable indexing", "Enable indexing to specify subelements of data store element to read", "toggle", "off"),
    ("Number of dimensions", "Number of dimensions", "Number of dimensions of data store element", "value", "1"),
    ("Index mode", "Index mode", "Index mode", "choice", "One-based"),
    ("Index Option", "Index Option", "Index method for subelements Index vector", "value", "(dialog)"),
    ("Index", "Index", "Indices or starting index of subelements", "value", "1"),
    ("Output Size", "Output Size", "Size of range of subelements to read", "value", "1"),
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
    # Data store name：选择量，按文档取值分支
    _v = _get(values, "Data store name")
    if _v is None:
        parts.append("Name of data store from which block reads = A")
    elif _same(_v, "A"):
        parts.append("Name of data store from which block reads = A")
    elif _same(_v, "name of data store"):
        parts.append("Name of data store from which block reads = name of data store")
    else:
        parts.append("Name of data store from which block reads = " + _one(_v))
    # Data store memory block：要填值或数据，取实例值或占位符
    _v = _get(values, "Data store memory block")
    if _v not in (None, ''):
        parts.append("Data Store Memory block name Read-only: block path = " + _one(_v))
    # Corresponding Data Store Write blocks：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding Data Store Write blocks")
    if _v not in (None, ''):
        parts.append("List of corresponding Data Store Write blocks Read-only: block path = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time = -1")
    else:
        parts.append("Sample time = " + _one(_v))
    # Elements in the array (Signals in the bus)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elements in the array (Signals in the bus)")
    if _v not in (None, ''):
        parts.append("Elements in associated data store character vector = " + _one(_v))
    # Specify element(s) to select：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify element(s) to select")
    if _v not in (None, ''):
        parts.append("MATLAB expression that defines element to select character vector = " + _one(_v))
    # Selected element(s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Selected element(s)")
    if _v not in (None, ''):
        parts.append("List of selected elements character vector = " + _one(_v))
    # Enable indexing：开关量，if/else 分支
    _v = _get(values, "Enable indexing")
    if _v is None:
        parts.append("Enable indexing to specify subelements of data store element to read = off")
    elif _on(_v):
        parts.append("Enable indexing to specify subelements of data store element to read = on")
    else:
        parts.append("Enable indexing to specify subelements of data store element to read = off")
    # Number of dimensions：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of dimensions")
    if _v in (None, ''):
        parts.append("Number of dimensions of data store element = 1")
    else:
        parts.append("Number of dimensions of data store element = " + _one(_v))
    # Index mode：选择量，按文档取值分支
    _v = _get(values, "Index mode")
    if _v is None:
        parts.append("Index mode = One-based")
    elif _same(_v, "One-based"):
        parts.append("Index mode = One-based")
    elif _same(_v, "Zero-based"):
        parts.append("Index mode = Zero-based")
    else:
        parts.append("Index mode = " + _one(_v))
    # Index Option：要填值或数据，取实例值或占位符
    _v = _get(values, "Index Option")
    if _v in (None, ''):
        parts.append("Index method for subelements Index vector = (dialog)")
    else:
        parts.append("Index method for subelements Index vector = " + _one(_v))
    # Index：要填值或数据，取实例值或占位符
    _v = _get(values, "Index")
    if _v in (None, ''):
        parts.append("Indices or starting index of subelements = 1")
    else:
        parts.append("Indices or starting index of subelements = " + _one(_v))
    # Output Size：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Size")
    if _v in (None, ''):
        parts.append("Size of range of subelements to read = 1")
    else:
        parts.append("Size of range of subelements to read = " + _one(_v))

