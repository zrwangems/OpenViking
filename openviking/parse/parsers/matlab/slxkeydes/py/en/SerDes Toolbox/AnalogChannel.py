# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/SerDes Toolbox/Utilities/Analog_Channel.md
"""块描述：AnalogChannel（SerDes Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "AnalogChannel"
TITLE = "Analog Channel"
TOOLBOX = "SerDes Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "SerDes Toolbox/Utilities/Analog_Channel.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Construct loss model from channel loss metric or impulse response"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Analog Channel block constructs a loss model using a channel loss metric or an impulse response from another source in a SerDes Toolbox™ model. Analog model inputs are only used for IBIS file construction when using impulse response."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("WaveIn", "input", "Input signal scalar | vector"),
    ("WaveOut", "output", "Modified output data scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Channel model", "Channel model", "Source of channel model", "choice", "Loss model"),
    ("Target frequency (Hz)", "Target frequency (Hz)", "Frequency for desired channel loss", "value", "20e9"),
    ("Loss (dB)", "Loss (dB)", "Channel loss at target frequency", "value", "8"),
    ("Impedance (Ohms)", "Impedance (Ohms)", "Channel characteristic impedance positive real scalar", "value", None),
    ("Impulse response", "Impulse response", "User provided impulse response", "value", "[zeros(1,63),1/SampleInterval,zeros(1,192)]"),
    ("Impulse sample interval", "Impulse sample interval", "Sample interval of user provided impulse response", "value", "6.25e-12"),
    ("Tx R (Ohms)", "Tx R (Ohms)", "Single-ended impedance of transmitter analog model", "value", "50"),
    ("Tx C (F)", "Tx C (F)", "Capacitance of transmitter analog model", "value", "100e-15"),
    ("Rx R (Ohms)", "Rx R (Ohms)", "Single-ended impedance of receiver analog model", "value", "50"),
    ("Rx C (F)", "Rx C (F)", "Capacitance of receiver analog model", "value", "200e-15"),
    ("Rise time (s)", "Rise time (s)", "20%−80% rise time of stimulus input", "value", "10e-12"),
    ("Voltage (V)", "Voltage (V)", "Peak-to-peak voltage at input of transmitter analog model", "value", "1"),
    ("Include crosstalk", "Include crosstalk", "Include crosstalk in simulation", "toggle", "off"),
    ("Specification", "Specification", "Specify magnitude of near and far end aggressors", "choice", "100GBASE-CR4"),
    ("Far end crosstalk ICN (V)", "Far end crosstalk ICN (V)", "Desired integrated noise level of far end aggressor", "value", "15e-3"),
    ("Near end crosstalk ICN (V)", "Near end crosstalk ICN (V)", "Desired integrated noise level of near end aggressor", "value", "10e-3"),
    ("Symbol Time (s)", "Symbol Time (s)", "Symbol time of far end crosstalk stimulus", "value", "100e-12"),
    ("Delay (s)", "Delay (s)", "Delay offset of far end crosstalk stimulus", "value", "0"),
    ("Modulation", "Modulation", "Modulation levels of far end crosstalk stimulus", "value", "NRZ"),
    ("PRBS Order", "PRBS Order", "PRBS order of far end crosstalk stimulus", "value", "7"),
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
    # Channel model：选择量，按文档取值分支
    _v = _get(values, "Channel model")
    if _v is None:
        parts.append("Source of channel model = Loss model")
    elif _same(_v, "Loss model"):
        parts.append("Source of channel model = Loss model")
    elif _same(_v, "Impulse response"):
        parts.append("Source of channel model = Impulse response")
    else:
        parts.append("Source of channel model = " + _one(_v))
    # Target frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target frequency (Hz)")
    if _v in (None, ''):
        parts.append("Frequency for desired channel loss = 20e9")
    else:
        parts.append("Frequency for desired channel loss = " + _one(_v))
    # Loss (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Loss (dB)")
    if _v in (None, ''):
        parts.append("Channel loss at target frequency = 8")
    else:
        parts.append("Channel loss at target frequency = " + _one(_v))
    # Impedance (Ohms)：要填值或数据，取实例值或占位符
    _v = _get(values, "Impedance (Ohms)")
    if _v not in (None, ''):
        parts.append("Channel characteristic impedance positive real scalar = " + _one(_v))
    # Impulse response：要填值或数据，取实例值或占位符
    _v = _get(values, "Impulse response")
    if _v in (None, ''):
        parts.append("User provided impulse response = [zeros(1,63),1/SampleInterval,zeros(1,192)]")
    else:
        parts.append("User provided impulse response = " + _one(_v))
    # Impulse sample interval：要填值或数据，取实例值或占位符
    _v = _get(values, "Impulse sample interval")
    if _v in (None, ''):
        parts.append("Sample interval of user provided impulse response = 6.25e-12")
    else:
        parts.append("Sample interval of user provided impulse response = " + _one(_v))
    # Tx R (Ohms)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tx R (Ohms)")
    if _v in (None, ''):
        parts.append("Single-ended impedance of transmitter analog model = 50")
    else:
        parts.append("Single-ended impedance of transmitter analog model = " + _one(_v))
    # Tx C (F)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tx C (F)")
    if _v in (None, ''):
        parts.append("Capacitance of transmitter analog model = 100e-15")
    else:
        parts.append("Capacitance of transmitter analog model = " + _one(_v))
    # Rx R (Ohms)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rx R (Ohms)")
    if _v in (None, ''):
        parts.append("Single-ended impedance of receiver analog model = 50")
    else:
        parts.append("Single-ended impedance of receiver analog model = " + _one(_v))
    # Rx C (F)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rx C (F)")
    if _v in (None, ''):
        parts.append("Capacitance of receiver analog model = 200e-15")
    else:
        parts.append("Capacitance of receiver analog model = " + _one(_v))
    # Rise time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rise time (s)")
    if _v in (None, ''):
        parts.append("20%−80% rise time of stimulus input = 10e-12")
    else:
        parts.append("20%−80% rise time of stimulus input = " + _one(_v))
    # Voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage (V)")
    if _v in (None, ''):
        parts.append("Peak-to-peak voltage at input of transmitter analog model = 1")
    else:
        parts.append("Peak-to-peak voltage at input of transmitter analog model = " + _one(_v))
    # Include crosstalk：开关量，if/else 分支
    _v = _get(values, "Include crosstalk")
    if _v is None:
        parts.append("Include crosstalk in simulation = off")
    elif _on(_v):
        parts.append("Include crosstalk in simulation = on")
    else:
        parts.append("Include crosstalk in simulation = off")
    # Specification：选择量，按文档取值分支
    _v = _get(values, "Specification")
    if _v is None:
        parts.append("Specify magnitude of near and far end aggressors = 100GBASE-CR4")
    elif _same(_v, "100GBASE-CR4"):
        parts.append("Specify magnitude of near and far end aggressors = 100GBASE-CR4")
    elif _same(_v, "CEI-25G-LR"):
        parts.append("Specify magnitude of near and far end aggressors = CEI-25G-LR")
    elif _same(_v, "CEI-28G-SR"):
        parts.append("Specify magnitude of near and far end aggressors = CEI-28G-SR")
    elif _same(_v, "CEI-28G-VSR"):
        parts.append("Specify magnitude of near and far end aggressors = CEI-28G-VSR")
    elif _same(_v, "Custom"):
        parts.append("Specify magnitude of near and far end aggressors = Custom")
    else:
        parts.append("Specify magnitude of near and far end aggressors = " + _one(_v))
    # Far end crosstalk ICN (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Far end crosstalk ICN (V)")
    if _v in (None, ''):
        parts.append("Desired integrated noise level of far end aggressor = 15e-3")
    else:
        parts.append("Desired integrated noise level of far end aggressor = " + _one(_v))
    # Near end crosstalk ICN (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Near end crosstalk ICN (V)")
    if _v in (None, ''):
        parts.append("Desired integrated noise level of near end aggressor = 10e-3")
    else:
        parts.append("Desired integrated noise level of near end aggressor = " + _one(_v))
    # Symbol Time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol Time (s)")
    if _v in (None, ''):
        parts.append("Symbol time of far end crosstalk stimulus = 100e-12")
    else:
        parts.append("Symbol time of far end crosstalk stimulus = " + _one(_v))
    # Delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Delay (s)")
    if _v in (None, ''):
        parts.append("Delay offset of far end crosstalk stimulus = 0")
    else:
        parts.append("Delay offset of far end crosstalk stimulus = " + _one(_v))
    # Modulation：要填值或数据，取实例值或占位符
    _v = _get(values, "Modulation")
    if _v in (None, ''):
        parts.append("Modulation levels of far end crosstalk stimulus = NRZ")
    else:
        parts.append("Modulation levels of far end crosstalk stimulus = " + _one(_v))
    # PRBS Order：要填值或数据，取实例值或占位符
    _v = _get(values, "PRBS Order")
    if _v in (None, ''):
        parts.append("PRBS order of far end crosstalk stimulus = 7")
    else:
        parts.append("PRBS order of far end crosstalk stimulus = " + _one(_v))

