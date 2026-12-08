# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Drivetrain/Couplings/Split_Torsional_Compliance.md
"""块描述：Split Torsional Compliance（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Split Torsional Compliance"
TITLE = "Split Torsional Compliance"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Drivetrain/Couplings/Split_Torsional_Compliance.md",
    "Vehicle Dynamics Blockset/Powertrain/Drivetrain/Couplings/Split_Torsional_Compliance.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Split torsional coupler"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Split Torsional Compliance block implements parallel spring-damper coupling between shafts."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("RSpd", "input", "Input shaft speed scalar"),
    ("C1Spd", "input", "First output shaft speed scalar"),
    ("C2Spd", "input", "Second output shaft speed scalar"),
    ("CSpd", "input", "Input speed scalar"),
    ("R1Spd", "input", "First input shaft speed scalar"),
    ("R2Spd", "input", "Second input shaft speed scalar"),
    ("R", "input", "Input shaft angular velocity and torque two-way connector port"),
    ("R1", "input", "First input shaft angular velocity and torque two-way connector port"),
    ("R2", "input", "Second input shaft angular velocity and torque two-way connector port"),
    ("Info", "output", "Bus signal bus"),
    ("RTrq", "output", "Input shaft torque scalar"),
    ("C1Trq", "output", "First output shaft torque scalar"),
    ("C2Trq", "output", "Second output shaft torque scalar"),
    ("CTrq", "output", "Output shaft torque scalar"),
    ("R1Trq", "output", "First input shaft torque scalar"),
    ("R2Trq", "output", "Second input shaft torque scalar"),
    ("C1", "output", "First output shaft angular velocity and torque two-way connector port"),
    ("C2", "output", "Second output shaft angular velocity and torque two-way connector port"),
    ("C", "output", "Output shaft angular velocity and torque two-way connector port"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Port Configuration", "Port Configuration", "Specify configuration", "choice", "Simulink"),
    ("Coupling Configuration", "Coupling Configuration", "Specify configuration", "choice", "Shaft split"),
    ("Output Info bus", "Output Info bus", "Selection", "toggle", "off"),
    ("Torsional stiffness, k1", "Torsional stiffness, k1", "Stiffness", "value", "5e4"),
    ("Torsional damping, b1", "Torsional damping, b1", "Damping", "value", "1e2"),
    ("Damping cutoff frequency, omega1_c", "Damping cutoff frequency, omega1_c", "Frequency", "value", "3000"),
    ("Torsional stiffness, k2", "Torsional stiffness, k2", "Stiffness", "value", "5e4"),
    ("Torsional damping, b2", "Torsional damping, b2", "Damping", "value", "1e2"),
    ("Damping cutoff frequency, omega2_c", "Damping cutoff frequency, omega2_c", "Frequency", "value", "3000"),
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
    # Port Configuration：选择量，按文档取值分支
    _v = _get(values, "Port Configuration")
    if _v is None:
        parts.append("Specify configuration = Simulink")
    elif _same(_v, "Simulink"):
        parts.append("Specify configuration = Simulink")
    elif _same(_v, "Two-way connection"):
        parts.append("Specify configuration = Two-way connection")
    else:
        parts.append("Specify configuration = " + _one(_v))
    # Coupling Configuration：选择量，按文档取值分支
    _v = _get(values, "Coupling Configuration")
    if _v is None:
        parts.append("Specify configuration = Shaft split")
    elif _same(_v, "Shaft split"):
        parts.append("Specify configuration = Shaft split")
    elif _same(_v, "Shaft merge"):
        parts.append("Specify configuration = Shaft merge")
    else:
        parts.append("Specify configuration = " + _one(_v))
    # Output Info bus：开关量，if/else 分支
    _v = _get(values, "Output Info bus")
    if _v is None:
        parts.append("Selection = off")
    elif _on(_v):
        parts.append("Selection = on")
    else:
        parts.append("Selection = off")
    # Torsional stiffness, k1：要填值或数据，取实例值或占位符
    _v = _get(values, "Torsional stiffness, k1")
    if _v in (None, ''):
        parts.append("Stiffness = 5e4")
    else:
        parts.append("Stiffness = " + _one(_v))
    # Torsional damping, b1：要填值或数据，取实例值或占位符
    _v = _get(values, "Torsional damping, b1")
    if _v in (None, ''):
        parts.append("Damping = 1e2")
    else:
        parts.append("Damping = " + _one(_v))
    # Damping cutoff frequency, omega1_c：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping cutoff frequency, omega1_c")
    if _v in (None, ''):
        parts.append("Frequency = 3000")
    else:
        parts.append("Frequency = " + _one(_v))
    # Torsional stiffness, k2：要填值或数据，取实例值或占位符
    _v = _get(values, "Torsional stiffness, k2")
    if _v in (None, ''):
        parts.append("Stiffness = 5e4")
    else:
        parts.append("Stiffness = " + _one(_v))
    # Torsional damping, b2：要填值或数据，取实例值或占位符
    _v = _get(values, "Torsional damping, b2")
    if _v in (None, ''):
        parts.append("Damping = 1e2")
    else:
        parts.append("Damping = " + _one(_v))
    # Damping cutoff frequency, omega2_c：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping cutoff frequency, omega2_c")
    if _v in (None, ''):
        parts.append("Frequency = 3000")
    else:
        parts.append("Frequency = " + _one(_v))

