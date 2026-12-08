# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Transmission/Transmission Systems/Dual_Clutch_Transmission.md
"""块描述：Dual Clutch Transmission（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Dual Clutch Transmission"
TITLE = "Dual Clutch Transmission"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Transmission/Transmission Systems/Dual_Clutch_Transmission.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Dual clutch transmission that applies torque to the drive shaft"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Dual Clutch Transmission block implements a dual clutch transmission (DCT). In a DCT, two clutches apply mechanical torque to the drive shaft. Odd gears engage one clutch, while even gears engage the secondary clutch."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Gear", "unknown", "Gear number to engage scalar"),
    ("CltchACmd", "unknown", "Command for odd-numbered gears scalar"),
    ("CltchBCmd", "unknown", "Command for even-numbered gears scalar"),
    ("EngTrq", "unknown", "Applied torque scalar"),
    ("DiffTrq", "unknown", "Applied torque scalar"),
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
    ("Control mode", "Control mode", "Specify control mode", "choice", "External control"),
    ("Efficiency factors", "Efficiency factors", "Specify efficiency calculation", "choice", "Gear only"),
    ("Input shaft inertia, Jin", "Input shaft inertia, Jin", "Inertia", "value", "0.1"),
    ("Input shaft damping, bin", "Input shaft damping, bin", "Damping", "value", "0.001"),
    ("Initial input velocity, omegain_o", "Initial input velocity, omegain_o", "Angular velocity", "value", "0"),
    ("Efficiency torque breakpoints, Trq_bpts", "Efficiency torque breakpoints, Trq_bpts", "Breakpoints", "value", "[25 50 75 100 150 200 250]"),
    ("Efficiency speed breakpoints, omega_bpts", "Efficiency speed breakpoints, omega_bpts", "Breakpoints", "value", "[52.4 78.5 105 131 157 183 209 262 314 419 524]"),
    ("Efficiency temperature breakpoints, Temp_bpts", "Efficiency temperature breakpoints, Temp_bpts", "Breakpoints", "value", "[313 358]"),
    ("Gear number vector, G", "Gear number vector, G", "Specify number of transmission speeds", "value", "[-1, 0, 1, 2, 3, 4, 5, 6, 7, 8]"),
    ("Gear ratio vector, N", "Gear ratio vector, N", "Ratio of input speed to output speed", "value", "[-4.70, 4.70, 4.700, 3.130,2.100, 1.670,1.290, 1.000,0.840, 0.670]"),
    ("Transmission inertia vector, Jout", "Transmission inertia vector, Jout", "Gear rotational inertia", "value", "[0.08 0.08 0.08 0.04 0.02 0.01 0.01 0.01 0.01 0.01]"),
    ("Damping vector, bout", "Damping vector, bout", "Gear viscous damping coefficient", "value", "[.003.001.003.0025.002.001.001.001.001.001]"),
    ("Efficiency vector, eta", "Efficiency vector, eta", "Gear efficiency", "value", "[0.930, 0.930, 0.930, 0.940,0.947, 0.948,0.946, 0.943,0.940, 0.935]"),
    ("Efficiency lookup table, eta_tbl", "Efficiency lookup table, eta_tbl", "Gear efficiency array", "value", None),
    ("Initial output velocity, omegaout_o", "Initial output velocity, omegaout_o", "Transmission", "value", "0"),
    ("Initial gear, G_o", "Initial gear, G_o", "Engaged gear", "value", "0"),
    ("Clutch pressure time constant, tauc", "Clutch pressure time constant, tauc", "Time", "value", ".02"),
    ("Synchronization time, ts", "Synchronization time, ts", "Time", "value", ".2"),
    ("Clutch time, tc", "Clutch time, tc", "Time", "value", ".5"),
    ("Effective clutch radius, R", "Effective clutch radius, R", "Radius", "value", ".25"),
    ("Clutch force gain, K_c", "Clutch force gain, K_c", "Force", "value", "5e4"),
    ("Clutch static friction coefficient, mus", "Clutch static friction coefficient, mus", "Coefficient", "value", "0.3"),
    ("Clutch kinematic friction coefficient, muk", "Clutch kinematic friction coefficient, muk", "Coefficient", "value", "0.25"),
    ("Start simulation with clutch locked", "Start simulation with clutch locked", "Select to initially lock clutch", "toggle", "off"),
    ("Start simulation with synchronizer locked", "Start simulation with synchronizer locked", "Select to initially lock synchronizer", "toggle", "off"),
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
    # Control mode：选择量，按文档取值分支
    _v = _get(values, "Control mode")
    if _v is None:
        parts.append("Specify control mode = External control")
    elif _same(_v, "External control"):
        parts.append("Specify control mode = External control")
    elif _same(_v, "Ideal integrated controller"):
        parts.append("Specify control mode = Ideal integrated controller")
    else:
        parts.append("Specify control mode = " + _one(_v))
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
    # Input shaft inertia, Jin：要填值或数据，取实例值或占位符
    _v = _get(values, "Input shaft inertia, Jin")
    if _v in (None, ''):
        parts.append("Inertia = 0.1")
    else:
        parts.append("Inertia = " + _one(_v))
    # Input shaft damping, bin：要填值或数据，取实例值或占位符
    _v = _get(values, "Input shaft damping, bin")
    if _v in (None, ''):
        parts.append("Damping = 0.001")
    else:
        parts.append("Damping = " + _one(_v))
    # Initial input velocity, omegain_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial input velocity, omegain_o")
    if _v in (None, ''):
        parts.append("Angular velocity = 0")
    else:
        parts.append("Angular velocity = " + _one(_v))
    # Efficiency torque breakpoints, Trq_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency torque breakpoints, Trq_bpts")
    if _v in (None, ''):
        parts.append("Breakpoints = [25 50 75 100 150 200 250]")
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
    # Gear number vector, G：要填值或数据，取实例值或占位符
    _v = _get(values, "Gear number vector, G")
    if _v in (None, ''):
        parts.append("Specify number of transmission speeds = [-1, 0, 1, 2, 3, 4, 5, 6, 7, 8]")
    else:
        parts.append("Specify number of transmission speeds = " + _one(_v))
    # Gear ratio vector, N：要填值或数据，取实例值或占位符
    _v = _get(values, "Gear ratio vector, N")
    if _v in (None, ''):
        parts.append("Ratio of input speed to output speed = [-4.70, 4.70, 4.700, 3.130,2.100, 1.670,1.290, 1.000,0.840, 0.670]")
    else:
        parts.append("Ratio of input speed to output speed = " + _one(_v))
    # Transmission inertia vector, Jout：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission inertia vector, Jout")
    if _v in (None, ''):
        parts.append("Gear rotational inertia = [0.08 0.08 0.08 0.04 0.02 0.01 0.01 0.01 0.01 0.01]")
    else:
        parts.append("Gear rotational inertia = " + _one(_v))
    # Damping vector, bout：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping vector, bout")
    if _v in (None, ''):
        parts.append("Gear viscous damping coefficient = [.003.001.003.0025.002.001.001.001.001.001]")
    else:
        parts.append("Gear viscous damping coefficient = " + _one(_v))
    # Efficiency vector, eta：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency vector, eta")
    if _v in (None, ''):
        parts.append("Gear efficiency = [0.930, 0.930, 0.930, 0.940,0.947, 0.948,0.946, 0.943,0.940, 0.935]")
    else:
        parts.append("Gear efficiency = " + _one(_v))
    # Efficiency lookup table, eta_tbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency lookup table, eta_tbl")
    if _v not in (None, ''):
        parts.append("Gear efficiency array = " + _one(_v))
    # Initial output velocity, omegaout_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial output velocity, omegaout_o")
    if _v in (None, ''):
        parts.append("Transmission = 0")
    else:
        parts.append("Transmission = " + _one(_v))
    # Initial gear, G_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial gear, G_o")
    if _v in (None, ''):
        parts.append("Engaged gear = 0")
    else:
        parts.append("Engaged gear = " + _one(_v))
    # Clutch pressure time constant, tauc：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch pressure time constant, tauc")
    if _v in (None, ''):
        parts.append("Time = .02")
    else:
        parts.append("Time = " + _one(_v))
    # Synchronization time, ts：要填值或数据，取实例值或占位符
    _v = _get(values, "Synchronization time, ts")
    if _v in (None, ''):
        parts.append("Time = .2")
    else:
        parts.append("Time = " + _one(_v))
    # Clutch time, tc：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch time, tc")
    if _v in (None, ''):
        parts.append("Time = .5")
    else:
        parts.append("Time = " + _one(_v))
    # Effective clutch radius, R：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective clutch radius, R")
    if _v in (None, ''):
        parts.append("Radius = .25")
    else:
        parts.append("Radius = " + _one(_v))
    # Clutch force gain, K_c：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch force gain, K_c")
    if _v in (None, ''):
        parts.append("Force = 5e4")
    else:
        parts.append("Force = " + _one(_v))
    # Clutch static friction coefficient, mus：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch static friction coefficient, mus")
    if _v in (None, ''):
        parts.append("Coefficient = 0.3")
    else:
        parts.append("Coefficient = " + _one(_v))
    # Clutch kinematic friction coefficient, muk：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch kinematic friction coefficient, muk")
    if _v in (None, ''):
        parts.append("Coefficient = 0.25")
    else:
        parts.append("Coefficient = " + _one(_v))
    # Start simulation with clutch locked：开关量，if/else 分支
    _v = _get(values, "Start simulation with clutch locked")
    if _v is None:
        parts.append("Select to initially lock clutch = off")
    elif _on(_v):
        parts.append("Select to initially lock clutch = on")
    else:
        parts.append("Select to initially lock clutch = off")
    # Start simulation with synchronizer locked：开关量，if/else 分支
    _v = _get(values, "Start simulation with synchronizer locked")
    if _v is None:
        parts.append("Select to initially lock synchronizer = off")
    elif _on(_v):
        parts.append("Select to initially lock synchronizer = on")
    else:
        parts.append("Select to initially lock synchronizer = off")

