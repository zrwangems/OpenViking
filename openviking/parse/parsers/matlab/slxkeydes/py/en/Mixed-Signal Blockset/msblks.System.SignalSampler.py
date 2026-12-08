# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Mixed-Signal Blockset/Utilities/Signal_Sampler.md
"""块描述：msblks.System.SignalSampler（Mixed-Signal Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "msblks.System.SignalSampler"
TITLE = "Signal Sampler"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/Utilities/Signal_Sampler.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Sample incoming signal at the edge of incoming clock"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Signal Sampler block estimates the value of an incoming fixed step discrete sampled signal at a specific time that is typically between two sample times."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("signal", "input", "Fixed step discrete input signal scalar"),
    ("clock", "input", "Saturated but sampled clock waveform scalar"),
    ("clock_time", "input", "Exact time of clock transition scalar"),
    ("DecisionThreshold", "input", "Voltage at which latched output switches polarity scalar"),
    ("sample", "output", "Sample output value at clock edge scalar | -1 | -1"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Clock edge", "Clock edge", "Determine when input signal is sampled", "choice", "Rising"),
    ("Output mode", "Output mode", "Determine output sample mode", "choice", "Continuous"),
    ("Simulate using", "Simulate using", "Select simulation mode", "choice", "Code generation"),
    ("DecisionThresholdPort", "DecisionThresholdPort", "Turn on decision threshold port", "toggle", "on"),
    ("Latch decision threshold", "Latch decision threshold", "Voltage at which latched output switches polarity", "value", "0"),
    ("Latch sensitivity", "Latch sensitivity", "Voltage above or below decision threshold needed to assure that latched output switches to correct polarity", "value", "0"),
    ("Symbol time (s)", "Symbol time (s)", "Time of single symbol duration", "value", "100e-12"),
    ("Sample interval (s)", "Sample interval (s)", "Uniform time step of waveform", "value", "6.25e-12"),
    ("Modulation (2:NRZ, 3:PAM3, 4:PAM4)", "Modulation (2:NRZ, 3:PAM3, 4:PAM4)", "Modulation scheme", "choice", "2"),
    ("Input waveform type", "Input waveform type", "Type of input waveform", "choice", "Sample"),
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
    # Clock edge：选择量，按文档取值分支
    _v = _get(values, "Clock edge")
    if _v is None:
        parts.append("Determine when input signal is sampled = Rising")
    elif _same(_v, "Rising"):
        parts.append("Determine when input signal is sampled = Rising")
    elif _same(_v, "Falling"):
        parts.append("Determine when input signal is sampled = Falling")
    else:
        parts.append("Determine when input signal is sampled = " + _one(_v))
    # Output mode：选择量，按文档取值分支
    _v = _get(values, "Output mode")
    if _v is None:
        parts.append("Determine output sample mode = Continuous")
    elif _same(_v, "Continuous"):
        parts.append("Determine output sample mode = Continuous")
    elif _same(_v, "Latched"):
        parts.append("Determine output sample mode = Latched")
    else:
        parts.append("Determine output sample mode = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Select simulation mode = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("Select simulation mode = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("Select simulation mode = Interpreted execution")
    else:
        parts.append("Select simulation mode = " + _one(_v))
    # DecisionThresholdPort：开关量，if/else 分支
    _v = _get(values, "DecisionThresholdPort")
    if _v is None:
        parts.append("Turn on decision threshold port = on")
    elif _on(_v):
        parts.append("Turn on decision threshold port = on")
    else:
        parts.append("Turn on decision threshold port = off")
    # Latch decision threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Latch decision threshold")
    if _v in (None, ''):
        parts.append("Voltage at which latched output switches polarity = 0")
    else:
        parts.append("Voltage at which latched output switches polarity = " + _one(_v))
    # Latch sensitivity：要填值或数据，取实例值或占位符
    _v = _get(values, "Latch sensitivity")
    if _v in (None, ''):
        parts.append("Voltage above or below decision threshold needed to assure that latched output switches to correct polarity = 0")
    else:
        parts.append("Voltage above or below decision threshold needed to assure that latched output switches to correct polarity = " + _one(_v))
    # Symbol time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol time (s)")
    if _v in (None, ''):
        parts.append("Time of single symbol duration = 100e-12")
    else:
        parts.append("Time of single symbol duration = " + _one(_v))
    # Sample interval (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample interval (s)")
    if _v in (None, ''):
        parts.append("Uniform time step of waveform = 6.25e-12")
    else:
        parts.append("Uniform time step of waveform = " + _one(_v))
    # Modulation (2:NRZ, 3:PAM3, 4:PAM4)：选择量，按文档取值分支
    _v = _get(values, "Modulation (2:NRZ, 3:PAM3, 4:PAM4)")
    if _v is None:
        parts.append("Modulation scheme = 2")
    elif _same(_v, "2"):
        parts.append("Modulation scheme = 2")
    elif _same(_v, "3"):
        parts.append("Modulation scheme = 3")
    elif _same(_v, "4"):
        parts.append("Modulation scheme = 4")
    else:
        parts.append("Modulation scheme = " + _one(_v))
    # Input waveform type：选择量，按文档取值分支
    _v = _get(values, "Input waveform type")
    if _v is None:
        parts.append("Type of input waveform = Sample")
    elif _same(_v, "Sample"):
        parts.append("Type of input waveform = Sample")
    elif _same(_v, "Impulse"):
        parts.append("Type of input waveform = Impulse")
    else:
        parts.append("Type of input waveform = " + _one(_v))

