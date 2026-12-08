# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox HDL Support/Comm Sinks/Constellation_Diagram.md
"""块描述：ConstellationDiagram（Communications Toolbox HDL Support，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ConstellationDiagram"
TITLE = "Constellation Diagram"
TOOLBOX = "Communications Toolbox HDL Support"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox HDL Support/Comm Sinks/Constellation_Diagram.md",
    "Communications Toolbox/Comm Sinks/Constellation_Diagram.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Display and analyze input signals in IQ-plane"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Constellation Diagram block displays real- and complex-valued floating- and fixed-point signals in the IQ plane. Use this block to perform qualitative and quantitative analysis on modulated single-carrier signals."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In_1,..., In_N", "input", "Signals (as separate ports) column vectors | matrices"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Settings", "Settings", "Constellation diagram settings button", "action", None),
    ("Number of input ports", "Number of input ports", "Number of input ports on scope block", "value", "1"),
    ("Samples per symbol", "Samples per symbol", "Number of samples used to represent each symbol", "value", "1"),
    ("Offset", "Offset", "Number of samples to skip before plotting points", "value", "0"),
    ("Symbols to display", "Symbols to display", "Maximum number of symbols to display", "value", "Input frame length"),
    ("AxesLimits", "AxesLimits", "x and y -axis limits", "value", "[-1.375 1.375]"),
    ("Reference Constellation", "Reference Constellation", "Reference constellation configuration button", "action", None),
    ("Show reference constellations", "Show reference constellations", "Option to display reference constellations", "toggle", "on"),
    ("Input", "Input", "Select input port", "value", "1"),
    ("Reference constellation", "Reference constellation", "Reference constellation", "choice", "Custom"),
    ("Custom value", "Custom value", "Input reference constellation", "value", "[0.7071+0.7071i -0.7071+0.7071i -0.7071-0.7071i 0.7070-0.7071i]"),
    ("Constellation normalization", "Constellation normalization", "Normalization method", "choice", "Average power"),
    ("Average reference power", "Average reference power", "Average power of reference constellation", "value", "1"),
    ("Reference phase offset (rad)", "Reference phase offset (rad)", "Phase offset of reference constellation scalar", "value", None),
    ("Legend", "Legend", "Option to display legend button", "action", None),
    ("Trajectory", "Trajectory", "Option to display signal trajectory button", "action", None),
    ("Channel", "Channel", "Active input channel name of first channel in first", "choice", "port"),
    ("Measurement Interval", "Measurement Interval", "Duration of EVM and MER measurement", "value", "Current display"),
    ("EVM Normalization", "EVM Normalization", "Normalization method", "choice", "Average constellation power"),
    ("EVM/MER", "EVM/MER", "Option to display signal quality measurements pane button", "action", None),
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
    # Settings：按钮型，只有帮助说明
    parts.append("Constellation diagram settings")
    # Number of input ports：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of input ports")
    if _v in (None, ''):
        parts.append("Number of input ports on scope block = 1")
    else:
        parts.append("Number of input ports on scope block = " + _one(_v))
    # Samples per symbol：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per symbol")
    if _v in (None, ''):
        parts.append("Number of samples used to represent each symbol = 1")
    else:
        parts.append("Number of samples used to represent each symbol = " + _one(_v))
    # Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset")
    if _v in (None, ''):
        parts.append("Number of samples to skip before plotting points = 0")
    else:
        parts.append("Number of samples to skip before plotting points = " + _one(_v))
    # Symbols to display：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbols to display")
    if _v in (None, ''):
        parts.append("Maximum number of symbols to display = Input frame length")
    else:
        parts.append("Maximum number of symbols to display = " + _one(_v))
    # AxesLimits：要填值或数据，取实例值或占位符
    _v = _get(values, "AxesLimits")
    if _v in (None, ''):
        parts.append("x and y -axis limits = [-1.375 1.375]")
    else:
        parts.append("x and y -axis limits = " + _one(_v))
    # Reference Constellation：按钮型，只有帮助说明
    parts.append("Reference constellation configuration")
    # Show reference constellations：开关量，if/else 分支
    _v = _get(values, "Show reference constellations")
    if _v is None:
        parts.append("Option to display reference constellations = on")
    elif _on(_v):
        parts.append("Option to display reference constellations = on")
    else:
        parts.append("Option to display reference constellations = off")
    # Input：要填值或数据，取实例值或占位符
    _v = _get(values, "Input")
    if _v in (None, ''):
        parts.append("Select input port = 1")
    else:
        parts.append("Select input port = " + _one(_v))
    # Reference constellation：选择量，按文档取值分支
    _v = _get(values, "Reference constellation")
    if _v is None:
        parts.append("Reference constellation = Custom")
    elif _same(_v, "Custom"):
        parts.append("Reference constellation = Custom")
    elif _same(_v, "BPSK"):
        parts.append("Reference constellation = BPSK")
    elif _same(_v, "8-PSK"):
        parts.append("Reference constellation = 8-PSK")
    elif _same(_v, "16-QAM"):
        parts.append("Reference constellation = 16-QAM")
    elif _same(_v, "64-QAM"):
        parts.append("Reference constellation = 64-QAM")
    elif _same(_v, "256-QAM"):
        parts.append("Reference constellation = 256-QAM")
    else:
        parts.append("Reference constellation = " + _one(_v))
    # Custom value：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom value")
    if _v in (None, ''):
        parts.append("Input reference constellation = [0.7071+0.7071i -0.7071+0.7071i -0.7071-0.7071i 0.7070-0.7071i]")
    else:
        parts.append("Input reference constellation = " + _one(_v))
    # Constellation normalization：选择量，按文档取值分支
    _v = _get(values, "Constellation normalization")
    if _v is None:
        parts.append("Normalization method = Average power")
    elif _same(_v, "Average power"):
        parts.append("Normalization method = Average power")
    elif _same(_v, "Minimum distance"):
        parts.append("Normalization method = Minimum distance")
    elif _same(_v, "Peak power"):
        parts.append("Normalization method = Peak power")
    else:
        parts.append("Normalization method = " + _one(_v))
    # Average reference power：要填值或数据，取实例值或占位符
    _v = _get(values, "Average reference power")
    if _v in (None, ''):
        parts.append("Average power of reference constellation = 1")
    else:
        parts.append("Average power of reference constellation = " + _one(_v))
    # Reference phase offset (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference phase offset (rad)")
    if _v not in (None, ''):
        parts.append("Phase offset of reference constellation scalar = " + _one(_v))
    # Legend：按钮型，只有帮助说明
    parts.append("Option to display legend")
    # Trajectory：按钮型，只有帮助说明
    parts.append("Option to display signal trajectory")
    # Channel：选择量，按文档取值分支
    _v = _get(values, "Channel")
    if _v is None:
        parts.append("Active input channel name of first channel in first = port")
    elif _same(_v, "port"):
        parts.append("Active input channel name of first channel in first = port")
    elif _same(_v, "list of channels"):
        parts.append("Active input channel name of first channel in first = list of channels")
    else:
        parts.append("Active input channel name of first channel in first = " + _one(_v))
    # Measurement Interval：要填值或数据，取实例值或占位符
    _v = _get(values, "Measurement Interval")
    if _v in (None, ''):
        parts.append("Duration of EVM and MER measurement = Current display")
    else:
        parts.append("Duration of EVM and MER measurement = " + _one(_v))
    # EVM Normalization：选择量，按文档取值分支
    _v = _get(values, "EVM Normalization")
    if _v is None:
        parts.append("Normalization method = Average constellation power")
    elif _same(_v, "Average constellation power"):
        parts.append("Normalization method = Average constellation power")
    elif _same(_v, "Peak constellation power"):
        parts.append("Normalization method = Peak constellation power")
    else:
        parts.append("Normalization method = " + _one(_v))
    # EVM/MER：按钮型，只有帮助说明
    parts.append("Option to display signal quality measurements pane")

