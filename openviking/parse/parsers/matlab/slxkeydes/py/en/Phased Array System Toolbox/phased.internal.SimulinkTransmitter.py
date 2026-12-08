# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Phased Array System Toolbox/Transmitters and Receivers/Transmitter.md
"""块描述：phased.internal.SimulinkTransmitter（Phased Array System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.internal.SimulinkTransmitter"
TITLE = "Transmitter"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Transmitters and Receivers/Transmitter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Amplify and transmit signal"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Transmitter block amplifies and transmits waveform pulses. The transmitter can either maintain coherence between pulses or insert phase noise."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input 1", "input", "Input waveform complex-valued matrix"),
    ("Y", "output", "Transmitted waveform complex-valued matrix"),
    ("TR", "output", "Transmitter on-off status 0 | 1"),
    ("Ph", "output", "Phase noise scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Peak power (W)", "Peak power (W)", "Peak power", "value", "5000"),
    ("Gain method", "Gain method", "Gain method", "choice", "Linear"),
    ("Gain (dB)", "Gain (dB)", "Linear transmitter gain", "value", "20"),
    ("Output IP3 (dBm)", "Output IP3 (dBm)", "Output IP3", "value", "Inf"),
    ("Lookup table", "Lookup table", "Lookup table", "value", "[-25, 5, -1; -10, 20, -2; 0, 27, 5; 5, 28, 12]"),
    ("Loss factor (dB)", "Loss factor (dB)", "Transmit loss factor", "value", "0"),
    ("Enable transmitter status output", "Enable transmitter status output", "Enable transmitter status output", "toggle", "off"),
    ("Preserve coherence among pulses", "Preserve coherence among pulses", "Preserve coherence among pulses", "toggle", "on"),
    ("Enable pulse phase noise output", "Enable pulse phase noise output", "Enable pulse phase noise output", "toggle", "off"),
    ("Simulate using", "Simulate using", "Block simulation method Interpreted", "choice", "Execution"),
    ("Add noise to input signal", "Add noise to input signal", "Add noise to input signal", "toggle", "off"),
    ("Input noise temperature (K)", "Input noise temperature (K)", "Input noise temperature", "value", "290"),
    ("Noise method", "Noise method", "Noise method", "choice", "None"),
    ("Noise figure (dB)", "Noise figure (dB)", "Noise figure", "value", "3"),
    ("Noise factor", "Noise factor", "Noise factor", "value", "2"),
    ("Reference temperature (K)", "Reference temperature (K)", "Reference temperature", "value", "290"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "Sample rate", "value", "1e6"),
    ("Inherit sample rate", "Inherit sample rate", "Inherit sample rate from upstream blocks", "toggle", "on"),
    ("Phased offset (degrees)", "Phased offset (degrees)", "Phase offset", "value", "0"),
    ("Source of seed for random number generator", "Source of seed for random number generator", "Source of seed for random number generator", "choice", "Auto"),
    ("Seed for random number generator", "Seed for random number generator", "Seed for random number generator", "value", "0"),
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
    # Peak power (W)：要填值或数据，取实例值或占位符
    _v = _get(values, "Peak power (W)")
    if _v in (None, ''):
        parts.append("Peak power = 5000")
    else:
        parts.append("Peak power = " + _one(_v))
    # Gain method：选择量，按文档取值分支
    _v = _get(values, "Gain method")
    if _v is None:
        parts.append("Gain method = Linear")
    elif _same(_v, "Linear"):
        parts.append("Gain method = Linear")
    elif _same(_v, "Cubic polynomial"):
        parts.append("Gain method = Cubic polynomial")
    elif _same(_v, "Lookup table"):
        parts.append("Gain method = Lookup table")
    else:
        parts.append("Gain method = " + _one(_v))
    # Gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain (dB)")
    if _v in (None, ''):
        parts.append("Linear transmitter gain = 20")
    else:
        parts.append("Linear transmitter gain = " + _one(_v))
    # Output IP3 (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output IP3 (dBm)")
    if _v in (None, ''):
        parts.append("Output IP3 = Inf")
    else:
        parts.append("Output IP3 = " + _one(_v))
    # Lookup table：要填值或数据，取实例值或占位符
    _v = _get(values, "Lookup table")
    if _v in (None, ''):
        parts.append("Lookup table = [-25, 5, -1; -10, 20, -2; 0, 27, 5; 5, 28, 12]")
    else:
        parts.append("Lookup table = " + _one(_v))
    # Loss factor (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Loss factor (dB)")
    if _v in (None, ''):
        parts.append("Transmit loss factor = 0")
    else:
        parts.append("Transmit loss factor = " + _one(_v))
    # Enable transmitter status output：开关量，if/else 分支
    _v = _get(values, "Enable transmitter status output")
    if _v is None:
        parts.append("Enable transmitter status output = off")
    elif _on(_v):
        parts.append("Enable transmitter status output = on")
    else:
        parts.append("Enable transmitter status output = off")
    # Preserve coherence among pulses：开关量，if/else 分支
    _v = _get(values, "Preserve coherence among pulses")
    if _v is None:
        parts.append("Preserve coherence among pulses = on")
    elif _on(_v):
        parts.append("Preserve coherence among pulses = on")
    else:
        parts.append("Preserve coherence among pulses = off")
    # Enable pulse phase noise output：开关量，if/else 分支
    _v = _get(values, "Enable pulse phase noise output")
    if _v is None:
        parts.append("Enable pulse phase noise output = off")
    elif _on(_v):
        parts.append("Enable pulse phase noise output = on")
    else:
        parts.append("Enable pulse phase noise output = off")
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
    # Add noise to input signal：开关量，if/else 分支
    _v = _get(values, "Add noise to input signal")
    if _v is None:
        parts.append("Add noise to input signal = off")
    elif _on(_v):
        parts.append("Add noise to input signal = on")
    else:
        parts.append("Add noise to input signal = off")
    # Input noise temperature (K)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input noise temperature (K)")
    if _v in (None, ''):
        parts.append("Input noise temperature = 290")
    else:
        parts.append("Input noise temperature = " + _one(_v))
    # Noise method：选择量，按文档取值分支
    _v = _get(values, "Noise method")
    if _v is None:
        parts.append("Noise method = None")
    elif _same(_v, "None"):
        parts.append("Noise method = None")
    elif _same(_v, "Noise figure"):
        parts.append("Noise method = Noise figure")
    elif _same(_v, "Noise factor"):
        parts.append("Noise method = Noise factor")
    elif _same(_v, "Noise temperature"):
        parts.append("Noise method = Noise temperature")
    else:
        parts.append("Noise method = " + _one(_v))
    # Noise figure (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise figure (dB)")
    if _v in (None, ''):
        parts.append("Noise figure = 3")
    else:
        parts.append("Noise figure = " + _one(_v))
    # Noise factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise factor")
    if _v in (None, ''):
        parts.append("Noise factor = 2")
    else:
        parts.append("Noise factor = " + _one(_v))
    # Reference temperature (K)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference temperature (K)")
    if _v in (None, ''):
        parts.append("Reference temperature = 290")
    else:
        parts.append("Reference temperature = " + _one(_v))
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Sample rate = 1e6")
    else:
        parts.append("Sample rate = " + _one(_v))
    # Inherit sample rate：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate")
    if _v is None:
        parts.append("Inherit sample rate from upstream blocks = on")
    elif _on(_v):
        parts.append("Inherit sample rate from upstream blocks = on")
    else:
        parts.append("Inherit sample rate from upstream blocks = off")
    # Phased offset (degrees)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phased offset (degrees)")
    if _v in (None, ''):
        parts.append("Phase offset = 0")
    else:
        parts.append("Phase offset = " + _one(_v))
    # Source of seed for random number generator：选择量，按文档取值分支
    _v = _get(values, "Source of seed for random number generator")
    if _v is None:
        parts.append("Source of seed for random number generator = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of seed for random number generator = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of seed for random number generator = Property")
    else:
        parts.append("Source of seed for random number generator = " + _one(_v))
    # Seed for random number generator：要填值或数据，取实例值或占位符
    _v = _get(values, "Seed for random number generator")
    if _v in (None, ''):
        parts.append("Seed for random number generator = 0")
    else:
        parts.append("Seed for random number generator = " + _one(_v))

