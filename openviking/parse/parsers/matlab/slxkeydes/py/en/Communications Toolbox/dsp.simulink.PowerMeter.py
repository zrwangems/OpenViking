# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox/Utility Blocks/Power_Meter.md
"""块描述：dsp.simulink.PowerMeter（Communications Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.PowerMeter"
TITLE = "Power Meter"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox/Utility Blocks/Power_Meter.md",
    "DSP System Toolbox/Statistics/Power_Meter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Measure power and the CCDF of the power of voltage signal in Simulink"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Power Meter block computes the power measurements of a voltage signal. When you select the Compute CCDF parameter, the block also calculates the complementary cumulative distribution function (CCDF) of the power of a voltage signal.…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal vector | matrix"),
    ("Rst", "input", "Reset port scalar"),
    ("Avg", "output", "Average power scalar | vector | matrix"),
    ("Peak", "output", "Peak power scalar | vector | matrix"),
    ("PAPR", "output", "Peak-to-average power ratio scalar | vector | matrix"),
    ("RelPwr", "output", "Relative power N -by- M matrix"),
    ("Prob", "output", "Probability in percentage N -by- M matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Measurement", "Measurement", "Desired power measurement", "choice", "Average power"),
    ("Reference load (ohms)", "Reference load (ohms)", "Reference load in ohms", "value", "1"),
    ("Output power units", "Output power units", "Units of measured power values", "choice", "dBm"),
    ("Compute CCDF", "Compute CCDF", "Enable CCDF computations", "toggle", "off"),
    ("Window length", "Window length", "Window length", "value", "256"),
    ("Overlap length", "Overlap length", "Overlap length between windows", "value", "255"),
    ("Allow arbitrary frame length for fixed-size input signals", "Allow arbitrary frame length for fixed-size input signals", "Allow arbitrary frame length for fixed-size input signals", "toggle", "off"),
    ("Power range (dB)", "Power range (dB)", "Power range in dB", "value", "50"),
    ("Power resolution (dB)", "Power resolution (dB)", "Power", "value", "Resolution in dB 0.1"),
    ("CCDF output", "CCDF output", "CCDF output Relative power", "value", "(dB above average power)"),
    ("Specify probability (%) for relative power output", "Specify probability (%) for relative power output", "Specify probability for relative power output", "value", "[ 10; 1; 0.1; 0.01; 0.001; 0.0001 ]"),
    ("Specify relative power (dB) for probability output", "Specify relative power (dB) for probability output", "Specify relative power for probability output", "value", "[ 0; 3; 6; 9; 12 ]"),
    ("Reset port", "Reset port", "Enable reset port", "toggle", "off"),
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
    # Measurement：选择量，按文档取值分支
    _v = _get(values, "Measurement")
    if _v is None:
        parts.append("Desired power measurement = Average power")
    elif _same(_v, "Average power"):
        parts.append("Desired power measurement = Average power")
    elif _same(_v, "Peak power"):
        parts.append("Desired power measurement = Peak power")
    elif _same(_v, "Peak-to-average power ratio"):
        parts.append("Desired power measurement = Peak-to-average power ratio")
    elif _same(_v, "All"):
        parts.append("Desired power measurement = All")
    else:
        parts.append("Desired power measurement = " + _one(_v))
    # Reference load (ohms)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference load (ohms)")
    if _v in (None, ''):
        parts.append("Reference load in ohms = 1")
    else:
        parts.append("Reference load in ohms = " + _one(_v))
    # Output power units：选择量，按文档取值分支
    _v = _get(values, "Output power units")
    if _v is None:
        parts.append("Units of measured power values = dBm")
    elif _same(_v, "dBm"):
        parts.append("Units of measured power values = dBm")
    elif _same(_v, "dBW"):
        parts.append("Units of measured power values = dBW")
    elif _same(_v, "Watts"):
        parts.append("Units of measured power values = Watts")
    else:
        parts.append("Units of measured power values = " + _one(_v))
    # Compute CCDF：开关量，if/else 分支
    _v = _get(values, "Compute CCDF")
    if _v is None:
        parts.append("Enable CCDF computations = off")
    elif _on(_v):
        parts.append("Enable CCDF computations = on")
    else:
        parts.append("Enable CCDF computations = off")
    # Window length：要填值或数据，取实例值或占位符
    _v = _get(values, "Window length")
    if _v in (None, ''):
        parts.append("Window length = 256")
    else:
        parts.append("Window length = " + _one(_v))
    # Overlap length：要填值或数据，取实例值或占位符
    _v = _get(values, "Overlap length")
    if _v in (None, ''):
        parts.append("Overlap length between windows = 255")
    else:
        parts.append("Overlap length between windows = " + _one(_v))
    # Allow arbitrary frame length for fixed-size input signals：开关量，if/else 分支
    _v = _get(values, "Allow arbitrary frame length for fixed-size input signals")
    if _v is None:
        parts.append("Allow arbitrary frame length for fixed-size input signals = off")
    elif _on(_v):
        parts.append("Allow arbitrary frame length for fixed-size input signals = on")
    else:
        parts.append("Allow arbitrary frame length for fixed-size input signals = off")
    # Power range (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Power range (dB)")
    if _v in (None, ''):
        parts.append("Power range in dB = 50")
    else:
        parts.append("Power range in dB = " + _one(_v))
    # Power resolution (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Power resolution (dB)")
    if _v in (None, ''):
        parts.append("Power = Resolution in dB 0.1")
    else:
        parts.append("Power = " + _one(_v))
    # CCDF output：要填值或数据，取实例值或占位符
    _v = _get(values, "CCDF output")
    if _v in (None, ''):
        parts.append("CCDF output Relative power = (dB above average power)")
    else:
        parts.append("CCDF output Relative power = " + _one(_v))
    # Specify probability (%) for relative power output：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify probability (%) for relative power output")
    if _v in (None, ''):
        parts.append("Specify probability for relative power output = [ 10; 1; 0.1; 0.01; 0.001; 0.0001 ]")
    else:
        parts.append("Specify probability for relative power output = " + _one(_v))
    # Specify relative power (dB) for probability output：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify relative power (dB) for probability output")
    if _v in (None, ''):
        parts.append("Specify relative power for probability output = [ 0; 3; 6; 9; 12 ]")
    else:
        parts.append("Specify relative power for probability output = " + _one(_v))
    # Reset port：开关量，if/else 分支
    _v = _get(values, "Reset port")
    if _v is None:
        parts.append("Enable reset port = off")
    elif _on(_v):
        parts.append("Enable reset port = on")
    else:
        parts.append("Enable reset port = off")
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

