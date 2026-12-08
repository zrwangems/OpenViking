# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Sinks/Record.md
"""块描述：Record（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Record"
TITLE = "Record"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Sinks/Record.md",
    "Simulink/Sinks/XY_Graph.md",
    "HDL Coder/Sinks/XY_Graph.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "查看数据并将数据记录到工作区、文件或两者"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Record 模块或 XY Graph 模块将数据记录到工作区、文件，或同时记录到工作区和文件。将数据记录到文件时，您可以选择记录到 MAT 文件、MLDATX 文件、Excel® 文件或 Parquet 文件 (自 R2025a 起)。连接到 Record 模块的信号始终记录到仿真数据检查器。如果确定需要在仿真后保存数据，您可以将数据从 Record 模块导出到工作区或除 Parquet 文件以外的任何受支持文件类型。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "要记录的信号 scalar | vector | matrix | array | bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of input ports", "Number of input ports", "输入端口数", "value", "1"),
    ("Decimation", "Decimation", "抽取因子", "value", "1"),
    ("Limit data points to last", "Limit data points to last", "要记录的采样数", "value", "inf"),
    ("Select port", "Select port", "要为其指定输入处理模式的端口", "value", "1"),
    ("Input processing", "Input processing", "所选端口的输入处理模式 Elements as channels", "choice", "(sample-based)"),
    ("Record to workspace", "Record to workspace", "工作区记录选项", "toggle", "off"),
    ("Workspace variable name", "Workspace variable name", "包含所记录模块数据的工作区变量名称", "value", "recordout"),
    ("Record to file", "Record to file", "Log to file 选项", "toggle", "off"),
    ("File name", "File name", "包含所记录数据的文件名称", "value", "recording.mldatx"),
    ("File type", "File type", "所记录数据的文件类型", "choice", ".mldatx"),
    ("File location", "File location", "包含所记录数据的文件路径 working", "value", "directory"),
    ("Time", "Time", "用于将时间数据导出到 Excel 或 Parquet 文件的选项 Shared Time", "choice", "Columns"),
    ("Signal Attributes", "Signal Attributes", "要导出到 Excel 文件的信号属性 Data", "choice", "Type"),
    ("Compression Type", "Compression Type", "压缩选项 Fastest", "choice", "(snappy)"),
    ("Generate Sidecar", "Generate Sidecar", "生成 JSON sidecar 的选项", "toggle", "on"),
    ("Row Group Policy", "Row Group Policy", "在 Parquet 文件中分组行的选项 Row Group", "choice", "Height"),
    ("Row Group Policy Value", "Row Group Policy Value", "行组的高度或大小 auto", "value", "(default when Row Group Policy is Row Group Height )"),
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
        parts.append("输入端口数 = 1")
    else:
        parts.append("输入端口数 = " + _one(_v))
    # Decimation：要填值或数据，取实例值或占位符
    _v = _get(values, "Decimation")
    if _v in (None, ''):
        parts.append("抽取因子 = 1")
    else:
        parts.append("抽取因子 = " + _one(_v))
    # Limit data points to last：要填值或数据，取实例值或占位符
    _v = _get(values, "Limit data points to last")
    if _v in (None, ''):
        parts.append("要记录的采样数 = inf")
    else:
        parts.append("要记录的采样数 = " + _one(_v))
    # Select port：要填值或数据，取实例值或占位符
    _v = _get(values, "Select port")
    if _v in (None, ''):
        parts.append("要为其指定输入处理模式的端口 = 1")
    else:
        parts.append("要为其指定输入处理模式的端口 = " + _one(_v))
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("所选端口的输入处理模式 Elements as channels = (sample-based)")
    elif _same(_v, "(sample-based)"):
        parts.append("所选端口的输入处理模式 Elements as channels = (sample-based)")
    elif _same(_v, "Columns as channels (frame-based)"):
        parts.append("所选端口的输入处理模式 Elements as channels = Columns as channels (frame-based)")
    else:
        parts.append("所选端口的输入处理模式 Elements as channels = " + _one(_v))
    # Record to workspace：开关量，if/else 分支
    _v = _get(values, "Record to workspace")
    if _v is None:
        parts.append("工作区记录选项 = 关")
    elif _on(_v):
        parts.append("工作区记录选项 = 开")
    else:
        parts.append("工作区记录选项 = 关")
    # Workspace variable name：要填值或数据，取实例值或占位符
    _v = _get(values, "Workspace variable name")
    if _v in (None, ''):
        parts.append("包含所记录模块数据的工作区变量名称 = recordout")
    else:
        parts.append("包含所记录模块数据的工作区变量名称 = " + _one(_v))
    # Record to file：开关量，if/else 分支
    _v = _get(values, "Record to file")
    if _v is None:
        parts.append("Log to file 选项 = 关")
    elif _on(_v):
        parts.append("Log to file 选项 = 开")
    else:
        parts.append("Log to file 选项 = 关")
    # File name：要填值或数据，取实例值或占位符
    _v = _get(values, "File name")
    if _v in (None, ''):
        parts.append("包含所记录数据的文件名称 = recording.mldatx")
    else:
        parts.append("包含所记录数据的文件名称 = " + _one(_v))
    # File type：选择量，按文档取值分支
    _v = _get(values, "File type")
    if _v is None:
        parts.append("所记录数据的文件类型 = .mldatx")
    elif _same(_v, ".mldatx"):
        parts.append("所记录数据的文件类型 = .mldatx")
    elif _same(_v, ".mat"):
        parts.append("所记录数据的文件类型 = .mat")
    elif _same(_v, ".xslx"):
        parts.append("所记录数据的文件类型 = .xslx")
    elif _same(_v, ".parquet"):
        parts.append("所记录数据的文件类型 = .parquet")
    else:
        parts.append("所记录数据的文件类型 = " + _one(_v))
    # File location：要填值或数据，取实例值或占位符
    _v = _get(values, "File location")
    if _v in (None, ''):
        parts.append("包含所记录数据的文件路径 working = directory")
    else:
        parts.append("包含所记录数据的文件路径 working = " + _one(_v))
    # Time：选择量，按文档取值分支
    _v = _get(values, "Time")
    if _v is None:
        parts.append("用于将时间数据导出到 Excel 或 Parquet 文件的选项 Shared Time = Columns")
    elif _same(_v, "Columns"):
        parts.append("用于将时间数据导出到 Excel 或 Parquet 文件的选项 Shared Time = Columns")
    elif _same(_v, "Individual Time Columns"):
        parts.append("用于将时间数据导出到 Excel 或 Parquet 文件的选项 Shared Time = Individual Time Columns")
    else:
        parts.append("用于将时间数据导出到 Excel 或 Parquet 文件的选项 Shared Time = " + _one(_v))
    # Signal Attributes：选择量，按文档取值分支
    _v = _get(values, "Signal Attributes")
    if _v is None:
        parts.append("要导出到 Excel 文件的信号属性 Data = Type")
    elif _same(_v, "Type"):
        parts.append("要导出到 Excel 文件的信号属性 Data = Type")
    elif _same(_v, "Units"):
        parts.append("要导出到 Excel 文件的信号属性 Data = Units")
    elif _same(_v, "Port Index"):
        parts.append("要导出到 Excel 文件的信号属性 Data = Port Index")
    elif _same(_v, "Block Path"):
        parts.append("要导出到 Excel 文件的信号属性 Data = Block Path")
    elif _same(_v, "Interpolation"):
        parts.append("要导出到 Excel 文件的信号属性 Data = Interpolation")
    else:
        parts.append("要导出到 Excel 文件的信号属性 Data = " + _one(_v))
    # Compression Type：选择量，按文档取值分支
    _v = _get(values, "Compression Type")
    if _v is None:
        parts.append("压缩选项 Fastest = (snappy)")
    elif _same(_v, "(snappy)"):
        parts.append("压缩选项 Fastest = (snappy)")
    elif _same(_v, "Balanced for Size and Speed (gzip)"):
        parts.append("压缩选项 Fastest = Balanced for Size and Speed (gzip)")
    elif _same(_v, "Compact (brotli)"):
        parts.append("压缩选项 Fastest = Compact (brotli)")
    elif _same(_v, "None (uncompressed)"):
        parts.append("压缩选项 Fastest = None (uncompressed)")
    else:
        parts.append("压缩选项 Fastest = " + _one(_v))
    # Generate Sidecar：开关量，if/else 分支
    _v = _get(values, "Generate Sidecar")
    if _v is None:
        parts.append("生成 JSON sidecar 的选项 = 开")
    elif _on(_v):
        parts.append("生成 JSON sidecar 的选项 = 开")
    else:
        parts.append("生成 JSON sidecar 的选项 = 关")
    # Row Group Policy：选择量，按文档取值分支
    _v = _get(values, "Row Group Policy")
    if _v is None:
        parts.append("在 Parquet 文件中分组行的选项 Row Group = Height")
    elif _same(_v, "Height"):
        parts.append("在 Parquet 文件中分组行的选项 Row Group = Height")
    elif _same(_v, "Row Group Size (MB)"):
        parts.append("在 Parquet 文件中分组行的选项 Row Group = Row Group Size (MB)")
    else:
        parts.append("在 Parquet 文件中分组行的选项 Row Group = " + _one(_v))
    # Row Group Policy Value：要填值或数据，取实例值或占位符
    _v = _get(values, "Row Group Policy Value")
    if _v in (None, ''):
        parts.append("行组的高度或大小 auto = (default when Row Group Policy is Row Group Height )")
    else:
        parts.append("行组的高度或大小 auto = " + _one(_v))

