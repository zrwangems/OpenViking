# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Radar Toolbox/Wideband_Two_Ray_Channel.md
"""块描述：widebandTwoRayChannel（Radar Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "widebandTwoRayChannel"
TITLE = "Wideband Two-Ray Channel"
TOOLBOX = "Radar Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Radar Toolbox/Wideband_Two_Ray_Channel.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Wideband two-ray channel environment"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Wideband Two-Ray Channel block propagates wideband signals from one point in space to multiple points or from multiple points back to one point via both the direct path and the ground reflection path."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "Wideband input signal M -by- N complex-valued matrix | M -by- 2N complex-valued matrix"),
    ("Pos1", "input", "Position of signal origin 3-by-1 real-valued column vector | 3-by- N real-valued matrix"),
    ("Pos2", "input", "Position of signal destination 3-by-1 real-valued column vector | 3-by- N real-valued matrix"),
    ("Vel1", "input", "Velocity of signal origin 3-by-1 real-valued column vector | 3-by- N real-valued matrix"),
    ("Vel2", "input", "Velocity of signal destination 3-by-1 real-valued column vector | 3-by- N real-valued matrix"),
    ("Out", "output", "Propagated signal M -by- N complex-valued matrix | M -by- 2N complex-valued matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Signal propagation speed (m/s)", "Signal propagation speed (m/s)", "Signal propagation speed", "value", "physconst('LightSpeed')"),
    ("Signal carrier frequency (Hz)", "Signal carrier frequency (Hz)", "Signal carrier frequency", "value", "300e6"),
    ("Number of subbands", "Number of subbands", "Number of processing subbands", "value", "64"),
    ("Specify atmospheric parameters", "Specify atmospheric parameters", "Enable atmospheric attenuation model", "toggle", "off"),
    ("Temperature (degrees Celsius)", "Temperature (degrees Celsius)", "Ambient temperature", "value", "15"),
    ("Dry air pressure (Pa)", "Dry air pressure (Pa)", "Atmospheric dry air pressure", "value", "101.325e3"),
    ("Water vapour density (g/m^3)", "Water vapour density (g/m^3)", "Atmospheric water vapor density", "value", "7.5"),
    ("Liquid water density (g/m^3)", "Liquid water density (g/m^3)", "Liquid water density", "value", "0.0"),
    ("Rain rate (mm/hr)", "Rain rate (mm/hr)", "Rainfall rate", "value", "0.0"),
    ("Inherit sample rate", "Inherit sample rate", "Inherit sample rate from upstream blocks", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "Sampling rate of signal", "value", "1e6"),
    ("Ground reflection coefficient", "Ground reflection coefficient", "Ground reflection coefficient", "value", "-1"),
    ("Combine two rays at output", "Combine two rays at output", "Option to combine two rays at output", "toggle", "on"),
    ("Maximum one-way propagation distance (m)", "Maximum one-way propagation distance (m)", "Maximum one-way propagation distance", "value", "10.0e3"),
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
    # Signal propagation speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal propagation speed (m/s)")
    if _v in (None, ''):
        parts.append("Signal propagation speed = physconst('LightSpeed')")
    else:
        parts.append("Signal propagation speed = " + _one(_v))
    # Signal carrier frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal carrier frequency (Hz)")
    if _v in (None, ''):
        parts.append("Signal carrier frequency = 300e6")
    else:
        parts.append("Signal carrier frequency = " + _one(_v))
    # Number of subbands：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of subbands")
    if _v in (None, ''):
        parts.append("Number of processing subbands = 64")
    else:
        parts.append("Number of processing subbands = " + _one(_v))
    # Specify atmospheric parameters：开关量，if/else 分支
    _v = _get(values, "Specify atmospheric parameters")
    if _v is None:
        parts.append("Enable atmospheric attenuation model = off")
    elif _on(_v):
        parts.append("Enable atmospheric attenuation model = on")
    else:
        parts.append("Enable atmospheric attenuation model = off")
    # Temperature (degrees Celsius)：要填值或数据，取实例值或占位符
    _v = _get(values, "Temperature (degrees Celsius)")
    if _v in (None, ''):
        parts.append("Ambient temperature = 15")
    else:
        parts.append("Ambient temperature = " + _one(_v))
    # Dry air pressure (Pa)：要填值或数据，取实例值或占位符
    _v = _get(values, "Dry air pressure (Pa)")
    if _v in (None, ''):
        parts.append("Atmospheric dry air pressure = 101.325e3")
    else:
        parts.append("Atmospheric dry air pressure = " + _one(_v))
    # Water vapour density (g/m^3)：要填值或数据，取实例值或占位符
    _v = _get(values, "Water vapour density (g/m^3)")
    if _v in (None, ''):
        parts.append("Atmospheric water vapor density = 7.5")
    else:
        parts.append("Atmospheric water vapor density = " + _one(_v))
    # Liquid water density (g/m^3)：要填值或数据，取实例值或占位符
    _v = _get(values, "Liquid water density (g/m^3)")
    if _v in (None, ''):
        parts.append("Liquid water density = 0.0")
    else:
        parts.append("Liquid water density = " + _one(_v))
    # Rain rate (mm/hr)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rain rate (mm/hr)")
    if _v in (None, ''):
        parts.append("Rainfall rate = 0.0")
    else:
        parts.append("Rainfall rate = " + _one(_v))
    # Inherit sample rate：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate")
    if _v is None:
        parts.append("Inherit sample rate from upstream blocks = on")
    elif _on(_v):
        parts.append("Inherit sample rate from upstream blocks = on")
    else:
        parts.append("Inherit sample rate from upstream blocks = off")
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Sampling rate of signal = 1e6")
    else:
        parts.append("Sampling rate of signal = " + _one(_v))
    # Ground reflection coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Ground reflection coefficient")
    if _v in (None, ''):
        parts.append("Ground reflection coefficient = -1")
    else:
        parts.append("Ground reflection coefficient = " + _one(_v))
    # Combine two rays at output：开关量，if/else 分支
    _v = _get(values, "Combine two rays at output")
    if _v is None:
        parts.append("Option to combine two rays at output = on")
    elif _on(_v):
        parts.append("Option to combine two rays at output = on")
    else:
        parts.append("Option to combine two rays at output = off")
    # Maximum one-way propagation distance (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum one-way propagation distance (m)")
    if _v in (None, ''):
        parts.append("Maximum one-way propagation distance = 10.0e3")
    else:
        parts.append("Maximum one-way propagation distance = " + _one(_v))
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

