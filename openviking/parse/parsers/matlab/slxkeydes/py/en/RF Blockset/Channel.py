# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/RF Blockset/Circuit Envelope/Systems/Channel.md
"""块描述：Channel（RF Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Channel"
TITLE = "Channel"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Systems/Channel.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Model isotropic free-space or ray-tracing based channel"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Channel block from the Circuit Envelope library to model an isotropic free-space or ray-tracing based channel to account for the effect of antennas and RF propagation in a medium."

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source of channel model", "Source of channel model", "Channel source", "choice", "Isotropic free-space"),
    ("Antenna gain", "Antenna gain", "Gain of transmitter antenna 0", "value", "dBi"),
    ("Impedance (Ohm)", "Impedance (Ohm)", "Input impedance of transmitter antenna", "value", "50"),
    ("Path loss", "Path loss", "Free-space path loss 10", "value", "dB"),
    ("Path delay", "Path delay", "Free-space path delay 0", "value", "s"),
    ("Map", "Map", "Map for visualization or surface data", "value", "\"none\""),
    ("Propagation model", "Propagation model", "Propagation model", "choice", "'raytracing'"),
    ("Tx site", "Tx site", "Transmitter site txsite", "value", "object"),
    ("Rx site", "Rx site", "Receiver site rxsite object", "value", None),
    ("View Site", "View Site", "Display RF propagation scenarios button", "action", None),
    ("Carrier frequencies", "Carrier frequencies", "Carrier frequencies of channel 2.1", "value", "GHz"),
    ("Simulate noise", "Simulate noise", "Simulate thermal noise", "choice", "'on'"),
    ("Ground and hide negative terminals", "Ground and hide negative terminals", "Ground RF circuit terminals", "choice", "'on'"),
    ("Edit System", "Edit System", "Edit or expand channel block button", "action", None),
    ("Modeling options", "Modeling options", "Technique to model frequency-dependent channel parameters", "choice", "Time domain"),
    ("Relative error desired (dB)", "Relative error desired (dB)", "Relative error for the rational fit", "value", "-40"),
    ("Automatically estimate impulse response duration", "Automatically estimate impulse response duration", "Automatically calculate impulse response duration", "choice", "'on'"),
    ("Impulse response duration", "Impulse response duration", "Impulse response duration 0", "value", "s"),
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
    # Source of channel model：选择量，按文档取值分支
    _v = _get(values, "Source of channel model")
    if _v is None:
        parts.append("Channel source = Isotropic free-space")
    elif _same(_v, "Isotropic free-space"):
        parts.append("Channel source = Isotropic free-space")
    elif _same(_v, "Ray-tracing"):
        parts.append("Channel source = Ray-tracing")
    else:
        parts.append("Channel source = " + _one(_v))
    # Antenna gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Antenna gain")
    if _v in (None, ''):
        parts.append("Gain of transmitter antenna 0 = dBi")
    else:
        parts.append("Gain of transmitter antenna 0 = " + _one(_v))
    # Impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Impedance (Ohm)")
    if _v in (None, ''):
        parts.append("Input impedance of transmitter antenna = 50")
    else:
        parts.append("Input impedance of transmitter antenna = " + _one(_v))
    # Path loss：要填值或数据，取实例值或占位符
    _v = _get(values, "Path loss")
    if _v in (None, ''):
        parts.append("Free-space path loss 10 = dB")
    else:
        parts.append("Free-space path loss 10 = " + _one(_v))
    # Path delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Path delay")
    if _v in (None, ''):
        parts.append("Free-space path delay 0 = s")
    else:
        parts.append("Free-space path delay 0 = " + _one(_v))
    # Map：要填值或数据，取实例值或占位符
    _v = _get(values, "Map")
    if _v in (None, ''):
        parts.append("Map for visualization or surface data = \"none\"")
    else:
        parts.append("Map for visualization or surface data = " + _one(_v))
    # Propagation model：选择量，按文档取值分支
    _v = _get(values, "Propagation model")
    if _v is None:
        parts.append("Propagation model = 'raytracing'")
    elif _same(_v, "'raytracing'"):
        parts.append("Propagation model = 'raytracing'")
    elif _same(_v, "RayTracing object"):
        parts.append("Propagation model = RayTracing object")
    else:
        parts.append("Propagation model = " + _one(_v))
    # Tx site：要填值或数据，取实例值或占位符
    _v = _get(values, "Tx site")
    if _v in (None, ''):
        parts.append("Transmitter site txsite = object")
    else:
        parts.append("Transmitter site txsite = " + _one(_v))
    # Rx site：要填值或数据，取实例值或占位符
    _v = _get(values, "Rx site")
    if _v not in (None, ''):
        parts.append("Receiver site rxsite object = " + _one(_v))
    # View Site：按钮型，只有帮助说明
    parts.append("Display RF propagation scenarios")
    # Carrier frequencies：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier frequencies")
    if _v in (None, ''):
        parts.append("Carrier frequencies of channel 2.1 = GHz")
    else:
        parts.append("Carrier frequencies of channel 2.1 = " + _one(_v))
    # Simulate noise：选择量，按文档取值分支
    _v = _get(values, "Simulate noise")
    if _v is None:
        parts.append("Simulate thermal noise = 'on'")
    elif _same(_v, "'on'"):
        parts.append("Simulate thermal noise = 'on'")
    elif _same(_v, "'off'"):
        parts.append("Simulate thermal noise = 'off'")
    else:
        parts.append("Simulate thermal noise = " + _one(_v))
    # Ground and hide negative terminals：选择量，按文档取值分支
    _v = _get(values, "Ground and hide negative terminals")
    if _v is None:
        parts.append("Ground RF circuit terminals = 'on'")
    elif _same(_v, "'on'"):
        parts.append("Ground RF circuit terminals = 'on'")
    elif _same(_v, "'off'"):
        parts.append("Ground RF circuit terminals = 'off'")
    else:
        parts.append("Ground RF circuit terminals = " + _one(_v))
    # Edit System：按钮型，只有帮助说明
    parts.append("Edit or expand channel block")
    # Modeling options：选择量，按文档取值分支
    _v = _get(values, "Modeling options")
    if _v is None:
        parts.append("Technique to model frequency-dependent channel parameters = Time domain")
    elif _same(_v, "Time domain"):
        parts.append("Technique to model frequency-dependent channel parameters = Time domain")
    elif _same(_v, "Frequency domain"):
        parts.append("Technique to model frequency-dependent channel parameters = Frequency domain")
    else:
        parts.append("Technique to model frequency-dependent channel parameters = " + _one(_v))
    # Relative error desired (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative error desired (dB)")
    if _v in (None, ''):
        parts.append("Relative error for the rational fit = -40")
    else:
        parts.append("Relative error for the rational fit = " + _one(_v))
    # Automatically estimate impulse response duration：选择量，按文档取值分支
    _v = _get(values, "Automatically estimate impulse response duration")
    if _v is None:
        parts.append("Automatically calculate impulse response duration = 'on'")
    elif _same(_v, "'on'"):
        parts.append("Automatically calculate impulse response duration = 'on'")
    elif _same(_v, "'off'"):
        parts.append("Automatically calculate impulse response duration = 'off'")
    else:
        parts.append("Automatically calculate impulse response duration = " + _one(_v))
    # Impulse response duration：要填值或数据，取实例值或占位符
    _v = _get(values, "Impulse response duration")
    if _v in (None, ''):
        parts.append("Impulse response duration 0 = s")
    else:
        parts.append("Impulse response duration 0 = " + _one(_v))

