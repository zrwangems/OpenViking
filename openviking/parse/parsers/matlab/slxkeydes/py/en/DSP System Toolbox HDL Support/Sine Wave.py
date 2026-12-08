# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox HDL Support/Sources/Sine_Wave.md
"""块描述：Sine Wave（DSP System Toolbox HDL Support，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Sine Wave"
TITLE = "Sine Wave"
TOOLBOX = "DSP System Toolbox HDL Support"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox HDL Support/Sources/Sine_Wave.md",
    "DSP System Toolbox/Sources/Sine_Wave.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate continuous or discrete sine wave"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Sine Wave block generates a multichannel real or complex sinusoidal signal, with independent amplitude, frequency, and phase in each output channel. The block supports floating point and signed fixed-point data types."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "Sinusoidal signal scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Amplitude", "Amplitude", "Amplitude of sine waves", "value", "1"),
    ("Frequency (Hz)", "Frequency (Hz)", "Frequency of each sine wave", "value", "100"),
    ("Phase offset (rad)", "Phase offset (rad)", "Phase offset", "value", "0"),
    ("Sample mode", "Sample mode", "Continuous or discrete sampling mode", "choice", "Discrete"),
    ("Output complexity", "Output complexity", "Real or complex waveform", "choice", "Real"),
    ("Computation method", "Computation method", "Method for computing discrete-time sinusoids", "choice", "Trigonometric fcn"),
    ("Optimize table for", "Optimize table for", "Optimize for speed or memory", "choice", "Speed"),
    ("Sample time", "Sample time", "Sample period", "value", "1/1000"),
    ("Samples per frame", "Samples per frame", "Samples per frame", "value", "1"),
    ("Resetting states when re-enabled", "Resetting states when re-enabled", "State behavior inside enabled subsystems", "choice", "Restart at time zero"),
    ("Output data type", "Output data type", "Output data type", "choice", "double"),
    ("Mode", "Mode", "Data type mode", "value", "Built in"),
    ("Signedness", "Signedness", "Signedness of fixed-point data Signed", "value", None),
    ("Scaling", "Scaling", "Method for scaling fixed-point data", "choice", "Best precision"),
    ("Word length", "Word length", "Bit size of the word that holds the quantized integer", "value", "16"),
    ("Fraction length", "Fraction length", "Fraction length for fixed-point data type", "value", "0"),
    ("Data type override", "Data type override", "Data type override mode", "choice", "Inherit"),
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
    # Amplitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Amplitude")
    if _v in (None, ''):
        parts.append("Amplitude of sine waves = 1")
    else:
        parts.append("Amplitude of sine waves = " + _one(_v))
    # Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency (Hz)")
    if _v in (None, ''):
        parts.append("Frequency of each sine wave = 100")
    else:
        parts.append("Frequency of each sine wave = " + _one(_v))
    # Phase offset (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset (rad)")
    if _v in (None, ''):
        parts.append("Phase offset = 0")
    else:
        parts.append("Phase offset = " + _one(_v))
    # Sample mode：选择量，按文档取值分支
    _v = _get(values, "Sample mode")
    if _v is None:
        parts.append("Continuous or discrete sampling mode = Discrete")
    elif _same(_v, "Discrete"):
        parts.append("Continuous or discrete sampling mode = Discrete")
    elif _same(_v, "Continuous"):
        parts.append("Continuous or discrete sampling mode = Continuous")
    else:
        parts.append("Continuous or discrete sampling mode = " + _one(_v))
    # Output complexity：选择量，按文档取值分支
    _v = _get(values, "Output complexity")
    if _v is None:
        parts.append("Real or complex waveform = Real")
    elif _same(_v, "Real"):
        parts.append("Real or complex waveform = Real")
    elif _same(_v, "Complex"):
        parts.append("Real or complex waveform = Complex")
    else:
        parts.append("Real or complex waveform = " + _one(_v))
    # Computation method：选择量，按文档取值分支
    _v = _get(values, "Computation method")
    if _v is None:
        parts.append("Method for computing discrete-time sinusoids = Trigonometric fcn")
    elif _same(_v, "Trigonometric fcn"):
        parts.append("Method for computing discrete-time sinusoids = Trigonometric fcn")
    elif _same(_v, "Table lookup"):
        parts.append("Method for computing discrete-time sinusoids = Table lookup")
    elif _same(_v, "Differential"):
        parts.append("Method for computing discrete-time sinusoids = Differential")
    else:
        parts.append("Method for computing discrete-time sinusoids = " + _one(_v))
    # Optimize table for：选择量，按文档取值分支
    _v = _get(values, "Optimize table for")
    if _v is None:
        parts.append("Optimize for speed or memory = Speed")
    elif _same(_v, "Speed"):
        parts.append("Optimize for speed or memory = Speed")
    elif _same(_v, "Memory"):
        parts.append("Optimize for speed or memory = Memory")
    else:
        parts.append("Optimize for speed or memory = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample period = 1/1000")
    else:
        parts.append("Sample period = " + _one(_v))
    # Samples per frame：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per frame")
    if _v in (None, ''):
        parts.append("Samples per frame = 1")
    else:
        parts.append("Samples per frame = " + _one(_v))
    # Resetting states when re-enabled：选择量，按文档取值分支
    _v = _get(values, "Resetting states when re-enabled")
    if _v is None:
        parts.append("State behavior inside enabled subsystems = Restart at time zero")
    elif _same(_v, "Restart at time zero"):
        parts.append("State behavior inside enabled subsystems = Restart at time zero")
    elif _same(_v, "Catch up to simulation time"):
        parts.append("State behavior inside enabled subsystems = Catch up to simulation time")
    else:
        parts.append("State behavior inside enabled subsystems = " + _one(_v))
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("Output data type = double")
    elif _same(_v, "double"):
        parts.append("Output data type = double")
    elif _same(_v, "single"):
        parts.append("Output data type = single")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("Output data type = fixdt(1,16)")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Output data type = fixdt(1,16,0)")
    elif _same(_v, "Inherit:Inherit via back propagation"):
        parts.append("Output data type = Inherit:Inherit via back propagation")
    else:
        parts.append("Output data type = " + _one(_v))
    # Mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("Data type mode = Built in")
    else:
        parts.append("Data type mode = " + _one(_v))
    # Signedness：要填值或数据，取实例值或占位符
    _v = _get(values, "Signedness")
    if _v not in (None, ''):
        parts.append("Signedness of fixed-point data Signed = " + _one(_v))
    # Scaling：选择量，按文档取值分支
    _v = _get(values, "Scaling")
    if _v is None:
        parts.append("Method for scaling fixed-point data = Best precision")
    elif _same(_v, "Best precision"):
        parts.append("Method for scaling fixed-point data = Best precision")
    elif _same(_v, "Binary point"):
        parts.append("Method for scaling fixed-point data = Binary point")
    else:
        parts.append("Method for scaling fixed-point data = " + _one(_v))
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("Bit size of the word that holds the quantized integer = 16")
    else:
        parts.append("Bit size of the word that holds the quantized integer = " + _one(_v))
    # Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v in (None, ''):
        parts.append("Fraction length for fixed-point data type = 0")
    else:
        parts.append("Fraction length for fixed-point data type = " + _one(_v))
    # Data type override：选择量，按文档取值分支
    _v = _get(values, "Data type override")
    if _v is None:
        parts.append("Data type override mode = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("Data type override mode = Inherit")
    elif _same(_v, "Off"):
        parts.append("Data type override mode = Off")
    else:
        parts.append("Data type override mode = " + _one(_v))

