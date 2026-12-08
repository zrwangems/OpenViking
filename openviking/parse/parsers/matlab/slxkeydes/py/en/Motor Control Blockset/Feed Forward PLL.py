# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset/Signal Management/PLL_with_Feed_Forward.md
"""块描述：Feed Forward PLL（Motor Control Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Feed Forward PLL"
TITLE = "PLL with Feed Forward"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset/Signal Management/PLL_with_Feed_Forward.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute position and angular frequency from orthogonal sinusoidal signals"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The PLL with Feed Forward block computes angular position (θ) or its sine and cosine equivalents (sin θ, cos θ) and the angular frequency (ω) from two orthogonal sinusoidal signals."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("α", "input", "α -axis signal scalar"),
    ("β", "input", "β -axis signal scalar"),
    ("Rst", "input", "External reset pulse scalar"),
    ("ParameterBus", "input", "Computed parameters for PLL with Feed Forward bus"),
    ("θ", "output", "Angular position scalar"),
    ("Sin θ", "output", "Sine of angular position scalar"),
    ("Cos θ", "output", "Cos of angular position scalar"),
    ("ω", "output", "Angular frequency scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Enable input normalization", "Enable input normalization", "Enable block to normalize inputs", "toggle", "on"),
    ("Use input port for computed parameters (run-time motor swap)", "Use input port for computed parameters (run-time motor swap)", "Option to enable input port to accept computed parameters", "toggle", "off"),
    ("Position output", "Position output", "Type of position output", "choice", "Angular position"),
    ("Discrete step size (s)", "Discrete step size (s)", "Sample time after which block executes again", "value", "50e-6"),
    ("Frequency ratio", "Frequency ratio", "Ratio of frequencies of output and input signals", "value", "1"),
    ("Maximum application frequency (Hz)", "Maximum application frequency (Hz)", "Maximum applicable input frequency", "value", "7500"),
    ("Cutoff frequency for output filter (Hz)", "Cutoff frequency for output filter (Hz)", "Cutoff frequency of lowpass filter", "value", "15"),
    ("Number of data points for lookup table", "Number of data points for lookup table", "Size of lookup table array", "value", "1024"),
    ("Proportional (P)", "Proportional (P)", "Proportional controller gain", "value", "942.4778"),
    ("Integral (I)", "Integral (I)", "Integral controller gain", "value", "222066.099"),
    ("Position unit", "Position unit", "Unit of position output", "choice", "Degrees"),
    ("Position data type", "Position data type", "Data type of position output", "choice", "single"),
    ("Frequency unit", "Frequency unit", "Unit of angular frequency output", "choice", "Degrees/sec"),
    ("Frequency data type", "Frequency data type", "Data type of angular frequency output", "choice", "single"),
    ("Table data type", "Table data type", "Data type of sine-cosine lookup table", "choice", "single"),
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
    # Enable input normalization：开关量，if/else 分支
    _v = _get(values, "Enable input normalization")
    if _v is None:
        parts.append("Enable block to normalize inputs = on")
    elif _on(_v):
        parts.append("Enable block to normalize inputs = on")
    else:
        parts.append("Enable block to normalize inputs = off")
    # Use input port for computed parameters (run-time motor swap)：开关量，if/else 分支
    _v = _get(values, "Use input port for computed parameters (run-time motor swap)")
    if _v is None:
        parts.append("Option to enable input port to accept computed parameters = off")
    elif _on(_v):
        parts.append("Option to enable input port to accept computed parameters = on")
    else:
        parts.append("Option to enable input port to accept computed parameters = off")
    # Position output：选择量，按文档取值分支
    _v = _get(values, "Position output")
    if _v is None:
        parts.append("Type of position output = Angular position")
    elif _same(_v, "Angular position"):
        parts.append("Type of position output = Angular position")
    elif _same(_v, "Sine and Cosine Position"):
        parts.append("Type of position output = Sine and Cosine Position")
    else:
        parts.append("Type of position output = " + _one(_v))
    # Discrete step size (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("Sample time after which block executes again = 50e-6")
    else:
        parts.append("Sample time after which block executes again = " + _one(_v))
    # Frequency ratio：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency ratio")
    if _v in (None, ''):
        parts.append("Ratio of frequencies of output and input signals = 1")
    else:
        parts.append("Ratio of frequencies of output and input signals = " + _one(_v))
    # Maximum application frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum application frequency (Hz)")
    if _v in (None, ''):
        parts.append("Maximum applicable input frequency = 7500")
    else:
        parts.append("Maximum applicable input frequency = " + _one(_v))
    # Cutoff frequency for output filter (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Cutoff frequency for output filter (Hz)")
    if _v in (None, ''):
        parts.append("Cutoff frequency of lowpass filter = 15")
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
    # Position unit：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("Unit of position output = Degrees")
    elif _same(_v, "Degrees"):
        parts.append("Unit of position output = Degrees")
    elif _same(_v, "Radians"):
        parts.append("Unit of position output = Radians")
    elif _same(_v, "Per-unit"):
        parts.append("Unit of position output = Per-unit")
    else:
        parts.append("Unit of position output = " + _one(_v))
    # Position data type：选择量，按文档取值分支
    _v = _get(values, "Position data type")
    if _v is None:
        parts.append("Data type of position output = single")
    elif _same(_v, "single"):
        parts.append("Data type of position output = single")
    elif _same(_v, "double"):
        parts.append("Data type of position output = double")
    elif _same(_v, "fixed point"):
        parts.append("Data type of position output = fixed point")
    else:
        parts.append("Data type of position output = " + _one(_v))
    # Frequency unit：选择量，按文档取值分支
    _v = _get(values, "Frequency unit")
    if _v is None:
        parts.append("Unit of angular frequency output = Degrees/sec")
    elif _same(_v, "Degrees/sec"):
        parts.append("Unit of angular frequency output = Degrees/sec")
    elif _same(_v, "Radians/sec"):
        parts.append("Unit of angular frequency output = Radians/sec")
    elif _same(_v, "Hz"):
        parts.append("Unit of angular frequency output = Hz")
    else:
        parts.append("Unit of angular frequency output = " + _one(_v))
    # Frequency data type：选择量，按文档取值分支
    _v = _get(values, "Frequency data type")
    if _v is None:
        parts.append("Data type of angular frequency output = single")
    elif _same(_v, "single"):
        parts.append("Data type of angular frequency output = single")
    elif _same(_v, "double"):
        parts.append("Data type of angular frequency output = double")
    elif _same(_v, "fixed point"):
        parts.append("Data type of angular frequency output = fixed point")
    else:
        parts.append("Data type of angular frequency output = " + _one(_v))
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

