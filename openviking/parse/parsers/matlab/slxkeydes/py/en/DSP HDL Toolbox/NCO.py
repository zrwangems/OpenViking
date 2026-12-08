# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP HDL Toolbox/Signal Operations/NCO.md
"""块描述：NCO（DSP HDL Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "NCO"
TITLE = "NCO"
TOOLBOX = "DSP HDL Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP HDL Toolbox/Signal Operations/NCO.md",
    "DSP HDL Toolbox/Sources/NCO.md",
    "DSP System Toolbox/Signal Operations/NCO.md",
    "DSP System Toolbox/Sources/NCO.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate real or complex sinusoidal signals"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The NCO block generates real or complex sinusoidal signals, while providing hardware-friendly control signals."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("inc", "input", "Phase increment scalar integer"),
    ("offset", "input", "Phase offset scalar integer"),
    ("dither", "input", "Dither integer | column vector of integers"),
    ("valid", "input", "Control signal that enables NCO operation scalar"),
    ("reset accum", "input", "Resets the accumulator scalar"),
    ("sin, cos, exp", "output", "Generated waveform scalar | column vector"),
    ("phase", "output", "Current phase of NCO scalar | column vector"),
    ("valid", "output", "Indicates validity of output data scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Phase increment source", "Phase increment source", "Source of phase increment", "choice", "Input port"),
    ("Phase increment", "Phase increment", "Phase increment for generated waveform", "value", "100"),
    ("Phase offset source", "Phase offset source", "Source of phase offset", "choice", "Input port"),
    ("Phase offset", "Phase offset", "Phase offset for generated waveform", "value", "0"),
    ("Dither source", "Dither source", "Source of number of dither bits", "choice", "Property"),
    ("Number of dither bits", "Number of dither bits", "Bits used to express dither", "value", "4"),
    ("Samples per frame", "Samples per frame", "Vector size for frame-based input and output", "value", "1"),
    ("Enable look up table compression method", "Enable look up table compression method", "Compress the lookup table", "toggle", "off"),
    ("Enable accumulator reset input port", "Enable accumulator reset input port", "Enable reset control signal", "toggle", "off"),
    ("Type of output signal", "Type of output signal", "Format of output waveform", "choice", "Sine"),
    ("Enable phase port", "Enable phase port", "Output current phase", "toggle", "off"),
    ("Rounding Mode", "Rounding Mode", "Rounding mode for fixed-point operations Floor", "value", None),
    ("Overflow mode", "Overflow mode", "Overflow mode for fixed-point operations Wrap", "value", None),
    ("Accumulator Data Type", "Accumulator Data Type", "Accumulator data type Binary point scaling", "value", None),
    ("Accumulator Signed", "Accumulator Signed", "Signed or unsigned accumulator data format Signed", "value", None),
    ("Accumulator Word length", "Accumulator Word length", "Accumulator word length", "value", "16"),
    ("Accumulator Fraction length", "Accumulator Fraction length", "Accumulator fraction length", "value", "0"),
    ("Quantize phase", "Quantize phase", "Quantize accumulated phase", "toggle", "off"),
    ("Number of quantizer accumulator bits", "Number of quantizer accumulator bits", "Number of quantizer accumulator bits", "value", "12"),
    ("Output Data Type", "Output Data Type", "Output data type", "choice", "Binary point scaling"),
    ("Output Signed", "Output Signed", "Signed or unsigned output data format Signed", "value", None),
    ("Output Word length", "Output Word length", "Output word length", "value", "16"),
    ("Output Fraction length", "Output Fraction length", "Output fraction length", "value", "14"),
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
    # Phase increment source：选择量，按文档取值分支
    _v = _get(values, "Phase increment source")
    if _v is None:
        parts.append("Source of phase increment = Input port")
    elif _same(_v, "Input port"):
        parts.append("Source of phase increment = Input port")
    elif _same(_v, "Property"):
        parts.append("Source of phase increment = Property")
    else:
        parts.append("Source of phase increment = " + _one(_v))
    # Phase increment：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase increment")
    if _v in (None, ''):
        parts.append("Phase increment for generated waveform = 100")
    else:
        parts.append("Phase increment for generated waveform = " + _one(_v))
    # Phase offset source：选择量，按文档取值分支
    _v = _get(values, "Phase offset source")
    if _v is None:
        parts.append("Source of phase offset = Input port")
    elif _same(_v, "Input port"):
        parts.append("Source of phase offset = Input port")
    elif _same(_v, "Property"):
        parts.append("Source of phase offset = Property")
    else:
        parts.append("Source of phase offset = " + _one(_v))
    # Phase offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset")
    if _v in (None, ''):
        parts.append("Phase offset for generated waveform = 0")
    else:
        parts.append("Phase offset for generated waveform = " + _one(_v))
    # Dither source：选择量，按文档取值分支
    _v = _get(values, "Dither source")
    if _v is None:
        parts.append("Source of number of dither bits = Property")
    elif _same(_v, "Property"):
        parts.append("Source of number of dither bits = Property")
    elif _same(_v, "Input port"):
        parts.append("Source of number of dither bits = Input port")
    elif _same(_v, "None"):
        parts.append("Source of number of dither bits = None")
    else:
        parts.append("Source of number of dither bits = " + _one(_v))
    # Number of dither bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of dither bits")
    if _v in (None, ''):
        parts.append("Bits used to express dither = 4")
    else:
        parts.append("Bits used to express dither = " + _one(_v))
    # Samples per frame：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per frame")
    if _v in (None, ''):
        parts.append("Vector size for frame-based input and output = 1")
    else:
        parts.append("Vector size for frame-based input and output = " + _one(_v))
    # Enable look up table compression method：开关量，if/else 分支
    _v = _get(values, "Enable look up table compression method")
    if _v is None:
        parts.append("Compress the lookup table = off")
    elif _on(_v):
        parts.append("Compress the lookup table = on")
    else:
        parts.append("Compress the lookup table = off")
    # Enable accumulator reset input port：开关量，if/else 分支
    _v = _get(values, "Enable accumulator reset input port")
    if _v is None:
        parts.append("Enable reset control signal = off")
    elif _on(_v):
        parts.append("Enable reset control signal = on")
    else:
        parts.append("Enable reset control signal = off")
    # Type of output signal：选择量，按文档取值分支
    _v = _get(values, "Type of output signal")
    if _v is None:
        parts.append("Format of output waveform = Sine")
    elif _same(_v, "Sine"):
        parts.append("Format of output waveform = Sine")
    elif _same(_v, "Cosine"):
        parts.append("Format of output waveform = Cosine")
    elif _same(_v, "Complex exponential"):
        parts.append("Format of output waveform = Complex exponential")
    elif _same(_v, "Sine and cosine"):
        parts.append("Format of output waveform = Sine and cosine")
    else:
        parts.append("Format of output waveform = " + _one(_v))
    # Enable phase port：开关量，if/else 分支
    _v = _get(values, "Enable phase port")
    if _v is None:
        parts.append("Output current phase = off")
    elif _on(_v):
        parts.append("Output current phase = on")
    else:
        parts.append("Output current phase = off")
    # Rounding Mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding Mode")
    if _v not in (None, ''):
        parts.append("Rounding mode for fixed-point operations Floor = " + _one(_v))
    # Overflow mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Overflow mode")
    if _v not in (None, ''):
        parts.append("Overflow mode for fixed-point operations Wrap = " + _one(_v))
    # Accumulator Data Type：要填值或数据，取实例值或占位符
    _v = _get(values, "Accumulator Data Type")
    if _v not in (None, ''):
        parts.append("Accumulator data type Binary point scaling = " + _one(_v))
    # Accumulator Signed：要填值或数据，取实例值或占位符
    _v = _get(values, "Accumulator Signed")
    if _v not in (None, ''):
        parts.append("Signed or unsigned accumulator data format Signed = " + _one(_v))
    # Accumulator Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Accumulator Word length")
    if _v in (None, ''):
        parts.append("Accumulator word length = 16")
    else:
        parts.append("Accumulator word length = " + _one(_v))
    # Accumulator Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Accumulator Fraction length")
    if _v in (None, ''):
        parts.append("Accumulator fraction length = 0")
    else:
        parts.append("Accumulator fraction length = " + _one(_v))
    # Quantize phase：开关量，if/else 分支
    _v = _get(values, "Quantize phase")
    if _v is None:
        parts.append("Quantize accumulated phase = off")
    elif _on(_v):
        parts.append("Quantize accumulated phase = on")
    else:
        parts.append("Quantize accumulated phase = off")
    # Number of quantizer accumulator bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of quantizer accumulator bits")
    if _v in (None, ''):
        parts.append("Number of quantizer accumulator bits = 12")
    else:
        parts.append("Number of quantizer accumulator bits = " + _one(_v))
    # Output Data Type：选择量，按文档取值分支
    _v = _get(values, "Output Data Type")
    if _v is None:
        parts.append("Output data type = Binary point scaling")
    elif _same(_v, "Binary point scaling"):
        parts.append("Output data type = Binary point scaling")
    elif _same(_v, "double"):
        parts.append("Output data type = double")
    elif _same(_v, "single"):
        parts.append("Output data type = single")
    else:
        parts.append("Output data type = " + _one(_v))
    # Output Signed：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Signed")
    if _v not in (None, ''):
        parts.append("Signed or unsigned output data format Signed = " + _one(_v))
    # Output Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Word length")
    if _v in (None, ''):
        parts.append("Output word length = 16")
    else:
        parts.append("Output word length = " + _one(_v))
    # Output Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Fraction length")
    if _v in (None, ''):
        parts.append("Output fraction length = 14")
    else:
        parts.append("Output fraction length = " + _one(_v))

