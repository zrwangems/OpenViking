# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Sources/Playback.md
"""块描述：Playback（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Playback"
TITLE = "Playback"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Sources/Playback.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Load data from workspace, file, or Simulation Data Inspector"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Playback block to load input data for simulation. The Playback block supports loading real or complex signals with fixed or variable dimensions, discrete and continuous signals, and messages."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "Data loaded from workspace, file, or Simulation Data Inspector scalar | vector | matrix | array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals", "Zero-Crossing Detection")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of Ports", "Number of Ports", "Number of output ports", "value", "0"),
    ("Data Type", "Data Type", "Output data type for each port", "value", "Inherit: auto"),
    ("Complexity", "Complexity", "Complexity of each port", "choice", "\"auto\""),
    ("Units", "Units", "Physical units for each port", "choice", "inherit"),
    ("Sample time", "Sample time", "Output sample period and optional time offset", "value", "-1"),
    ("Dimensions", "Dimensions", "Dimensions of each port", "value", "\" \""),
    ("Dimension Mode", "Dimension Mode", "Dimension mode of each port", "choice", "\"auto\""),
    ("Before first point", "Before first point", "Extrapolation method to determine block output before first data point in loaded data", "choice", "Linear"),
    ("After last point", "After last point", "Extrapolation method to determine block output after final data point in loaded data", "choice", "Linear"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "Zero-crossing detection", "choice", "'off'"),
    ("Signals", "Signals", "Information about signals added to Playback block Simulink.playback.Signal object", "value", None),
    ("Table Placement", "Table Placement", "Position of table visualization", "choice", "Bottom"),
    ("Time Values", "Time Values", "Time-based column organization options Union", "choice", "Time"),
    ("Use Signal Interpolation", "Use Signal Interpolation", "Option to interpolate missing data values", "toggle", "off"),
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
    # Number of Ports：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Ports")
    if _v in (None, ''):
        parts.append("Number of output ports = 0")
    else:
        parts.append("Number of output ports = " + _one(_v))
    # Data Type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data Type")
    if _v in (None, ''):
        parts.append("Output data type for each port = Inherit: auto")
    else:
        parts.append("Output data type for each port = " + _one(_v))
    # Complexity：选择量，按文档取值分支
    _v = _get(values, "Complexity")
    if _v is None:
        parts.append("Complexity of each port = \"auto\"")
    elif _same(_v, "\"auto\""):
        parts.append("Complexity of each port = \"auto\"")
    elif _same(_v, "\"real\""):
        parts.append("Complexity of each port = \"real\"")
    elif _same(_v, "\"complex\""):
        parts.append("Complexity of each port = \"complex\"")
    else:
        parts.append("Complexity of each port = " + _one(_v))
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("Physical units for each port = inherit")
    elif _same(_v, "inherit"):
        parts.append("Physical units for each port = inherit")
    elif _same(_v, "supported physical unit"):
        parts.append("Physical units for each port = supported physical unit")
    else:
        parts.append("Physical units for each port = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Output sample period and optional time offset = -1")
    else:
        parts.append("Output sample period and optional time offset = " + _one(_v))
    # Dimensions：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimensions")
    if _v in (None, ''):
        parts.append("Dimensions of each port = \" \"")
    else:
        parts.append("Dimensions of each port = " + _one(_v))
    # Dimension Mode：选择量，按文档取值分支
    _v = _get(values, "Dimension Mode")
    if _v is None:
        parts.append("Dimension mode of each port = \"auto\"")
    elif _same(_v, "\"auto\""):
        parts.append("Dimension mode of each port = \"auto\"")
    elif _same(_v, "\"Fixed\""):
        parts.append("Dimension mode of each port = \"Fixed\"")
    elif _same(_v, "\"Variable\""):
        parts.append("Dimension mode of each port = \"Variable\"")
    else:
        parts.append("Dimension mode of each port = " + _one(_v))
    # Before first point：选择量，按文档取值分支
    _v = _get(values, "Before first point")
    if _v is None:
        parts.append("Extrapolation method to determine block output before first data point in loaded data = Linear")
    elif _same(_v, "Linear"):
        parts.append("Extrapolation method to determine block output before first data point in loaded data = Linear")
    elif _same(_v, "Hold First Value"):
        parts.append("Extrapolation method to determine block output before first data point in loaded data = Hold First Value")
    elif _same(_v, "Ground Value"):
        parts.append("Extrapolation method to determine block output before first data point in loaded data = Ground Value")
    else:
        parts.append("Extrapolation method to determine block output before first data point in loaded data = " + _one(_v))
    # After last point：选择量，按文档取值分支
    _v = _get(values, "After last point")
    if _v is None:
        parts.append("Extrapolation method to determine block output after final data point in loaded data = Linear")
    elif _same(_v, "Linear"):
        parts.append("Extrapolation method to determine block output after final data point in loaded data = Linear")
    elif _same(_v, "Hold Last Value"):
        parts.append("Extrapolation method to determine block output after final data point in loaded data = Hold Last Value")
    elif _same(_v, "Ground Value"):
        parts.append("Extrapolation method to determine block output after final data point in loaded data = Ground Value")
    else:
        parts.append("Extrapolation method to determine block output after final data point in loaded data = " + _one(_v))
    # Enable zero-crossing detection：选择量，按文档取值分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("Zero-crossing detection = 'off'")
    elif _same(_v, "'off'"):
        parts.append("Zero-crossing detection = 'off'")
    elif _same(_v, "'on'"):
        parts.append("Zero-crossing detection = 'on'")
    else:
        parts.append("Zero-crossing detection = " + _one(_v))
    # Signals：要填值或数据，取实例值或占位符
    _v = _get(values, "Signals")
    if _v not in (None, ''):
        parts.append("Information about signals added to Playback block Simulink.playback.Signal object = " + _one(_v))
    # Table Placement：选择量，按文档取值分支
    _v = _get(values, "Table Placement")
    if _v is None:
        parts.append("Position of table visualization = Bottom")
    elif _same(_v, "Bottom"):
        parts.append("Position of table visualization = Bottom")
    elif _same(_v, "Top"):
        parts.append("Position of table visualization = Top")
    elif _same(_v, "Left"):
        parts.append("Position of table visualization = Left")
    elif _same(_v, "Right"):
        parts.append("Position of table visualization = Right")
    elif _same(_v, "Center"):
        parts.append("Position of table visualization = Center")
    else:
        parts.append("Position of table visualization = " + _one(_v))
    # Time Values：选择量，按文档取值分支
    _v = _get(values, "Time Values")
    if _v is None:
        parts.append("Time-based column organization options Union = Time")
    elif _same(_v, "Time"):
        parts.append("Time-based column organization options Union = Time")
    elif _same(_v, "Shared Time"):
        parts.append("Time-based column organization options Union = Shared Time")
    elif _same(_v, "Individual Time"):
        parts.append("Time-based column organization options Union = Individual Time")
    else:
        parts.append("Time-based column organization options Union = " + _one(_v))
    # Use Signal Interpolation：开关量，if/else 分支
    _v = _get(values, "Use Signal Interpolation")
    if _v is None:
        parts.append("Option to interpolate missing data values = off")
    elif _on(_v):
        parts.append("Option to interpolate missing data values = on")
    else:
        parts.append("Option to interpolate missing data values = off")

