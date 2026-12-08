# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Signal Routing/Data_Store_Memory.md
"""块描述：DataStoreMemory（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DataStoreMemory"
TITLE = "Data Store Memory"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Signal Routing/Data_Store_Memory.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Define data store"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Data Store Memory block defines and initializes a named shared data store, which is a memory region usable by Data Store Read and Data Store Write blocks that specify the same data store name."

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough", "Multidimensional Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Data store name", "Data store name", "Name for data store", "value", "A"),
    ("Rename All", "Rename All", "Option to rename data store throughout model button", "action", None),
    ("Data store reference", "Data store reference", "To access the memory defined in higher-level model", "toggle", "off"),
    ("Corresponding Data Store Read/Write blocks", "Corresponding Data Store Read/Write blocks", "Path to connected Data Store Read/Write blocks block path", "value", None),
    ("Initial value", "Initial value", "Initial value of data store", "value", "0"),
    ("Minimum", "Minimum", "Minimum output value for range checking", "value", "[]"),
    ("Maximum", "Maximum", "Maximum output value for range checking", "value", "[]"),
    ("Data type", "Data type", "Output data type", "value", "Inherit: auto"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "Option to prevent fixed-point tools from overriding Output data type", "toggle", "off"),
    ("Dimensions (-1 to infer from Initial value)", "Dimensions (-1 to infer from Initial value)", "Dimensions of data store", "value", "-1"),
    ("Interpret vector parameters as 1-D", "Interpret vector parameters as 1-D", "Option to interpret vectors as 1-D", "toggle", "on"),
    ("Signal type", "Signal type", "Complexity of data store values", "choice", "auto"),
    ("Share across model instances", "Share across model instances", "Option to allow Model blocks to read from the same data store", "toggle", "off"),
    ("Data store name must resolve to Simulink signal object", "Data store name must resolve to Simulink signal object", "Option to resolve data store name to Simulink signal object", "toggle", "off"),
    ("Detect Read Before Write", "Detect Read Before Write", "Action when model attempts to read data before writing in current time step", "choice", "warning"),
    ("Detect Write After Read", "Detect Write After Read", "Action when block attempts to write after reading in same time step", "choice", "warning"),
    ("Detect Write After Write", "Detect Write After Write", "Action when model writes twice in same time step", "choice", "warning"),
    ("Log data store data", "Log data store data", "Option to log data store data", "toggle", "off"),
    ("Logging name", "Logging name", "Name associated with logged signal data", "choice", "Use data store name"),
    ("Limit data points to last", "Limit data points to last", "Option to discard all but last", "value", "N data points 5000"),
    ("Decimation", "Decimation", "Option to log every", "value", "N th data point 2"),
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
    # Data store name：要填值或数据，取实例值或占位符
    _v = _get(values, "Data store name")
    if _v in (None, ''):
        parts.append("Name for data store = A")
    else:
        parts.append("Name for data store = " + _one(_v))
    # Rename All：按钮型，只有帮助说明
    parts.append("Option to rename data store throughout model")
    # Data store reference：开关量，if/else 分支
    _v = _get(values, "Data store reference")
    if _v is None:
        parts.append("To access the memory defined in higher-level model = off")
    elif _on(_v):
        parts.append("To access the memory defined in higher-level model = on")
    else:
        parts.append("To access the memory defined in higher-level model = off")
    # Corresponding Data Store Read/Write blocks：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding Data Store Read/Write blocks")
    if _v not in (None, ''):
        parts.append("Path to connected Data Store Read/Write blocks block path = " + _one(_v))
    # Initial value：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial value")
    if _v in (None, ''):
        parts.append("Initial value of data store = 0")
    else:
        parts.append("Initial value of data store = " + _one(_v))
    # Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("Minimum output value for range checking = []")
    else:
        parts.append("Minimum output value for range checking = " + _one(_v))
    # Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("Maximum output value for range checking = []")
    else:
        parts.append("Maximum output value for range checking = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("Output data type = Inherit: auto")
    else:
        parts.append("Output data type = " + _one(_v))
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("Option to prevent fixed-point tools from overriding Output data type = off")
    elif _on(_v):
        parts.append("Option to prevent fixed-point tools from overriding Output data type = on")
    else:
        parts.append("Option to prevent fixed-point tools from overriding Output data type = off")
    # Dimensions (-1 to infer from Initial value)：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimensions (-1 to infer from Initial value)")
    if _v in (None, ''):
        parts.append("Dimensions of data store = -1")
    else:
        parts.append("Dimensions of data store = " + _one(_v))
    # Interpret vector parameters as 1-D：开关量，if/else 分支
    _v = _get(values, "Interpret vector parameters as 1-D")
    if _v is None:
        parts.append("Option to interpret vectors as 1-D = on")
    elif _on(_v):
        parts.append("Option to interpret vectors as 1-D = on")
    else:
        parts.append("Option to interpret vectors as 1-D = off")
    # Signal type：选择量，按文档取值分支
    _v = _get(values, "Signal type")
    if _v is None:
        parts.append("Complexity of data store values = auto")
    elif _same(_v, "auto"):
        parts.append("Complexity of data store values = auto")
    elif _same(_v, "real"):
        parts.append("Complexity of data store values = real")
    elif _same(_v, "complex"):
        parts.append("Complexity of data store values = complex")
    else:
        parts.append("Complexity of data store values = " + _one(_v))
    # Share across model instances：开关量，if/else 分支
    _v = _get(values, "Share across model instances")
    if _v is None:
        parts.append("Option to allow Model blocks to read from the same data store = off")
    elif _on(_v):
        parts.append("Option to allow Model blocks to read from the same data store = on")
    else:
        parts.append("Option to allow Model blocks to read from the same data store = off")
    # Data store name must resolve to Simulink signal object：开关量，if/else 分支
    _v = _get(values, "Data store name must resolve to Simulink signal object")
    if _v is None:
        parts.append("Option to resolve data store name to Simulink signal object = off")
    elif _on(_v):
        parts.append("Option to resolve data store name to Simulink signal object = on")
    else:
        parts.append("Option to resolve data store name to Simulink signal object = off")
    # Detect Read Before Write：选择量，按文档取值分支
    _v = _get(values, "Detect Read Before Write")
    if _v is None:
        parts.append("Action when model attempts to read data before writing in current time step = warning")
    elif _same(_v, "warning"):
        parts.append("Action when model attempts to read data before writing in current time step = warning")
    elif _same(_v, "none"):
        parts.append("Action when model attempts to read data before writing in current time step = none")
    elif _same(_v, "error"):
        parts.append("Action when model attempts to read data before writing in current time step = error")
    else:
        parts.append("Action when model attempts to read data before writing in current time step = " + _one(_v))
    # Detect Write After Read：选择量，按文档取值分支
    _v = _get(values, "Detect Write After Read")
    if _v is None:
        parts.append("Action when block attempts to write after reading in same time step = warning")
    elif _same(_v, "warning"):
        parts.append("Action when block attempts to write after reading in same time step = warning")
    elif _same(_v, "none"):
        parts.append("Action when block attempts to write after reading in same time step = none")
    elif _same(_v, "error"):
        parts.append("Action when block attempts to write after reading in same time step = error")
    else:
        parts.append("Action when block attempts to write after reading in same time step = " + _one(_v))
    # Detect Write After Write：选择量，按文档取值分支
    _v = _get(values, "Detect Write After Write")
    if _v is None:
        parts.append("Action when model writes twice in same time step = warning")
    elif _same(_v, "warning"):
        parts.append("Action when model writes twice in same time step = warning")
    elif _same(_v, "none"):
        parts.append("Action when model writes twice in same time step = none")
    elif _same(_v, "error"):
        parts.append("Action when model writes twice in same time step = error")
    else:
        parts.append("Action when model writes twice in same time step = " + _one(_v))
    # Log data store data：开关量，if/else 分支
    _v = _get(values, "Log data store data")
    if _v is None:
        parts.append("Option to log data store data = off")
    elif _on(_v):
        parts.append("Option to log data store data = on")
    else:
        parts.append("Option to log data store data = off")
    # Logging name：选择量，按文档取值分支
    _v = _get(values, "Logging name")
    if _v is None:
        parts.append("Name associated with logged signal data = Use data store name")
    elif _same(_v, "Use data store name"):
        parts.append("Name associated with logged signal data = Use data store name")
    elif _same(_v, "Custom"):
        parts.append("Name associated with logged signal data = Custom")
    else:
        parts.append("Name associated with logged signal data = " + _one(_v))
    # Limit data points to last：要填值或数据，取实例值或占位符
    _v = _get(values, "Limit data points to last")
    if _v in (None, ''):
        parts.append("Option to discard all but last = N data points 5000")
    else:
        parts.append("Option to discard all but last = " + _one(_v))
    # Decimation：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation")
    if _v in (None, ''):
        parts.append("Option to log every = N th data point 2")
    else:
        parts.append("Option to log every = " + _one(_v))

