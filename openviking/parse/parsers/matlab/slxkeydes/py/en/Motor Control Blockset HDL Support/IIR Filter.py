# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset HDL Support/Signal Management/IIR_Filter.md
"""块描述：IIR Filter（Motor Control Blockset HDL Support，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "IIR Filter"
TITLE = "IIR Filter"
TOOLBOX = "Motor Control Blockset HDL Support"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset HDL Support/Signal Management/IIR_Filter.md",
    "Motor Control Blockset/Signal Management/IIR_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement infinite impulse response (IIR) filter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The IIR Filter block implements a discrete first-order infinite impulse response (IIR) filter on the specified input signal. The block supports fixed-point and floating-point data types."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "Sampled input signal scalar"),
    ("a", "input", "Filter coefficient scalar"),
    ("x 0", "input", "Initial state signal scalar"),
    ("Reset", "input", "External reset signal scalar"),
    ("y", "output", "Filtered output signal scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Filter type", "Filter type", "IIR filter type", "choice", "Low-pass"),
    ("Filter coefficient", "Filter coefficient", "Filter coefficient input method", "choice", "Specify via dialog"),
    ("Filter coefficient value", "Filter coefficient value", "Filter coefficient of", "value", "IIR filter 0.01"),
    ("Initial state", "Initial state", "Specify how to provide initial state value", "choice", "Specify via dialog"),
    ("Initial state value", "Initial state value", "Initial value of state", "value", "0"),
    ("External reset", "External reset", "Specify whether to provide external reset signal", "choice", "none"),
    ("Display cutoff frequency", "Display cutoff frequency", "Display the cutoff frequency parameters", "toggle", "off"),
    ("Discrete step size (s)", "Discrete step size (s)", "Sample time after which block executes again", "value", "50e-6"),
    ("Theoretical cutoff frequency (Hz)", "Theoretical cutoff frequency (Hz)", "Theoretical cutoff frequency of", "value", "IIR filter 32.1525"),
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
    # Filter type：选择量，按文档取值分支
    _v = _get(values, "Filter type")
    if _v is None:
        parts.append("IIR filter type = Low-pass")
    elif _same(_v, "Low-pass"):
        parts.append("IIR filter type = Low-pass")
    elif _same(_v, "High-pass"):
        parts.append("IIR filter type = High-pass")
    else:
        parts.append("IIR filter type = " + _one(_v))
    # Filter coefficient：选择量，按文档取值分支
    _v = _get(values, "Filter coefficient")
    if _v is None:
        parts.append("Filter coefficient input method = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Filter coefficient input method = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Filter coefficient input method = Input port")
    else:
        parts.append("Filter coefficient input method = " + _one(_v))
    # Filter coefficient value：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter coefficient value")
    if _v in (None, ''):
        parts.append("Filter coefficient of = IIR filter 0.01")
    else:
        parts.append("Filter coefficient of = " + _one(_v))
    # Initial state：选择量，按文档取值分支
    _v = _get(values, "Initial state")
    if _v is None:
        parts.append("Specify how to provide initial state value = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Specify how to provide initial state value = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Specify how to provide initial state value = Input port")
    else:
        parts.append("Specify how to provide initial state value = " + _one(_v))
    # Initial state value：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial state value")
    if _v in (None, ''):
        parts.append("Initial value of state = 0")
    else:
        parts.append("Initial value of state = " + _one(_v))
    # External reset：选择量，按文档取值分支
    _v = _get(values, "External reset")
    if _v is None:
        parts.append("Specify whether to provide external reset signal = none")
    elif _same(_v, "none"):
        parts.append("Specify whether to provide external reset signal = none")
    elif _same(_v, "active high resets to initial condition"):
        parts.append("Specify whether to provide external reset signal = active high resets to initial condition")
    else:
        parts.append("Specify whether to provide external reset signal = " + _one(_v))
    # Display cutoff frequency：开关量，if/else 分支
    _v = _get(values, "Display cutoff frequency")
    if _v is None:
        parts.append("Display the cutoff frequency parameters = off")
    elif _on(_v):
        parts.append("Display the cutoff frequency parameters = on")
    else:
        parts.append("Display the cutoff frequency parameters = off")
    # Discrete step size (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("Sample time after which block executes again = 50e-6")
    else:
        parts.append("Sample time after which block executes again = " + _one(_v))
    # Theoretical cutoff frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Theoretical cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("Theoretical cutoff frequency of = IIR filter 32.1525")
    else:
        parts.append("Theoretical cutoff frequency of = " + _one(_v))

