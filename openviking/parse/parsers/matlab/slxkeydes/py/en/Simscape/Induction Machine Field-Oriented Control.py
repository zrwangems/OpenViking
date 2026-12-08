# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/Induction Machine Control/Induction_Machine_Field_Oriented_Control.md
"""块描述：Induction Machine Field-Oriented Control（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Induction Machine Field-Oriented Control"
TITLE = "Induction Machine Field-Oriented Control"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/Induction Machine Control/Induction_Machine_Field_Oriented_Control.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Per-unit discrete-time induction machine FOC"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Induction Machine Field-Oriented Controller block implements an induction machine field-oriented control (FOC) structure using the per-unit system. To decouple the torque and flux, FOC uses the rotor d-q reference frame."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("imRef", "input", "Current scalar"),
    ("wrRef", "input", "Velocity scalar"),
    ("iabc", "input", "Current vector"),
    ("wr", "input", "Velocity scalar"),
    ("Vdc", "input", "Voltage scalar"),
    ("G", "output", "Gate pulses vector | 0 or 1"),
    ("Visualization", "output", "Visualization signals vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Rated voltage, rms line-to-line (V)", "Rated voltage, rms line-to-line (V)", "Voltage 550", "value", None),
    ("Rated electrical frequency (Hz)", "Rated electrical frequency (Hz)", "Frequency 60", "value", None),
    ("Rotor resistance, referred to the stator side (pu)", "Rotor resistance, referred to the stator side (pu)", "Resistance 0.01", "value", None),
    ("Rotor leakage inductance, referred to the stator side (pu)", "Rotor leakage inductance, referred to the stator side (pu)", "Inductance 0.06", "value", None),
    ("Magnetizing inductance (pu)", "Magnetizing inductance (pu)", "Inductance 2.7", "value", None),
    ("Time constant for dq currents filters (s)", "Time constant for dq currents filters (s)", "Time constant 1e-4", "value", None),
    ("Inverter dc-link voltage threshold (V)", "Inverter dc-link voltage threshold (V)", "Voltage 500", "value", None),
    ("Fundamental sample time (s)", "Fundamental sample time (s)", "Time", "value", "5e-6"),
    ("Control sample time (s)", "Control sample time (s)", "Time", "value", "5e-5"),
    ("Magnetizing current controller proportional gain", "Magnetizing current controller proportional gain", "Gain 10", "value", None),
    ("Magnetizing current controller integral gain", "Magnetizing current controller integral gain", "Gain 1000", "value", None),
    ("Magnetizing current controller integral anti-windup gain", "Magnetizing current controller integral anti-windup gain", "Gain 1000", "value", None),
    ("Speed controller proportional gain", "Speed controller proportional gain", "Gain 10", "value", None),
    ("Speed controller integral gain", "Speed controller integral gain", "Gain 1000", "value", None),
    ("Speed controller integral anti-windup gain", "Speed controller integral anti-windup gain", "Gain 1000", "value", None),
    ("Maximum d-axis current [pu]", "Maximum d-axis current [pu]", "Current 2", "value", None),
    ("Maximum q-axis current [pu]", "Maximum q-axis current [pu]", "Current 2", "value", None),
    ("Phase-a axis alignment", "Phase-a axis alignment", "dq0 reference frame alignment", "choice", "Q-axis"),
    ("D-axis current proportional gain", "D-axis current proportional gain", "D -axis proportional gain", "value", "1"),
    ("D-axis current integral gain", "D-axis current integral gain", "D -axis integral gain", "value", "100"),
    ("D-axis current anti-windup gain", "D-axis current anti-windup gain", "D -axis anti-windup gain", "value", "1"),
    ("Q-axis current proportional gain", "Q-axis current proportional gain", "Q -axis proportional gain", "value", "1"),
    ("Q-axis current integral gain", "Q-axis current integral gain", "Q -axis integral gain", "value", "100"),
    ("Q-axis current anti-windup gain", "Q-axis current anti-windup gain", "Q -axis anti-windup gain", "value", "1"),
    ("Axis prioritization", "Axis prioritization", "Axis prioritization for voltage limiter", "choice", "Q-axis"),
    ("PWM method", "PWM method", "Pulse width modulation method", "value", None),
    ("Sampling mode", "Sampling mode", "Wave-sampling method", "choice", "Natural"),
    ("Switching frequency (Hz)", "Switching frequency (Hz)", "Switching rate", "value", "1000"),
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
    # Rated voltage, rms line-to-line (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rated voltage, rms line-to-line (V)")
    if _v not in (None, ''):
        parts.append("Voltage 550 = " + _one(_v))
    # Rated electrical frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rated electrical frequency (Hz)")
    if _v not in (None, ''):
        parts.append("Frequency 60 = " + _one(_v))
    # Rotor resistance, referred to the stator side (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotor resistance, referred to the stator side (pu)")
    if _v not in (None, ''):
        parts.append("Resistance 0.01 = " + _one(_v))
    # Rotor leakage inductance, referred to the stator side (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotor leakage inductance, referred to the stator side (pu)")
    if _v not in (None, ''):
        parts.append("Inductance 0.06 = " + _one(_v))
    # Magnetizing inductance (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetizing inductance (pu)")
    if _v not in (None, ''):
        parts.append("Inductance 2.7 = " + _one(_v))
    # Time constant for dq currents filters (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time constant for dq currents filters (s)")
    if _v not in (None, ''):
        parts.append("Time constant 1e-4 = " + _one(_v))
    # Inverter dc-link voltage threshold (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Inverter dc-link voltage threshold (V)")
    if _v not in (None, ''):
        parts.append("Voltage 500 = " + _one(_v))
    # Fundamental sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Fundamental sample time (s)")
    if _v in (None, ''):
        parts.append("Time = 5e-6")
    else:
        parts.append("Time = " + _one(_v))
    # Control sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Control sample time (s)")
    if _v in (None, ''):
        parts.append("Time = 5e-5")
    else:
        parts.append("Time = " + _one(_v))
    # Magnetizing current controller proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetizing current controller proportional gain")
    if _v not in (None, ''):
        parts.append("Gain 10 = " + _one(_v))
    # Magnetizing current controller integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetizing current controller integral gain")
    if _v not in (None, ''):
        parts.append("Gain 1000 = " + _one(_v))
    # Magnetizing current controller integral anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnetizing current controller integral anti-windup gain")
    if _v not in (None, ''):
        parts.append("Gain 1000 = " + _one(_v))
    # Speed controller proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed controller proportional gain")
    if _v not in (None, ''):
        parts.append("Gain 10 = " + _one(_v))
    # Speed controller integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed controller integral gain")
    if _v not in (None, ''):
        parts.append("Gain 1000 = " + _one(_v))
    # Speed controller integral anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed controller integral anti-windup gain")
    if _v not in (None, ''):
        parts.append("Gain 1000 = " + _one(_v))
    # Maximum d-axis current [pu]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum d-axis current [pu]")
    if _v not in (None, ''):
        parts.append("Current 2 = " + _one(_v))
    # Maximum q-axis current [pu]：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum q-axis current [pu]")
    if _v not in (None, ''):
        parts.append("Current 2 = " + _one(_v))
    # Phase-a axis alignment：选择量，按文档取值分支
    _v = _get(values, "Phase-a axis alignment")
    if _v is None:
        parts.append("dq0 reference frame alignment = Q-axis")
    elif _same(_v, "Q-axis"):
        parts.append("dq0 reference frame alignment = Q-axis")
    elif _same(_v, "D-axis"):
        parts.append("dq0 reference frame alignment = D-axis")
    else:
        parts.append("dq0 reference frame alignment = " + _one(_v))
    # D-axis current proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current proportional gain")
    if _v in (None, ''):
        parts.append("D -axis proportional gain = 1")
    else:
        parts.append("D -axis proportional gain = " + _one(_v))
    # D-axis current integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current integral gain")
    if _v in (None, ''):
        parts.append("D -axis integral gain = 100")
    else:
        parts.append("D -axis integral gain = " + _one(_v))
    # D-axis current anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis current anti-windup gain")
    if _v in (None, ''):
        parts.append("D -axis anti-windup gain = 1")
    else:
        parts.append("D -axis anti-windup gain = " + _one(_v))
    # Q-axis current proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current proportional gain")
    if _v in (None, ''):
        parts.append("Q -axis proportional gain = 1")
    else:
        parts.append("Q -axis proportional gain = " + _one(_v))
    # Q-axis current integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current integral gain")
    if _v in (None, ''):
        parts.append("Q -axis integral gain = 100")
    else:
        parts.append("Q -axis integral gain = " + _one(_v))
    # Q-axis current anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis current anti-windup gain")
    if _v in (None, ''):
        parts.append("Q -axis anti-windup gain = 1")
    else:
        parts.append("Q -axis anti-windup gain = " + _one(_v))
    # Axis prioritization：选择量，按文档取值分支
    _v = _get(values, "Axis prioritization")
    if _v is None:
        parts.append("Axis prioritization for voltage limiter = Q-axis")
    elif _same(_v, "Q-axis"):
        parts.append("Axis prioritization for voltage limiter = Q-axis")
    elif _same(_v, "D-axis"):
        parts.append("Axis prioritization for voltage limiter = D-axis")
    elif _same(_v, "D-Q equivalence"):
        parts.append("Axis prioritization for voltage limiter = D-Q equivalence")
    else:
        parts.append("Axis prioritization for voltage limiter = " + _one(_v))
    # PWM method：要填值或数据，取实例值或占位符
    _v = _get(values, "PWM method")
    if _v not in (None, ''):
        parts.append("Pulse width modulation method = " + _one(_v))
    # Sampling mode：选择量，按文档取值分支
    _v = _get(values, "Sampling mode")
    if _v is None:
        parts.append("Wave-sampling method = Natural")
    elif _same(_v, "Natural"):
        parts.append("Wave-sampling method = Natural")
    elif _same(_v, "Asymmetric"):
        parts.append("Wave-sampling method = Asymmetric")
    elif _same(_v, "Symmetric"):
        parts.append("Wave-sampling method = Symmetric")
    else:
        parts.append("Wave-sampling method = " + _one(_v))
    # Switching frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Switching frequency (Hz)")
    if _v in (None, ''):
        parts.append("Switching rate = 1000")
    else:
        parts.append("Switching rate = " + _one(_v))

