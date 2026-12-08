# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Transmission/Transmission Systems/Ideal_Fixed_Gear_Transmission.md
"""块描述：Ideal Fixed Gear Transmission（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Ideal Fixed Gear Transmission"
TITLE = "Ideal Fixed Gear Transmission"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Transmission/Transmission Systems/Ideal_Fixed_Gear_Transmission.md",
    "Vehicle Dynamics Blockset/Powertrain/Transmission/Ideal_Fixed_Gear_Transmission.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Ideal fixed gear transmission without clutch or synchronization"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Ideal Fixed Gear Transmission implements an idealized fixed-gear transmission without a clutch or synchronization."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Gear", "unknown", "Gear number to engage scalar"),
    ("EngTrq", "unknown", "Applied input torque scalar"),
    ("DiffTrq", "unknown", "Applied load torque scalar"),
    ("Temp", "unknown", "Oil temperature scalar"),
    ("Info", "output", "Bus signal bus"),
    ("EngSpd", "output", "Angular speed scalar"),
    ("DiffSpd", "output", "Angular speed scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Efficiency factors", "Efficiency factors", "Specify efficiency calculation", "choice", "Gear only"),
    ("Gear property interpolation method", "Gear property interpolation method", "Interpolation", "choice", "Nearest"),
    ("Gear number vector, G", "Gear number vector, G", "Specify number of transmission speeds", "value", "[-1,0,1,2,3,4,5]"),
    ("Efficiency torque breakpoints, Trq_bpts", "Efficiency torque breakpoints, Trq_bpts", "Breakpoints", "value", "[25,50,75,100,150,200,250]"),
    ("Efficiency speed breakpoints, omega_bpts", "Efficiency speed breakpoints, omega_bpts", "Breakpoints", "value", "[52.4 78.5 105 131 157 183 209 262 314 419 524]"),
    ("Efficiency temperature breakpoints, Temp_bpts", "Efficiency temperature breakpoints, Temp_bpts", "Breakpoints", "value", "[313 358]"),
    ("Gear ratio vector, N", "Gear ratio vector, N", "Ratio of input speed to output speed", "value", "[-4.47,4.47,4.47,2.47,1.47,1,0.8]"),
    ("Inertia vector, Jout", "Inertia vector, Jout", "Gear rotational inertia", "value", "[0.128 0.01 0.128 0.1 0.062 0.028 0.01]"),
    ("Damping vector, bout", "Damping vector, bout", "Gear viscous damping coefficient", "value", "[.003.001.003.0025.002.001.001]"),
    ("Efficiency vector, eta", "Efficiency vector, eta", "Gear efficiency", "value", "[0.9,0.9,0.9,0.9,0.9,0.95,0.95]"),
    ("Efficiency lookup table, eta_tbl", "Efficiency lookup table, eta_tbl", "Gear efficiency array", "value", None),
    ("Initial gear number, G_o", "Initial gear number, G_o", "Gear", "value", "0"),
    ("Initial output velocity, omega_o", "Initial output velocity, omega_o", "Output speed", "value", "0"),
    ("Initial neutral input velocity, omegainN_o", "Initial neutral input velocity, omegainN_o", "Neutral gear input speed", "value", "0"),
    ("Shift time constant, tau_s", "Shift time constant, tau_s", "Time", "value", ".01"),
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
    # Efficiency factors：选择量，按文档取值分支
    _v = _get(values, "Efficiency factors")
    if _v is None:
        parts.append("Specify efficiency calculation = Gear only")
    elif _same(_v, "Gear only"):
        parts.append("Specify efficiency calculation = Gear only")
    elif _same(_v, "Gear, input torque, input speed, and temperature"):
        parts.append("Specify efficiency calculation = Gear, input torque, input speed, and temperature")
    else:
        parts.append("Specify efficiency calculation = " + _one(_v))
    # Gear property interpolation method：选择量，按文档取值分支
    _v = _get(values, "Gear property interpolation method")
    if _v is None:
        parts.append("Interpolation = Nearest")
    elif _same(_v, "Nearest"):
        parts.append("Interpolation = Nearest")
    elif _same(_v, "Linear"):
        parts.append("Interpolation = Linear")
    elif _same(_v, "Flat"):
        parts.append("Interpolation = Flat")
    elif _same(_v, "Cubic spline"):
        parts.append("Interpolation = Cubic spline")
    else:
        parts.append("Interpolation = " + _one(_v))
    # Gear number vector, G：要填值或数据，取实例值或占位符
    _v = _get(values, "Gear number vector, G")
    if _v in (None, ''):
        parts.append("Specify number of transmission speeds = [-1,0,1,2,3,4,5]")
    else:
        parts.append("Specify number of transmission speeds = " + _one(_v))
    # Efficiency torque breakpoints, Trq_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency torque breakpoints, Trq_bpts")
    if _v in (None, ''):
        parts.append("Breakpoints = [25,50,75,100,150,200,250]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Efficiency speed breakpoints, omega_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency speed breakpoints, omega_bpts")
    if _v in (None, ''):
        parts.append("Breakpoints = [52.4 78.5 105 131 157 183 209 262 314 419 524]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Efficiency temperature breakpoints, Temp_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency temperature breakpoints, Temp_bpts")
    if _v in (None, ''):
        parts.append("Breakpoints = [313 358]")
    else:
        parts.append("Breakpoints = " + _one(_v))
    # Gear ratio vector, N：要填值或数据，取实例值或占位符
    _v = _get(values, "Gear ratio vector, N")
    if _v in (None, ''):
        parts.append("Ratio of input speed to output speed = [-4.47,4.47,4.47,2.47,1.47,1,0.8]")
    else:
        parts.append("Ratio of input speed to output speed = " + _one(_v))
    # Inertia vector, Jout：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia vector, Jout")
    if _v in (None, ''):
        parts.append("Gear rotational inertia = [0.128 0.01 0.128 0.1 0.062 0.028 0.01]")
    else:
        parts.append("Gear rotational inertia = " + _one(_v))
    # Damping vector, bout：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping vector, bout")
    if _v in (None, ''):
        parts.append("Gear viscous damping coefficient = [.003.001.003.0025.002.001.001]")
    else:
        parts.append("Gear viscous damping coefficient = " + _one(_v))
    # Efficiency vector, eta：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency vector, eta")
    if _v in (None, ''):
        parts.append("Gear efficiency = [0.9,0.9,0.9,0.9,0.9,0.95,0.95]")
    else:
        parts.append("Gear efficiency = " + _one(_v))
    # Efficiency lookup table, eta_tbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency lookup table, eta_tbl")
    if _v not in (None, ''):
        parts.append("Gear efficiency array = " + _one(_v))
    # Initial gear number, G_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial gear number, G_o")
    if _v in (None, ''):
        parts.append("Gear = 0")
    else:
        parts.append("Gear = " + _one(_v))
    # Initial output velocity, omega_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial output velocity, omega_o")
    if _v in (None, ''):
        parts.append("Output speed = 0")
    else:
        parts.append("Output speed = " + _one(_v))
    # Initial neutral input velocity, omegainN_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial neutral input velocity, omegainN_o")
    if _v in (None, ''):
        parts.append("Neutral gear input speed = 0")
    else:
        parts.append("Neutral gear input speed = " + _one(_v))
    # Shift time constant, tau_s：要填值或数据，取实例值或占位符
    _v = _get(values, "Shift time constant, tau_s")
    if _v in (None, ''):
        parts.append("Time = .01")
    else:
        parts.append("Time = " + _one(_v))

