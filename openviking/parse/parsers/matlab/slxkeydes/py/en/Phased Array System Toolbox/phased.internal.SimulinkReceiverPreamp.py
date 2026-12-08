# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Phased Array System Toolbox/Transmitters and Receivers/Receiver_Preamp.md
"""块描述：phased.internal.SimulinkReceiverPreamp（Phased Array System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.internal.SimulinkReceiverPreamp"
TITLE = "Receiver Preamp"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Transmitters and Receivers/Receiver_Preamp.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Receiver preamplifier"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Receiver Preamp block implements a receiver preamplifier that amplifies an input signal and adds thermal noise. In addition, you can add phase noise using an input port."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "Input signal complex-valued matrix"),
    ("TR", "input", "Enable enabling signal logical-valued scalar | scalar"),
    ("Ph", "input", "Input phase noise scalar"),
    ("Out 1", "output", "Output complex-valued matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Gain (dB)", "Gain (dB)", "Gain of receiver 20", "value", None),
    ("Loss factor (dB)", "Loss factor (dB)", "Loss factor of receiver 0", "value", None),
    ("Noise specification method", "Noise specification method", "Noise specification method", "choice", "Noise temperature"),
    ("Noise power (W)", "Noise power (W)", "Noise power 0", "value", None),
    ("Noise figure (dB)", "Noise figure (dB)", "Noise figure of receiver 0", "value", None),
    ("Reference temperature (K)", "Reference temperature (K)", "Reference temperature of receiver 290", "value", None),
    ("Inherit sample rate", "Inherit sample rate", "Inherit sample rate", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "Sampling rate of signal", "value", "1e6"),
    ("Enable enabling signal input", "Enable enabling signal input", "Add input to specify enabling signal", "toggle", "off"),
    ("Enable phase noise input", "Enable phase noise input", "Add input to specify phase noise", "toggle", "off"),
    ("Simulate using", "Simulate using", "Block simulation method Interpreted", "choice", "Execution"),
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
    # Gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain (dB)")
    if _v not in (None, ''):
        parts.append("Gain of receiver 20 = " + _one(_v))
    # Loss factor (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Loss factor (dB)")
    if _v not in (None, ''):
        parts.append("Loss factor of receiver 0 = " + _one(_v))
    # Noise specification method：选择量，按文档取值分支
    _v = _get(values, "Noise specification method")
    if _v is None:
        parts.append("Noise specification method = Noise temperature")
    elif _same(_v, "Noise temperature"):
        parts.append("Noise specification method = Noise temperature")
    elif _same(_v, "Noise power"):
        parts.append("Noise specification method = Noise power")
    else:
        parts.append("Noise specification method = " + _one(_v))
    # Noise power (W)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise power (W)")
    if _v not in (None, ''):
        parts.append("Noise power 0 = " + _one(_v))
    # Noise figure (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise figure (dB)")
    if _v not in (None, ''):
        parts.append("Noise figure of receiver 0 = " + _one(_v))
    # Reference temperature (K)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference temperature (K)")
    if _v not in (None, ''):
        parts.append("Reference temperature of receiver 290 = " + _one(_v))
    # Inherit sample rate：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate")
    if _v is None:
        parts.append("Inherit sample rate = on")
    elif _on(_v):
        parts.append("Inherit sample rate = on")
    else:
        parts.append("Inherit sample rate = off")
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Sampling rate of signal = 1e6")
    else:
        parts.append("Sampling rate of signal = " + _one(_v))
    # Enable enabling signal input：开关量，if/else 分支
    _v = _get(values, "Enable enabling signal input")
    if _v is None:
        parts.append("Add input to specify enabling signal = off")
    elif _on(_v):
        parts.append("Add input to specify enabling signal = on")
    else:
        parts.append("Add input to specify enabling signal = off")
    # Enable phase noise input：开关量，if/else 分支
    _v = _get(values, "Enable phase noise input")
    if _v is None:
        parts.append("Add input to specify phase noise = off")
    elif _on(_v):
        parts.append("Add input to specify phase noise = on")
    else:
        parts.append("Add input to specify phase noise = off")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Block simulation method Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("Block simulation method Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("Block simulation method Interpreted = Code Generation")
    else:
        parts.append("Block simulation method Interpreted = " + _one(_v))

