# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Sources/From_Spreadsheet.md
"""块描述：FromSpreadsheet（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FromSpreadsheet"
TITLE = "From Spreadsheet"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Sources/From_Spreadsheet.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Read data from spreadsheet"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The From Spreadsheet block reads data from Microsoft® Excel® (all platforms) or CSV (Microsoft Windows® platform with Microsoft Office installed only) spreadsheets and outputs the data as a signal."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "Data from spreadsheet scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Zero-Crossing Detection",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("File name", "File name", "Full path and file name", "choice", "untitled.xlsx"),
    ("Sheet name", "Sheet name", "Name of sheet in spreadsheet", "choice", "Sheet1"),
    ("Range", "Range", "Cell range entire range of used cells in", "choice", "sheet"),
    ("Output data type", "Output data type", "Output data type", "value", "Inherit: auto"),
    ("Treat first column as", "Treat first column as", "Time or data", "choice", "Time"),
    ("Sample time", "Sample time", "Sampling period and offset", "value", "0"),
    ("Data extrapolation before first data point", "Data extrapolation before first data point", "Extrapolation method for simulation times before initial time stamp in spreadsheet", "choice", "Linear extrapolation"),
    ("Data interpolation within time range", "Data interpolation within time range", "Interpolation method for simulation times that fall between two time stamps in spreadsheet", "choice", "Linear interpolation"),
    ("Data extrapolation after last data point", "Data extrapolation after last data point", "Extrapolation method for simulation times after last time stamp in spreadsheet", "choice", "Linear extrapolation"),
    ("Output after last data point", "Output after last data point", "Action after last data point", "choice", "Repeating sequence"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "Option to enable zero-crossing detection", "toggle", "off"),
    ("Mode", "Mode", "Category of data to specify", "value", "Inherit"),
    ("Data type override", "Data type override", "Specify data type override mode for this signal", "choice", "Inherit"),
    ("Signedness", "Signedness", "Specify signed or unsigned", "choice", "Signed"),
    ("Scaling", "Scaling", "Method for scaling fixed-point data", "choice", "Binary point"),
    ("Word length", "Word length", "Bit size of the word that holds the quantized integer", "value", "16"),
    ("Fraction length", "Fraction length", "Specify fraction length for fixed-point data type", "value", "0"),
    ("Slope", "Slope", "Specify slope for the fixed-point data type", "value", "2^0"),
    ("Bias", "Bias", "Specify bias for the fixed-point data type", "value", "0"),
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
    # File name：选择量，按文档取值分支
    _v = _get(values, "File name")
    if _v is None:
        parts.append("Full path and file name = untitled.xlsx")
    elif _same(_v, "untitled.xlsx"):
        parts.append("Full path and file name = untitled.xlsx")
    elif _same(_v, "full path"):
        parts.append("Full path and file name = full path")
    elif _same(_v, "relative path"):
        parts.append("Full path and file name = relative path")
    else:
        parts.append("Full path and file name = " + _one(_v))
    # Sheet name：选择量，按文档取值分支
    _v = _get(values, "Sheet name")
    if _v is None:
        parts.append("Name of sheet in spreadsheet = Sheet1")
    elif _same(_v, "Sheet1"):
        parts.append("Name of sheet in spreadsheet = Sheet1")
    elif _same(_v, "sheet name"):
        parts.append("Name of sheet in spreadsheet = sheet name")
    else:
        parts.append("Name of sheet in spreadsheet = " + _one(_v))
    # Range：选择量，按文档取值分支
    _v = _get(values, "Range")
    if _v is None:
        parts.append("Cell range entire range of used cells in = sheet")
    elif _same(_v, "sheet"):
        parts.append("Cell range entire range of used cells in = sheet")
    elif _same(_v, "comma-separated list of column: row"):
        parts.append("Cell range entire range of used cells in = comma-separated list of column: row")
    else:
        parts.append("Cell range entire range of used cells in = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("Output data type = Inherit: auto")
    else:
        parts.append("Output data type = " + _one(_v))
    # Treat first column as：选择量，按文档取值分支
    _v = _get(values, "Treat first column as")
    if _v is None:
        parts.append("Time or data = Time")
    elif _same(_v, "Time"):
        parts.append("Time or data = Time")
    elif _same(_v, "Data"):
        parts.append("Time or data = Data")
    else:
        parts.append("Time or data = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sampling period and offset = 0")
    else:
        parts.append("Sampling period and offset = " + _one(_v))
    # Data extrapolation before first data point：选择量，按文档取值分支
    _v = _get(values, "Data extrapolation before first data point")
    if _v is None:
        parts.append("Extrapolation method for simulation times before initial time stamp in spreadsheet = Linear extrapolation")
    elif _same(_v, "Linear extrapolation"):
        parts.append("Extrapolation method for simulation times before initial time stamp in spreadsheet = Linear extrapolation")
    elif _same(_v, "Hold first value"):
        parts.append("Extrapolation method for simulation times before initial time stamp in spreadsheet = Hold first value")
    elif _same(_v, "Ground value"):
        parts.append("Extrapolation method for simulation times before initial time stamp in spreadsheet = Ground value")
    else:
        parts.append("Extrapolation method for simulation times before initial time stamp in spreadsheet = " + _one(_v))
    # Data interpolation within time range：选择量，按文档取值分支
    _v = _get(values, "Data interpolation within time range")
    if _v is None:
        parts.append("Interpolation method for simulation times that fall between two time stamps in spreadsheet = Linear interpolation")
    elif _same(_v, "Linear interpolation"):
        parts.append("Interpolation method for simulation times that fall between two time stamps in spreadsheet = Linear interpolation")
    elif _same(_v, "Zero order hold"):
        parts.append("Interpolation method for simulation times that fall between two time stamps in spreadsheet = Zero order hold")
    else:
        parts.append("Interpolation method for simulation times that fall between two time stamps in spreadsheet = " + _one(_v))
    # Data extrapolation after last data point：选择量，按文档取值分支
    _v = _get(values, "Data extrapolation after last data point")
    if _v is None:
        parts.append("Extrapolation method for simulation times after last time stamp in spreadsheet = Linear extrapolation")
    elif _same(_v, "Linear extrapolation"):
        parts.append("Extrapolation method for simulation times after last time stamp in spreadsheet = Linear extrapolation")
    elif _same(_v, "Hold last value"):
        parts.append("Extrapolation method for simulation times after last time stamp in spreadsheet = Hold last value")
    elif _same(_v, "Ground value"):
        parts.append("Extrapolation method for simulation times after last time stamp in spreadsheet = Ground value")
    else:
        parts.append("Extrapolation method for simulation times after last time stamp in spreadsheet = " + _one(_v))
    # Output after last data point：选择量，按文档取值分支
    _v = _get(values, "Output after last data point")
    if _v is None:
        parts.append("Action after last data point = Repeating sequence")
    elif _same(_v, "Repeating sequence"):
        parts.append("Action after last data point = Repeating sequence")
    elif _same(_v, "Hold final value"):
        parts.append("Action after last data point = Hold final value")
    elif _same(_v, "Ground value"):
        parts.append("Action after last data point = Ground value")
    else:
        parts.append("Action after last data point = " + _one(_v))
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("Option to enable zero-crossing detection = off")
    elif _on(_v):
        parts.append("Option to enable zero-crossing detection = on")
    else:
        parts.append("Option to enable zero-crossing detection = off")
    # Mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("Category of data to specify = Inherit")
    else:
        parts.append("Category of data to specify = " + _one(_v))
    # Data type override：选择量，按文档取值分支
    _v = _get(values, "Data type override")
    if _v is None:
        parts.append("Specify data type override mode for this signal = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("Specify data type override mode for this signal = Inherit")
    elif _same(_v, "Off"):
        parts.append("Specify data type override mode for this signal = Off")
    else:
        parts.append("Specify data type override mode for this signal = " + _one(_v))
    # Signedness：选择量，按文档取值分支
    _v = _get(values, "Signedness")
    if _v is None:
        parts.append("Specify signed or unsigned = Signed")
    elif _same(_v, "Signed"):
        parts.append("Specify signed or unsigned = Signed")
    elif _same(_v, "Unsigned"):
        parts.append("Specify signed or unsigned = Unsigned")
    else:
        parts.append("Specify signed or unsigned = " + _one(_v))
    # Scaling：选择量，按文档取值分支
    _v = _get(values, "Scaling")
    if _v is None:
        parts.append("Method for scaling fixed-point data = Binary point")
    elif _same(_v, "Binary point"):
        parts.append("Method for scaling fixed-point data = Binary point")
    elif _same(_v, "Best precision"):
        parts.append("Method for scaling fixed-point data = Best precision")
    elif _same(_v, "Slope and bias"):
        parts.append("Method for scaling fixed-point data = Slope and bias")
    else:
        parts.append("Method for scaling fixed-point data = " + _one(_v))
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("Bit size of the word that holds the quantized integer = 16")
    else:
        parts.append("Bit size of the word that holds the quantized integer = " + _one(_v))
    # Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v in (None, ''):
        parts.append("Specify fraction length for fixed-point data type = 0")
    else:
        parts.append("Specify fraction length for fixed-point data type = " + _one(_v))
    # Slope：要填值或数据，取实例值或占位符
    _v = _get(values, "Slope")
    if _v in (None, ''):
        parts.append("Specify slope for the fixed-point data type = 2^0")
    else:
        parts.append("Specify slope for the fixed-point data type = " + _one(_v))
    # Bias：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias")
    if _v in (None, ''):
        parts.append("Specify bias for the fixed-point data type = 0")
    else:
        parts.append("Specify bias for the fixed-point data type = " + _one(_v))

