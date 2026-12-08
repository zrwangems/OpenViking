# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset/Sensor Decoders/Resolver_Decoder.md
"""块描述：Resolver Decoder Phase1（Motor Control Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Resolver Decoder Phase1"
TITLE = "Resolver Decoder"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset/Sensor Decoders/Resolver_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute motor mechanical position and speed and sine and cosine values of motor electrical position"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Resolver Decoder block computes the following for a resolver connected to the motor shaft: Mechanical angular position of motor、Sine and cosine values of electrical angular position of motor、Mechanical speed of motor。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V Sin", "input", "Sampled secondary sine signal vector"),
    ("V Cos", "input", "Sampled secondary cosine signal vector"),
    ("Reset", "input", "Reset PLL scalar"),
    ("θ m", "output", "Motor mechanical position scalar"),
    ("sinθ e", "output", "Sine of electrical motor position scalar"),
    ("cosθ e", "output", "Cosine of electrical motor position scalar"),
    ("ω m", "output", "Motor mechanical speed scalar"),
    ("PLL En", "output", "PLL status scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Computation method", "Computation method", "Computation method used by block", "choice", "Arithmetic"),
    ("Block Output", "Block Output", "Output of block", "choice", "Mechanical position"),
    ("Number of pole-pairs for resolver", "Number of pole-pairs for resolver", "Resolver pole pair count", "value", "1"),
    ("Type of excitation method", "Type of excitation method", "Resolver excitation method Sinusoidal", "choice", "Excitation"),
    ("Enable input normalization", "Enable input normalization", "Enable block to normalize inputs", "toggle", "off"),
    ("Discrete step size (s)", "Discrete step size (s)", "Sample time after which block executes again", "value", "50e-6"),
    ("Number of pole-pairs for motor", "Number of pole-pairs for motor", "Motor pole pair count", "value", "3"),
    ("Position offset (mechanical radians)", "Position offset (mechanical radians)", "Resolver mechanical position offset", "value", "(in radians) 0"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "choice", "Zero"),
    ("Phase delay (electrical radians)", "Phase delay (electrical radians)", "Phase delay for input signals", "value", "0.1746"),
    ("Number of samples per excitation cycle", "Number of samples per excitation cycle", "Samples per cycle of input signal", "value", "16"),
    ("Maximum application frequency (Hz)", "Maximum application frequency (Hz)", "Maximum applicable input frequency", "value", "7500"),
    ("Speed filter cutoff frequency (Hz)", "Speed filter cutoff frequency (Hz)", "Cutoff frequency of lowpass filter", "value", "10"),
    ("Number of data points for lookup table", "Number of data points for lookup table", "Size of lookup table array", "value", "1024"),
    ("Proportional (P)", "Proportional (P)", "Proportional controller gain", "value", "942.4778"),
    ("Integral (I)", "Integral (I)", "Integral controller gain", "value", "222066.099"),
    ("Error threshold (Hz)", "Error threshold (Hz)", "PLL error threshold", "value", "2e-2"),
    ("Position unit", "Position unit", "Unit of position output", "choice", "Radians"),
    ("Position data type", "Position data type", "Data type of angular position output", "choice", "single"),
    ("Table data type", "Table data type", "Data type of sine-cosine lookup table", "choice", "single"),
    ("Speed unit", "Speed unit", "Unit of speed output", "choice", "Degrees/Sec"),
    ("Speed data type", "Speed data type", "Data type of angular speed output", "choice", "single"),
    ("Base speed (RPM)", "Base speed (RPM)", "Base speed of the motor", "value", "(RPM) 2000"),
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
    # Computation method：选择量，按文档取值分支
    _v = _get(values, "Computation method")
    if _v is None:
        parts.append("Computation method used by block = Arithmetic")
    elif _same(_v, "Arithmetic"):
        parts.append("Computation method used by block = Arithmetic")
    elif _same(_v, "PLL"):
        parts.append("Computation method used by block = PLL")
    else:
        parts.append("Computation method used by block = " + _one(_v))
    # Block Output：选择量，按文档取值分支
    _v = _get(values, "Block Output")
    if _v is None:
        parts.append("Output of block = Mechanical position")
    elif _same(_v, "Mechanical position"):
        parts.append("Output of block = Mechanical position")
    elif _same(_v, "Sine and Cosine electrical position"):
        parts.append("Output of block = Sine and Cosine electrical position")
    elif _same(_v, "Mechanical speed"):
        parts.append("Output of block = Mechanical speed")
    else:
        parts.append("Output of block = " + _one(_v))
    # Number of pole-pairs for resolver：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole-pairs for resolver")
    if _v in (None, ''):
        parts.append("Resolver pole pair count = 1")
    else:
        parts.append("Resolver pole pair count = " + _one(_v))
    # Type of excitation method：选择量，按文档取值分支
    _v = _get(values, "Type of excitation method")
    if _v is None:
        parts.append("Resolver excitation method Sinusoidal = Excitation")
    elif _same(_v, "Excitation"):
        parts.append("Resolver excitation method Sinusoidal = Excitation")
    elif _same(_v, "Square Pulse Excitation"):
        parts.append("Resolver excitation method Sinusoidal = Square Pulse Excitation")
    else:
        parts.append("Resolver excitation method Sinusoidal = " + _one(_v))
    # Enable input normalization：开关量，if/else 分支
    _v = _get(values, "Enable input normalization")
    if _v is None:
        parts.append("Enable block to normalize inputs = off")
    elif _on(_v):
        parts.append("Enable block to normalize inputs = on")
    else:
        parts.append("Enable block to normalize inputs = off")
    # Discrete step size (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("Sample time after which block executes again = 50e-6")
    else:
        parts.append("Sample time after which block executes again = " + _one(_v))
    # Number of pole-pairs for motor：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole-pairs for motor")
    if _v in (None, ''):
        parts.append("Motor pole pair count = 3")
    else:
        parts.append("Motor pole pair count = " + _one(_v))
    # Position offset (mechanical radians)：要填值或数据，取实例值或占位符
    _v = _get(values, "Position offset (mechanical radians)")
    if _v in (None, ''):
        parts.append("Resolver mechanical position offset = (in radians) 0")
    else:
        parts.append("Resolver mechanical position offset = " + _one(_v))
    # Integer rounding mode：选择量，按文档取值分支
    _v = _get(values, "Integer rounding mode")
    if _v is None:
        parts.append("Rounding mode for fixed-point operations = Zero")
    elif _same(_v, "Zero"):
        parts.append("Rounding mode for fixed-point operations = Zero")
    elif _same(_v, "Simplest"):
        parts.append("Rounding mode for fixed-point operations = Simplest")
    else:
        parts.append("Rounding mode for fixed-point operations = " + _one(_v))
    # Phase delay (electrical radians)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase delay (electrical radians)")
    if _v in (None, ''):
        parts.append("Phase delay for input signals = 0.1746")
    else:
        parts.append("Phase delay for input signals = " + _one(_v))
    # Number of samples per excitation cycle：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples per excitation cycle")
    if _v in (None, ''):
        parts.append("Samples per cycle of input signal = 16")
    else:
        parts.append("Samples per cycle of input signal = " + _one(_v))
    # Maximum application frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum application frequency (Hz)")
    if _v in (None, ''):
        parts.append("Maximum applicable input frequency = 7500")
    else:
        parts.append("Maximum applicable input frequency = " + _one(_v))
    # Speed filter cutoff frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed filter cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("Cutoff frequency of lowpass filter = 10")
    else:
        parts.append("Cutoff frequency of lowpass filter = " + _one(_v))
    # Number of data points for lookup table：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of data points for lookup table")
    if _v in (None, ''):
        parts.append("Size of lookup table array = 1024")
    else:
        parts.append("Size of lookup table array = " + _one(_v))
    # Proportional (P)：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional (P)")
    if _v in (None, ''):
        parts.append("Proportional controller gain = 942.4778")
    else:
        parts.append("Proportional controller gain = " + _one(_v))
    # Integral (I)：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral (I)")
    if _v in (None, ''):
        parts.append("Integral controller gain = 222066.099")
    else:
        parts.append("Integral controller gain = " + _one(_v))
    # Error threshold (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Error threshold (Hz)")
    if _v in (None, ''):
        parts.append("PLL error threshold = 2e-2")
    else:
        parts.append("PLL error threshold = " + _one(_v))
    # Position unit：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("Unit of position output = Radians")
    elif _same(_v, "Radians"):
        parts.append("Unit of position output = Radians")
    elif _same(_v, "Degrees"):
        parts.append("Unit of position output = Degrees")
    elif _same(_v, "Per-unit"):
        parts.append("Unit of position output = Per-unit")
    else:
        parts.append("Unit of position output = " + _one(_v))
    # Position data type：选择量，按文档取值分支
    _v = _get(values, "Position data type")
    if _v is None:
        parts.append("Data type of angular position output = single")
    elif _same(_v, "single"):
        parts.append("Data type of angular position output = single")
    elif _same(_v, "double"):
        parts.append("Data type of angular position output = double")
    elif _same(_v, "fixed point"):
        parts.append("Data type of angular position output = fixed point")
    else:
        parts.append("Data type of angular position output = " + _one(_v))
    # Table data type：选择量，按文档取值分支
    _v = _get(values, "Table data type")
    if _v is None:
        parts.append("Data type of sine-cosine lookup table = single")
    elif _same(_v, "single"):
        parts.append("Data type of sine-cosine lookup table = single")
    elif _same(_v, "double"):
        parts.append("Data type of sine-cosine lookup table = double")
    elif _same(_v, "fixed point"):
        parts.append("Data type of sine-cosine lookup table = fixed point")
    else:
        parts.append("Data type of sine-cosine lookup table = " + _one(_v))
    # Speed unit：选择量，按文档取值分支
    _v = _get(values, "Speed unit")
    if _v is None:
        parts.append("Unit of speed output = Degrees/Sec")
    elif _same(_v, "Degrees/Sec"):
        parts.append("Unit of speed output = Degrees/Sec")
    elif _same(_v, "Radians/Sec"):
        parts.append("Unit of speed output = Radians/Sec")
    elif _same(_v, "RPM"):
        parts.append("Unit of speed output = RPM")
    elif _same(_v, "Per-unit"):
        parts.append("Unit of speed output = Per-unit")
    else:
        parts.append("Unit of speed output = " + _one(_v))
    # Speed data type：选择量，按文档取值分支
    _v = _get(values, "Speed data type")
    if _v is None:
        parts.append("Data type of angular speed output = single")
    elif _same(_v, "single"):
        parts.append("Data type of angular speed output = single")
    elif _same(_v, "double"):
        parts.append("Data type of angular speed output = double")
    elif _same(_v, "fixed point"):
        parts.append("Data type of angular speed output = fixed point")
    else:
        parts.append("Data type of angular speed output = " + _one(_v))
    # Base speed (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base speed (RPM)")
    if _v in (None, ''):
        parts.append("Base speed of the motor = (RPM) 2000")
    else:
        parts.append("Base speed of the motor = " + _one(_v))

