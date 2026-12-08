# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Mixed-Signal Blockset/DAC/Measurements & Testbenches/DAC_DC_Measurement.md
"""块描述：DACDCMeasurement（Mixed-Signal Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DACDCMeasurement"
TITLE = "DAC DC Measurement"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/DAC/Measurements & Testbenches/DAC_DC_Measurement.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Measure DC performance metrics of DAC output"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The DAC DC Measurement block measures DAC DC performance metrics such as offset error, gain error, integral nonlinearity (INL), and differential nonlinearity (DNL) errors."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("digital", "input", "Digital input signal from DAC scalar"),
    ("analog", "input", "Converted analog signal from DAC scalar"),
    ("start", "input", "External clock to start conversion scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input polarity", "Input polarity", "Polarity of input signal to DAC", "choice", "Bipolar"),
    ("Reference (V)", "Reference (V)", "Reference voltage", "value", "2"),
    ("Bias (V)", "Bias (V)", "Bias voltage added to output", "value", "0"),
    ("Settling time (s)", "Settling time (s)", "Time required for output to settle", "value", "3e-7"),
    ("Hold off time (s)", "Hold off time (s)", "Delay before measurement analysis", "value", "1e-3"),
    ("Number of bits", "Number of bits", "Number of bits in input word", "value", "10"),
    ("Start conversion frequency (Hz)", "Start conversion frequency (Hz)", "Frequency of internal start conversion clock", "value", "1e6"),
    ("Recommended simulation stop time (s)", "Recommended simulation stop time (s)", "Minimum time simulation must run for meaningful result", "value", "0.02148"),
    ("Endpoint", "Endpoint", "Measure DNL, INL using endpoint method", "toggle", "on"),
    ("Best fit", "Best fit", "Measure DNL, INL using best fit method", "toggle", "on"),
    ("Output result to base workspace", "Output result to base workspace", "Store detailed test results to base workspace", "toggle", "off"),
    ("Workspace variable name", "Workspace variable name", "Name of the variable that stores detailed test results", "choice", "dac_dc_out"),
    ("Plot", "Plot", "Plot measurement results button", "action", None),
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
    # Input polarity：选择量，按文档取值分支
    _v = _get(values, "Input polarity")
    if _v is None:
        parts.append("Polarity of input signal to DAC = Bipolar")
    elif _same(_v, "Bipolar"):
        parts.append("Polarity of input signal to DAC = Bipolar")
    elif _same(_v, "Unipolar"):
        parts.append("Polarity of input signal to DAC = Unipolar")
    else:
        parts.append("Polarity of input signal to DAC = " + _one(_v))
    # Reference (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference (V)")
    if _v in (None, ''):
        parts.append("Reference voltage = 2")
    else:
        parts.append("Reference voltage = " + _one(_v))
    # Bias (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias (V)")
    if _v in (None, ''):
        parts.append("Bias voltage added to output = 0")
    else:
        parts.append("Bias voltage added to output = " + _one(_v))
    # Settling time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time (s)")
    if _v in (None, ''):
        parts.append("Time required for output to settle = 3e-7")
    else:
        parts.append("Time required for output to settle = " + _one(_v))
    # Hold off time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Hold off time (s)")
    if _v in (None, ''):
        parts.append("Delay before measurement analysis = 1e-3")
    else:
        parts.append("Delay before measurement analysis = " + _one(_v))
    # Number of bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bits")
    if _v in (None, ''):
        parts.append("Number of bits in input word = 10")
    else:
        parts.append("Number of bits in input word = " + _one(_v))
    # Start conversion frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Start conversion frequency (Hz)")
    if _v in (None, ''):
        parts.append("Frequency of internal start conversion clock = 1e6")
    else:
        parts.append("Frequency of internal start conversion clock = " + _one(_v))
    # Recommended simulation stop time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Recommended simulation stop time (s)")
    if _v in (None, ''):
        parts.append("Minimum time simulation must run for meaningful result = 0.02148")
    else:
        parts.append("Minimum time simulation must run for meaningful result = " + _one(_v))
    # Endpoint：开关量，if/else 分支
    _v = _get(values, "Endpoint")
    if _v is None:
        parts.append("Measure DNL, INL using endpoint method = on")
    elif _on(_v):
        parts.append("Measure DNL, INL using endpoint method = on")
    else:
        parts.append("Measure DNL, INL using endpoint method = off")
    # Best fit：开关量，if/else 分支
    _v = _get(values, "Best fit")
    if _v is None:
        parts.append("Measure DNL, INL using best fit method = on")
    elif _on(_v):
        parts.append("Measure DNL, INL using best fit method = on")
    else:
        parts.append("Measure DNL, INL using best fit method = off")
    # Output result to base workspace：开关量，if/else 分支
    _v = _get(values, "Output result to base workspace")
    if _v is None:
        parts.append("Store detailed test results to base workspace = off")
    elif _on(_v):
        parts.append("Store detailed test results to base workspace = on")
    else:
        parts.append("Store detailed test results to base workspace = off")
    # Workspace variable name：选择量，按文档取值分支
    _v = _get(values, "Workspace variable name")
    if _v is None:
        parts.append("Name of the variable that stores detailed test results = dac_dc_out")
    elif _same(_v, "dac_dc_out"):
        parts.append("Name of the variable that stores detailed test results = dac_dc_out")
    elif _same(_v, "character string"):
        parts.append("Name of the variable that stores detailed test results = character string")
    else:
        parts.append("Name of the variable that stores detailed test results = " + _one(_v))
    # Plot：按钮型，只有帮助说明
    parts.append("Plot measurement results")

