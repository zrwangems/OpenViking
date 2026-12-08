# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Mixed-Signal Blockset/ADC/Building Blocks/Sampling_Clock_Source.md
"""块描述：SamplingClockSource（Mixed-Signal Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SamplingClockSource"
TITLE = "Sampling Clock Source"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/ADC/Building Blocks/Sampling_Clock_Source.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate clock signal with aperture jitter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Sampling Clock Source block generates either a sine wave or square wave clock with aperture jitter impairments."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("clk", "output", "Output clock with aperture jitter scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Clock type", "Clock type", "Output clock signal shape", "choice", "Square wave"),
    ("Clock frequency (Hz)", "Clock frequency (Hz)", "Desired frequency of output clock signal", "value", "1e6"),
    ("Min (V)", "Min (V)", "Minimum clock output voltage", "value", "0"),
    ("Max (V)", "Max (V)", "Maximum clock output voltage", "value", "1"),
    ("RMS aperture jitter (s)", "RMS aperture jitter (s)", "Standard deviation of clock edge locations", "value", "1e-12"),
    ("Specify custom seed", "Specify custom seed", "Specify seed", "toggle", "off"),
    ("Seed", "Seed", "Seed for generating clock signal", "value", "0"),
    ("Specify custom initial output", "Specify custom initial output", "Specify initial output", "toggle", "off"),
    ("Initial output", "Initial output", "Initial output of sampling clock", "value", "1"),
    ("Enable increased buffer size", "Enable increased buffer size", "Enable increased buffer size", "toggle", "off"),
    ("Buffer size", "Buffer size", "Number of samples of the input buffering available during simulation", "value", "50"),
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
    # Clock type：选择量，按文档取值分支
    _v = _get(values, "Clock type")
    if _v is None:
        parts.append("Output clock signal shape = Square wave")
    elif _same(_v, "Square wave"):
        parts.append("Output clock signal shape = Square wave")
    elif _same(_v, "Sine wave"):
        parts.append("Output clock signal shape = Sine wave")
    else:
        parts.append("Output clock signal shape = " + _one(_v))
    # Clock frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Clock frequency (Hz)")
    if _v in (None, ''):
        parts.append("Desired frequency of output clock signal = 1e6")
    else:
        parts.append("Desired frequency of output clock signal = " + _one(_v))
    # Min (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Min (V)")
    if _v in (None, ''):
        parts.append("Minimum clock output voltage = 0")
    else:
        parts.append("Minimum clock output voltage = " + _one(_v))
    # Max (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Max (V)")
    if _v in (None, ''):
        parts.append("Maximum clock output voltage = 1")
    else:
        parts.append("Maximum clock output voltage = " + _one(_v))
    # RMS aperture jitter (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "RMS aperture jitter (s)")
    if _v in (None, ''):
        parts.append("Standard deviation of clock edge locations = 1e-12")
    else:
        parts.append("Standard deviation of clock edge locations = " + _one(_v))
    # Specify custom seed：开关量，if/else 分支
    _v = _get(values, "Specify custom seed")
    if _v is None:
        parts.append("Specify seed = off")
    elif _on(_v):
        parts.append("Specify seed = on")
    else:
        parts.append("Specify seed = off")
    # Seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Seed")
    if _v in (None, ''):
        parts.append("Seed for generating clock signal = 0")
    else:
        parts.append("Seed for generating clock signal = " + _one(_v))
    # Specify custom initial output：开关量，if/else 分支
    _v = _get(values, "Specify custom initial output")
    if _v is None:
        parts.append("Specify initial output = off")
    elif _on(_v):
        parts.append("Specify initial output = on")
    else:
        parts.append("Specify initial output = off")
    # Initial output：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial output")
    if _v in (None, ''):
        parts.append("Initial output of sampling clock = 1")
    else:
        parts.append("Initial output of sampling clock = " + _one(_v))
    # Enable increased buffer size：开关量，if/else 分支
    _v = _get(values, "Enable increased buffer size")
    if _v is None:
        parts.append("Enable increased buffer size = off")
    elif _on(_v):
        parts.append("Enable increased buffer size = on")
    else:
        parts.append("Enable increased buffer size = off")
    # Buffer size：要填值或数据，取实例值或占位符
    _v = _get(values, "Buffer size")
    if _v in (None, ''):
        parts.append("Number of samples of the input buffering available during simulation = 50")
    else:
        parts.append("Number of samples of the input buffering available during simulation = " + _one(_v))

