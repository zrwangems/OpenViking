# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Mixed-Signal Blockset/Utilities/Operational_Amplifier.md
"""块描述：Operational Amplifier（Mixed-Signal Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Operational Amplifier"
TITLE = "Operational Amplifier"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/Utilities/Operational_Amplifier.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Model operational amplifier with two or more poles"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Operational Amplifier block to model an operational amplifier with two or more poles. You can create a double-pole amplifier from the important circuit parameters or a multiple-pole amplifier from a transfer function."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("InP", "input", "Positive input terminal scalar"),
    ("InN", "input", "Negative input terminal scalar"),
    ("OutP", "output", "Positive output terminal scalar"),
    ("OutN", "output", "Negative output terminal scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Operational Amplifier Circuit", "Operational Amplifier Circuit", "Type of operational amplifier circuit Double-pole", "choice", "Circuit"),
    ("Inherit sample interval from input", "Inherit sample interval from input", "Inherit sample interval from input", "toggle", "off"),
    ("Sample interval (s)", "Sample interval (s)", "Sample interval value used in", "value", "MATLAB analyses 1e-8"),
    ("Simulate using", "Simulate using", "Select simulation mode", "choice", "Code generation"),
    ("Supply rail high (V)", "Supply rail high (V)", "Maximum supply voltage", "value", "5"),
    ("Supply rail low (V)", "Supply rail low (V)", "Minimum supply voltage", "value", "-5"),
    ("Input offset voltage (V)", "Input offset voltage (V)", "Offset voltage at input terminals", "value", "0"),
    ("Open loop gain (V/V)", "Open loop gain (V/V)", "Operational amplifier gain without feedback", "value", "3e3"),
    ("Unity gain bandwidth (Hz)", "Unity gain bandwidth (Hz)", "Frequency at which operational amplifier gain equals unity", "value", "10e6"),
    ("Maximum tail current (A)", "Maximum tail current (A)", "Maximum current passing through tail", "value", "MOSFET in operational amplifier circuit 100e-6"),
    ("Slew rate (V/s)", "Slew rate (V/s)", "Rate of change of operational amplifier output voltage", "value", "10e6"),
    ("Output resistance (Ohms)", "Output resistance (Ohms)", "Resistance at output terminals", "value", "10e3"),
    ("Output Capacitance (F)", "Output Capacitance (F)", "Capacitance at output terminals", "value", "50e-12"),
    ("Transfer function poles", "Transfer function poles", "Poles in transfer function in Laplace domain", "value", "[-2.09e+04 -8.62e+07]"),
    ("Transfer function zeroes", "Transfer function zeroes", "Zeros in transfer function in Laplace domain", "value", "[-9.14e+07]"),
    ("Include Z-domain approximation", "Include Z-domain approximation", "Include z -domain approximation while plotting open loop response", "toggle", "off"),
    ("Plot open loop response", "Plot open loop response", "Plot open loop response of op-amp button", "action", None),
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
    # Operational Amplifier Circuit：选择量，按文档取值分支
    _v = _get(values, "Operational Amplifier Circuit")
    if _v is None:
        parts.append("Type of operational amplifier circuit Double-pole = Circuit")
    elif _same(_v, "Circuit"):
        parts.append("Type of operational amplifier circuit Double-pole = Circuit")
    elif _same(_v, "Multipole Circuit"):
        parts.append("Type of operational amplifier circuit Double-pole = Multipole Circuit")
    else:
        parts.append("Type of operational amplifier circuit Double-pole = " + _one(_v))
    # Inherit sample interval from input：开关量，if/else 分支
    _v = _get(values, "Inherit sample interval from input")
    if _v is None:
        parts.append("Inherit sample interval from input = off")
    elif _on(_v):
        parts.append("Inherit sample interval from input = on")
    else:
        parts.append("Inherit sample interval from input = off")
    # Sample interval (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample interval (s)")
    if _v in (None, ''):
        parts.append("Sample interval value used in = MATLAB analyses 1e-8")
    else:
        parts.append("Sample interval value used in = " + _one(_v))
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
    # Supply rail high (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Supply rail high (V)")
    if _v in (None, ''):
        parts.append("Maximum supply voltage = 5")
    else:
        parts.append("Maximum supply voltage = " + _one(_v))
    # Supply rail low (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Supply rail low (V)")
    if _v in (None, ''):
        parts.append("Minimum supply voltage = -5")
    else:
        parts.append("Minimum supply voltage = " + _one(_v))
    # Input offset voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input offset voltage (V)")
    if _v in (None, ''):
        parts.append("Offset voltage at input terminals = 0")
    else:
        parts.append("Offset voltage at input terminals = " + _one(_v))
    # Open loop gain (V/V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Open loop gain (V/V)")
    if _v in (None, ''):
        parts.append("Operational amplifier gain without feedback = 3e3")
    else:
        parts.append("Operational amplifier gain without feedback = " + _one(_v))
    # Unity gain bandwidth (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Unity gain bandwidth (Hz)")
    if _v in (None, ''):
        parts.append("Frequency at which operational amplifier gain equals unity = 10e6")
    else:
        parts.append("Frequency at which operational amplifier gain equals unity = " + _one(_v))
    # Maximum tail current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum tail current (A)")
    if _v in (None, ''):
        parts.append("Maximum current passing through tail = MOSFET in operational amplifier circuit 100e-6")
    else:
        parts.append("Maximum current passing through tail = " + _one(_v))
    # Slew rate (V/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Slew rate (V/s)")
    if _v in (None, ''):
        parts.append("Rate of change of operational amplifier output voltage = 10e6")
    else:
        parts.append("Rate of change of operational amplifier output voltage = " + _one(_v))
    # Output resistance (Ohms)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output resistance (Ohms)")
    if _v in (None, ''):
        parts.append("Resistance at output terminals = 10e3")
    else:
        parts.append("Resistance at output terminals = " + _one(_v))
    # Output Capacitance (F)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Capacitance (F)")
    if _v in (None, ''):
        parts.append("Capacitance at output terminals = 50e-12")
    else:
        parts.append("Capacitance at output terminals = " + _one(_v))
    # Transfer function poles：要填值或数据，取实例值或占位符
    _v = _get(values, "Transfer function poles")
    if _v in (None, ''):
        parts.append("Poles in transfer function in Laplace domain = [-2.09e+04 -8.62e+07]")
    else:
        parts.append("Poles in transfer function in Laplace domain = " + _one(_v))
    # Transfer function zeroes：要填值或数据，取实例值或占位符
    _v = _get(values, "Transfer function zeroes")
    if _v in (None, ''):
        parts.append("Zeros in transfer function in Laplace domain = [-9.14e+07]")
    else:
        parts.append("Zeros in transfer function in Laplace domain = " + _one(_v))
    # Include Z-domain approximation：开关量，if/else 分支
    _v = _get(values, "Include Z-domain approximation")
    if _v is None:
        parts.append("Include z -domain approximation while plotting open loop response = off")
    elif _on(_v):
        parts.append("Include z -domain approximation while plotting open loop response = on")
    else:
        parts.append("Include z -domain approximation while plotting open loop response = off")
    # Plot open loop response：按钮型，只有帮助说明
    parts.append("Plot open loop response of op-amp")

