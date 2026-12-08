# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/Induction Machine Control/Induction_Machine_Direct_Torque_Control_with_Space_Vector_Modul.md
"""块描述：Induction Machine Direct Torque Control with Space Vector Modulator（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Induction Machine Direct Torque Control with Space Vector Modulator"
TITLE = "Induction Machine Direct Torque Control with Space Vector Modulator"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/Induction Machine Control/Induction_Machine_Direct_Torque_Control_with_Space_Vector_Modul.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Induction machine DTC structure with SVM"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Induction Machine Direct Torque Control with Space Vector Modulator implements an induction machine direct torque control structure (DTC) with space vector modulator (SVM)."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("FluxRef", "input", "Flux scalar"),
    ("TqRef", "input", "Torque scalar"),
    ("vabc", "input", "Voltage vector"),
    ("iabc", "input", "Current vector"),
    ("Vdc", "input", "DC-link voltage signal scalar"),
    ("Reset", "input", "Controller reset scalar"),
    ("G", "output", "Gate pulses vector | 0 or 1"),
    ("ModWave", "output", "Modulation wave vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Stator resistance (Ohm)", "Stator resistance (Ohm)", "Resistance", "value", "0.25"),
    ("Number of pole pairs", "Number of pole pairs", "Pole number", "value", "1"),
    ("Inverter dc-link voltage threshold (V)", "Inverter dc-link voltage threshold (V)", "Voltage", "value", "300"),
    ("Fundamental sample time (s)", "Fundamental sample time (s)", "SVM sample time", "value", "5e-6"),
    ("Control sample time (s)", "Control sample time (s)", "PI sample time", "value", "5e-5"),
    ("Switching frequency (Hz)", "Switching frequency (Hz)", "Switching rate", "value", "1000"),
    ("Flux controller proportional gain", "Flux controller proportional gain", "Flux", "value", "PI proportional gain 150"),
    ("Flux controller integral gain", "Flux controller integral gain", "Flux", "value", "PI integral gain 3000"),
    ("Flux controller anti-windup gain", "Flux controller anti-windup gain", "Flux", "value", "PI anti-windup gain 1"),
    ("Torque controller proportional gain", "Torque controller proportional gain", "Torque", "value", "PI proportional gain 1"),
    ("Torque controller integral gain", "Torque controller integral gain", "Torque", "value", "PI integral gain 50"),
    ("Torque controller anti-windup gain", "Torque controller anti-windup gain", "Torque", "value", "PI anti-windup gain 1"),
    ("Axis prioritization", "Axis prioritization", "Axis prioritization for voltage limiter", "choice", "Q-axis"),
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
    # Stator resistance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator resistance (Ohm)")
    if _v in (None, ''):
        parts.append("Resistance = 0.25")
    else:
        parts.append("Resistance = " + _one(_v))
    # Number of pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("Pole number = 1")
    else:
        parts.append("Pole number = " + _one(_v))
    # Inverter dc-link voltage threshold (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Inverter dc-link voltage threshold (V)")
    if _v in (None, ''):
        parts.append("Voltage = 300")
    else:
        parts.append("Voltage = " + _one(_v))
    # Fundamental sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Fundamental sample time (s)")
    if _v in (None, ''):
        parts.append("SVM sample time = 5e-6")
    else:
        parts.append("SVM sample time = " + _one(_v))
    # Control sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Control sample time (s)")
    if _v in (None, ''):
        parts.append("PI sample time = 5e-5")
    else:
        parts.append("PI sample time = " + _one(_v))
    # Switching frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Switching frequency (Hz)")
    if _v in (None, ''):
        parts.append("Switching rate = 1000")
    else:
        parts.append("Switching rate = " + _one(_v))
    # Flux controller proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Flux controller proportional gain")
    if _v in (None, ''):
        parts.append("Flux = PI proportional gain 150")
    else:
        parts.append("Flux = " + _one(_v))
    # Flux controller integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Flux controller integral gain")
    if _v in (None, ''):
        parts.append("Flux = PI integral gain 3000")
    else:
        parts.append("Flux = " + _one(_v))
    # Flux controller anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Flux controller anti-windup gain")
    if _v in (None, ''):
        parts.append("Flux = PI anti-windup gain 1")
    else:
        parts.append("Flux = " + _one(_v))
    # Torque controller proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque controller proportional gain")
    if _v in (None, ''):
        parts.append("Torque = PI proportional gain 1")
    else:
        parts.append("Torque = " + _one(_v))
    # Torque controller integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque controller integral gain")
    if _v in (None, ''):
        parts.append("Torque = PI integral gain 50")
    else:
        parts.append("Torque = " + _one(_v))
    # Torque controller anti-windup gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque controller anti-windup gain")
    if _v in (None, ''):
        parts.append("Torque = PI anti-windup gain 1")
    else:
        parts.append("Torque = " + _one(_v))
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

