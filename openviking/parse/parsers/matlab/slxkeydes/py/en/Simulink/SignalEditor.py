# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Sources/Signal_Editor.md
"""块描述：SignalEditor（Simulink，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SignalEditor"
TITLE = "Signal Editor"
TOOLBOX = "Simulink"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Sources/Signal_Editor.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Display, create, edit, and switch interchangeable scenarios"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Signal Editor block displays, creates, and edits interchangeable scenarios, which contain signals. Signals can be: MATLAB®。 timeseries objects. timeseries objects cannot have empty Data properties. timetable objects。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Signal1", "unknown", "Signals in scenario scalar | vector | matrix | array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Zero-Crossing Detection")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("To create and edit scenarios, open Signal Editor user interface", "To create and edit scenarios, open Signal Editor user interface", "Option to open Signal Editor tool button", "action", None),
    ("File name", "File name", "Data set file", "value", "untitled.mat"),
    ("Active scenario", "Active scenario", "Active scenario", "value", "Scenario"),
    ("Use properties from", "Use properties from", "Signal property source", "choice", "Dialog parameters"),
    ("Active signal", "Active signal", "Signal to configure", "value", "Signal 1"),
    ("Apply signal properties to all scenarios", "Apply signal properties to all scenarios", "Option to apply specified signal properties to active signal", "toggle", "on"),
    ("Apply signal properties to all signals", "Apply signal properties to all signals", "Option to apply signal properties to all signals", "toggle", "off"),
    ("Output a bus signal", "Output a bus signal", "Configure signal as bus", "toggle", "off"),
    ("Select bus object", "Select bus object", "Bus object", "choice", "Bus: BusObject"),
    ("Mode", "Mode", "Bus object mode", "choice", "Bus object"),
    ("Unit", "Unit", "Physical unit", "choice", "inherit"),
    ("Sample time", "Sample time", "Time interval between samples", "choice", "0"),
    ("Interpolate data", "Interpolate data", "Linearly interpolate data", "toggle", "on"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "Detect zero-crossings", "toggle", "off"),
    ("Form output after final data value by", "Form output after final data value by", "Block output after the last time hit for which data is available", "choice", "Setting to zero"),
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
    # To create and edit scenarios, open Signal Editor user interface：按钮型，只有帮助说明
    parts.append("Option to open Signal Editor tool")
    # File name：要填值或数据，取实例值或占位符
    _v = _get(values, "File name")
    if _v in (None, ''):
        parts.append("Data set file = untitled.mat")
    else:
        parts.append("Data set file = " + _one(_v))
    # Active scenario：要填值或数据，取实例值或占位符
    _v = _get(values, "Active scenario")
    if _v in (None, ''):
        parts.append("Active scenario = Scenario")
    else:
        parts.append("Active scenario = " + _one(_v))
    # Use properties from：选择量，按文档取值分支
    _v = _get(values, "Use properties from")
    if _v is None:
        parts.append("Signal property source = Dialog parameters")
    elif _same(_v, "Dialog parameters"):
        parts.append("Signal property source = Dialog parameters")
    elif _same(_v, "Signal data in MAT file"):
        parts.append("Signal property source = Signal data in MAT file")
    else:
        parts.append("Signal property source = " + _one(_v))
    # Active signal：要填值或数据，取实例值或占位符
    _v = _get(values, "Active signal")
    if _v in (None, ''):
        parts.append("Signal to configure = Signal 1")
    else:
        parts.append("Signal to configure = " + _one(_v))
    # Apply signal properties to all scenarios：开关量，if/else 分支
    _v = _get(values, "Apply signal properties to all scenarios")
    if _v is None:
        parts.append("Option to apply specified signal properties to active signal = on")
    elif _on(_v):
        parts.append("Option to apply specified signal properties to active signal = on")
    else:
        parts.append("Option to apply specified signal properties to active signal = off")
    # Apply signal properties to all signals：开关量，if/else 分支
    _v = _get(values, "Apply signal properties to all signals")
    if _v is None:
        parts.append("Option to apply signal properties to all signals = off")
    elif _on(_v):
        parts.append("Option to apply signal properties to all signals = on")
    else:
        parts.append("Option to apply signal properties to all signals = off")
    # Output a bus signal：开关量，if/else 分支
    _v = _get(values, "Output a bus signal")
    if _v is None:
        parts.append("Configure signal as bus = off")
    elif _on(_v):
        parts.append("Configure signal as bus = on")
    else:
        parts.append("Configure signal as bus = off")
    # Select bus object：选择量，按文档取值分支
    _v = _get(values, "Select bus object")
    if _v is None:
        parts.append("Bus object = Bus: BusObject")
    elif _same(_v, "Bus: BusObject"):
        parts.append("Bus object = Bus: BusObject")
    elif _same(_v, "bus object name"):
        parts.append("Bus object = bus object name")
    else:
        parts.append("Bus object = " + _one(_v))
    # Mode：选择量，按文档取值分支
    _v = _get(values, "Mode")
    if _v is None:
        parts.append("Bus object mode = Bus object")
    elif _same(_v, "Bus object"):
        parts.append("Bus object mode = Bus object")
    elif _same(_v, "bus object data type"):
        parts.append("Bus object mode = bus object data type")
    else:
        parts.append("Bus object mode = " + _one(_v))
    # Unit：选择量，按文档取值分支
    _v = _get(values, "Unit")
    if _v is None:
        parts.append("Physical unit = inherit")
    elif _same(_v, "inherit"):
        parts.append("Physical unit = inherit")
    elif _same(_v, "supported physical unit"):
        parts.append("Physical unit = supported physical unit")
    else:
        parts.append("Physical unit = " + _one(_v))
    # Sample time：选择量，按文档取值分支
    _v = _get(values, "Sample time")
    if _v is None:
        parts.append("Time interval between samples = 0")
    elif _same(_v, "0"):
        parts.append("Time interval between samples = 0")
    elif _same(_v, "-1"):
        parts.append("Time interval between samples = -1")
    elif _same(_v, "sample time in seconds"):
        parts.append("Time interval between samples = sample time in seconds")
    else:
        parts.append("Time interval between samples = " + _one(_v))
    # Interpolate data：开关量，if/else 分支
    _v = _get(values, "Interpolate data")
    if _v is None:
        parts.append("Linearly interpolate data = on")
    elif _on(_v):
        parts.append("Linearly interpolate data = on")
    else:
        parts.append("Linearly interpolate data = off")
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("Detect zero-crossings = off")
    elif _on(_v):
        parts.append("Detect zero-crossings = on")
    else:
        parts.append("Detect zero-crossings = off")
    # Form output after final data value by：选择量，按文档取值分支
    _v = _get(values, "Form output after final data value by")
    if _v is None:
        parts.append("Block output after the last time hit for which data is available = Setting to zero")
    elif _same(_v, "Setting to zero"):
        parts.append("Block output after the last time hit for which data is available = Setting to zero")
    elif _same(_v, "Extrapolation"):
        parts.append("Block output after the last time hit for which data is available = Extrapolation")
    elif _same(_v, "Holding final value"):
        parts.append("Block output after the last time hit for which data is available = Holding final value")
    else:
        parts.append("Block output after the last time hit for which data is available = " + _one(_v))

