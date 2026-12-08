# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Filtering/Adaptive Filters/Frequency_Domain_Adaptive_Filter.md
"""块描述：dsp.simulink.FrequencyDomainAdaptiveFilter（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.FrequencyDomainAdaptiveFilter"
TITLE = "Frequency-Domain Adaptive Filter"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Adaptive Filters/Frequency_Domain_Adaptive_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute output, error, and coefficients using frequency domain FIR adaptive filter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Frequency-Domain Adaptive Filter block implements an adaptive finite impulse response (FIR) filter in the frequency domain using the fast block least mean squares (LMS) algorithm."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "Data input column vector"),
    ("Desired", "input", "Desired signal column vector"),
    ("Mu", "input", "Step size input real scalar in the range (0,1]"),
    ("Leak", "input", "Leakage factor input real scalar in the range (0,1]"),
    ("Avrg", "input", "Averaging factor input real scalar in the range (0,1]"),
    ("Offset", "input", "Offset for normalization terms nonnegative real scalar"),
    ("Adapt", "input", "Enable filter coefficient updates nonnegative real scalar"),
    ("Reset", "input", "Enable filter states reset nonnegative real scalar"),
    ("Output", "output", "Filtered output column vector"),
    ("Error", "output", "Difference between output and desired signal column vector"),
    ("FFTCoeffs", "output", "Current FFT coefficients of filter row vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Method", "Method", "Method to calculate filter coefficients Constrained", "choice", "FDAF"),
    ("Filter length", "Filter length", "Length of filter coefficients vector", "value", "32"),
    ("Block length", "Block length", "Block length for coefficient updates", "value", "32"),
    ("Specify step size from port", "Specify step size from port", "Flag to specify step size", "toggle", "off"),
    ("Step size", "Step size", "Adaptation step size", "value", "1"),
    ("Specify leakage factor from port", "Specify leakage factor from port", "Flag to specify leakage factor", "toggle", "off"),
    ("LeakageFactor", "LeakageFactor", "Adaptation leakage factor", "value", "1"),
    ("Specify averaging factor from port", "Specify averaging factor from port", "Flag to specify averaging factor", "toggle", "off"),
    ("Averaging factor", "Averaging factor", "Averaging factor for signal power", "value", "0.9"),
    ("Specify offset from port", "Specify offset from port", "Flag to specify offset", "toggle", "off"),
    ("Offset", "Offset", "Offset for normalization terms", "value", "0"),
    ("Initial FFT input signal power", "Initial FFT input signal power", "Initial", "value", "FFT input signal power 1"),
    ("Initial time-domain coefficients", "Initial time-domain coefficients", "Initial time-domain coefficients of filter", "value", "0"),
    ("Enable adapt port", "Enable adapt port", "Flag to enable coefficient update", "toggle", "off"),
    ("Enable reset port", "Enable reset port", "Flag to reset internal states", "toggle", "off"),
    ("Output filter FFT coefficients", "Output filter FFT coefficients", "Flag to output the DFT of the filter coefficients", "toggle", "off"),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Interpreted execution"),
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
    # Method：选择量，按文档取值分支
    _v = _get(values, "Method")
    if _v is None:
        parts.append("Method to calculate filter coefficients Constrained = FDAF")
    elif _same(_v, "FDAF"):
        parts.append("Method to calculate filter coefficients Constrained = FDAF")
    elif _same(_v, "Partitioned constrained FDAF"):
        parts.append("Method to calculate filter coefficients Constrained = Partitioned constrained FDAF")
    elif _same(_v, "Unconstrained FDAF"):
        parts.append("Method to calculate filter coefficients Constrained = Unconstrained FDAF")
    elif _same(_v, "Partitioned unconstrained FDAF"):
        parts.append("Method to calculate filter coefficients Constrained = Partitioned unconstrained FDAF")
    else:
        parts.append("Method to calculate filter coefficients Constrained = " + _one(_v))
    # Filter length：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter length")
    if _v in (None, ''):
        parts.append("Length of filter coefficients vector = 32")
    else:
        parts.append("Length of filter coefficients vector = " + _one(_v))
    # Block length：要填值或数据，取实例值或占位符
    _v = _get(values, "Block length")
    if _v in (None, ''):
        parts.append("Block length for coefficient updates = 32")
    else:
        parts.append("Block length for coefficient updates = " + _one(_v))
    # Specify step size from port：开关量，if/else 分支
    _v = _get(values, "Specify step size from port")
    if _v is None:
        parts.append("Flag to specify step size = off")
    elif _on(_v):
        parts.append("Flag to specify step size = on")
    else:
        parts.append("Flag to specify step size = off")
    # Step size：要填值或数据，取实例值或占位符
    _v = _get(values, "Step size")
    if _v in (None, ''):
        parts.append("Adaptation step size = 1")
    else:
        parts.append("Adaptation step size = " + _one(_v))
    # Specify leakage factor from port：开关量，if/else 分支
    _v = _get(values, "Specify leakage factor from port")
    if _v is None:
        parts.append("Flag to specify leakage factor = off")
    elif _on(_v):
        parts.append("Flag to specify leakage factor = on")
    else:
        parts.append("Flag to specify leakage factor = off")
    # LeakageFactor：要填值或数据，取实例值或占位符
    _v = _get(values, "LeakageFactor")
    if _v in (None, ''):
        parts.append("Adaptation leakage factor = 1")
    else:
        parts.append("Adaptation leakage factor = " + _one(_v))
    # Specify averaging factor from port：开关量，if/else 分支
    _v = _get(values, "Specify averaging factor from port")
    if _v is None:
        parts.append("Flag to specify averaging factor = off")
    elif _on(_v):
        parts.append("Flag to specify averaging factor = on")
    else:
        parts.append("Flag to specify averaging factor = off")
    # Averaging factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Averaging factor")
    if _v in (None, ''):
        parts.append("Averaging factor for signal power = 0.9")
    else:
        parts.append("Averaging factor for signal power = " + _one(_v))
    # Specify offset from port：开关量，if/else 分支
    _v = _get(values, "Specify offset from port")
    if _v is None:
        parts.append("Flag to specify offset = off")
    elif _on(_v):
        parts.append("Flag to specify offset = on")
    else:
        parts.append("Flag to specify offset = off")
    # Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset")
    if _v in (None, ''):
        parts.append("Offset for normalization terms = 0")
    else:
        parts.append("Offset for normalization terms = " + _one(_v))
    # Initial FFT input signal power：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial FFT input signal power")
    if _v in (None, ''):
        parts.append("Initial = FFT input signal power 1")
    else:
        parts.append("Initial = " + _one(_v))
    # Initial time-domain coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial time-domain coefficients")
    if _v in (None, ''):
        parts.append("Initial time-domain coefficients of filter = 0")
    else:
        parts.append("Initial time-domain coefficients of filter = " + _one(_v))
    # Enable adapt port：开关量，if/else 分支
    _v = _get(values, "Enable adapt port")
    if _v is None:
        parts.append("Flag to enable coefficient update = off")
    elif _on(_v):
        parts.append("Flag to enable coefficient update = on")
    else:
        parts.append("Flag to enable coefficient update = off")
    # Enable reset port：开关量，if/else 分支
    _v = _get(values, "Enable reset port")
    if _v is None:
        parts.append("Flag to reset internal states = off")
    elif _on(_v):
        parts.append("Flag to reset internal states = on")
    else:
        parts.append("Flag to reset internal states = off")
    # Output filter FFT coefficients：开关量，if/else 分支
    _v = _get(values, "Output filter FFT coefficients")
    if _v is None:
        parts.append("Flag to output the DFT of the filter coefficients = off")
    elif _on(_v):
        parts.append("Flag to output the DFT of the filter coefficients = on")
    else:
        parts.append("Flag to output the DFT of the filter coefficients = off")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("Type of simulation to run = Code generation")
    else:
        parts.append("Type of simulation to run = " + _one(_v))

