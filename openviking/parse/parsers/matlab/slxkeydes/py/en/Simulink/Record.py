# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Sinks/Record.md
"""块描述：Record（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Record"
TITLE = "Record"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Sinks/Record.md",
    "Simulink/Sinks/XY_Graph.md",
    "HDL Coder/Sinks/XY_Graph.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "View and log data to the workspace, a file, or both"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Record block or the XY Graph block to record data to the workspace, a file, or to both the workspace and a file."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Signal to record scalar | vector | matrix | array | bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of input ports", "Number of input ports", "Number of input ports", "value", "1"),
    ("Decimation", "Decimation", "Decimation factor", "value", "1"),
    ("Limit data points to last", "Limit data points to last", "Number of samples to log", "value", "inf"),
    ("Select port", "Select port", "Port for which to specify input processing mode", "value", "1"),
    ("Input processing", "Input processing", "Input processing mode for selected port Elements as channels", "choice", "(sample-based)"),
    ("Record to workspace", "Record to workspace", "Workspace logging option", "toggle", "off"),
    ("Workspace variable name", "Workspace variable name", "Name for workspace variable that contains logged block data", "value", "recordout"),
    ("Record to file", "Record to file", "Log to file option", "toggle", "off"),
    ("File name", "File name", "Name of file with logged data", "value", "recording.mldatx"),
    ("File type", "File type", "Type of file for logged data", "choice", ".mldatx"),
    ("File location", "File location", "Path to file with logged data working", "value", "directory"),
    ("Time", "Time", "Options for exporting time data to Excel or Parquet file Shared Time", "choice", "Columns"),
    ("Signal Attributes", "Signal Attributes", "Signal attributes to export to Excel file Data", "choice", "Type"),
    ("Compression Type", "Compression Type", "Compression options Fastest", "choice", "(snappy)"),
    ("Generate Sidecar", "Generate Sidecar", "Option to generate JSON sidecar", "toggle", "on"),
    ("Row Group Policy", "Row Group Policy", "Options for grouping rows in Parquet file Row Group", "choice", "Height"),
    ("Row Group Policy Value", "Row Group Policy Value", "Height or size of row group auto", "value", "(default when Row Group Policy is Row Group Height )"),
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
    # Number of input ports：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of input ports")
    if _v in (None, ''):
        parts.append("Number of input ports = 1")
    else:
        parts.append("Number of input ports = " + _one(_v))
    # Decimation：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation")
    if _v in (None, ''):
        parts.append("Decimation factor = 1")
    else:
        parts.append("Decimation factor = " + _one(_v))
    # Limit data points to last：要填值或数据，取实例值或占位符
    _v = _get(values, "Limit data points to last")
    if _v in (None, ''):
        parts.append("Number of samples to log = inf")
    else:
        parts.append("Number of samples to log = " + _one(_v))
    # Select port：要填值或数据，取实例值或占位符
    _v = _get(values, "Select port")
    if _v in (None, ''):
        parts.append("Port for which to specify input processing mode = 1")
    else:
        parts.append("Port for which to specify input processing mode = " + _one(_v))
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("Input processing mode for selected port Elements as channels = (sample-based)")
    elif _same(_v, "(sample-based)"):
        parts.append("Input processing mode for selected port Elements as channels = (sample-based)")
    elif _same(_v, "Columns as channels (frame-based)"):
        parts.append("Input processing mode for selected port Elements as channels = Columns as channels (frame-based)")
    else:
        parts.append("Input processing mode for selected port Elements as channels = " + _one(_v))
    # Record to workspace：开关量，if/else 分支
    _v = _get(values, "Record to workspace")
    if _v is None:
        parts.append("Workspace logging option = off")
    elif _on(_v):
        parts.append("Workspace logging option = on")
    else:
        parts.append("Workspace logging option = off")
    # Workspace variable name：要填值或数据，取实例值或占位符
    _v = _get(values, "Workspace variable name")
    if _v in (None, ''):
        parts.append("Name for workspace variable that contains logged block data = recordout")
    else:
        parts.append("Name for workspace variable that contains logged block data = " + _one(_v))
    # Record to file：开关量，if/else 分支
    _v = _get(values, "Record to file")
    if _v is None:
        parts.append("Log to file option = off")
    elif _on(_v):
        parts.append("Log to file option = on")
    else:
        parts.append("Log to file option = off")
    # File name：要填值或数据，取实例值或占位符
    _v = _get(values, "File name")
    if _v in (None, ''):
        parts.append("Name of file with logged data = recording.mldatx")
    else:
        parts.append("Name of file with logged data = " + _one(_v))
    # File type：选择量，按文档取值分支
    _v = _get(values, "File type")
    if _v is None:
        parts.append("Type of file for logged data = .mldatx")
    elif _same(_v, ".mldatx"):
        parts.append("Type of file for logged data = .mldatx")
    elif _same(_v, ".mat"):
        parts.append("Type of file for logged data = .mat")
    elif _same(_v, ".xslx"):
        parts.append("Type of file for logged data = .xslx")
    elif _same(_v, ".parquet"):
        parts.append("Type of file for logged data = .parquet")
    else:
        parts.append("Type of file for logged data = " + _one(_v))
    # File location：要填值或数据，取实例值或占位符
    _v = _get(values, "File location")
    if _v in (None, ''):
        parts.append("Path to file with logged data working = directory")
    else:
        parts.append("Path to file with logged data working = " + _one(_v))
    # Time：选择量，按文档取值分支
    _v = _get(values, "Time")
    if _v is None:
        parts.append("Options for exporting time data to Excel or Parquet file Shared Time = Columns")
    elif _same(_v, "Columns"):
        parts.append("Options for exporting time data to Excel or Parquet file Shared Time = Columns")
    elif _same(_v, "Individual Time Columns"):
        parts.append("Options for exporting time data to Excel or Parquet file Shared Time = Individual Time Columns")
    else:
        parts.append("Options for exporting time data to Excel or Parquet file Shared Time = " + _one(_v))
    # Signal Attributes：选择量，按文档取值分支
    _v = _get(values, "Signal Attributes")
    if _v is None:
        parts.append("Signal attributes to export to Excel file Data = Type")
    elif _same(_v, "Type"):
        parts.append("Signal attributes to export to Excel file Data = Type")
    elif _same(_v, "Units"):
        parts.append("Signal attributes to export to Excel file Data = Units")
    elif _same(_v, "Port Index"):
        parts.append("Signal attributes to export to Excel file Data = Port Index")
    elif _same(_v, "Block Path"):
        parts.append("Signal attributes to export to Excel file Data = Block Path")
    elif _same(_v, "Interpolation"):
        parts.append("Signal attributes to export to Excel file Data = Interpolation")
    else:
        parts.append("Signal attributes to export to Excel file Data = " + _one(_v))
    # Compression Type：选择量，按文档取值分支
    _v = _get(values, "Compression Type")
    if _v is None:
        parts.append("Compression options Fastest = (snappy)")
    elif _same(_v, "(snappy)"):
        parts.append("Compression options Fastest = (snappy)")
    elif _same(_v, "Balanced for Size and Speed (gzip)"):
        parts.append("Compression options Fastest = Balanced for Size and Speed (gzip)")
    elif _same(_v, "Compact (brotli)"):
        parts.append("Compression options Fastest = Compact (brotli)")
    elif _same(_v, "None (uncompressed)"):
        parts.append("Compression options Fastest = None (uncompressed)")
    else:
        parts.append("Compression options Fastest = " + _one(_v))
    # Generate Sidecar：开关量，if/else 分支
    _v = _get(values, "Generate Sidecar")
    if _v is None:
        parts.append("Option to generate JSON sidecar = on")
    elif _on(_v):
        parts.append("Option to generate JSON sidecar = on")
    else:
        parts.append("Option to generate JSON sidecar = off")
    # Row Group Policy：选择量，按文档取值分支
    _v = _get(values, "Row Group Policy")
    if _v is None:
        parts.append("Options for grouping rows in Parquet file Row Group = Height")
    elif _same(_v, "Height"):
        parts.append("Options for grouping rows in Parquet file Row Group = Height")
    elif _same(_v, "Row Group Size (MB)"):
        parts.append("Options for grouping rows in Parquet file Row Group = Row Group Size (MB)")
    else:
        parts.append("Options for grouping rows in Parquet file Row Group = " + _one(_v))
    # Row Group Policy Value：要填值或数据，取实例值或占位符
    _v = _get(values, "Row Group Policy Value")
    if _v in (None, ''):
        parts.append("Height or size of row group auto = (default when Row Group Policy is Row Group Height )")
    else:
        parts.append("Height or size of row group auto = " + _one(_v))

