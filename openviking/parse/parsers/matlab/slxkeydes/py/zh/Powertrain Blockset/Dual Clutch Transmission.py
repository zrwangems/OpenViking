# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Transmission/Transmission Systems/Dual_Clutch_Transmission.md
"""块描述：Dual Clutch Transmission（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Dual Clutch Transmission"
TITLE = "Dual Clutch Transmission"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Transmission/Transmission Systems/Dual_Clutch_Transmission.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "向驱动轴施加扭矩的双离合变速器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Dual Clutch Transmission 模块实现双离合器变速器 (DCT)。在 DCT 中，两个离合器向驱动轴施加机械扭矩。奇数挡接合一个离合器，而偶数挡接合第二个离合器。挡位数通过一个整数向量指定，并带有对应的传动比、惯量、粘性阻尼和效率因子。离合器与同步接合速率为线性且可调。您可以提供外部离合器信号，或将模块配置为生成理想化的内部离合器信号。该模块以最少参数化或计算成本实现变速器模型。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Gear", "", "要啮合的挡位编号 scalar"),
    ("CltchACmd", "", "奇数挡命令 scalar"),
    ("CltchBCmd", "", "偶数挡命令 scalar"),
    ("EngTrq", "", "施加的扭矩 scalar"),
    ("DiffTrq", "", "施加的扭矩 scalar"),
    ("Temp", "", "油温 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("EngSpd", "output", "角速度 scalar"),
    ("DiffSpd", "output", "角速度 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Control mode", "Control mode", "指定控制模式", "choice", "External control"),
    ("Efficiency factors", "Efficiency factors", "指定效率计算", "choice", "Gear only"),
    ("Input shaft inertia, Jin", "Input shaft inertia, Jin", "惯性", "value", "0.1"),
    ("Input shaft damping, bin", "Input shaft damping, bin", "阻尼", "value", "0.001"),
    ("Initial input velocity, omegain_o", "Initial input velocity, omegain_o", "角速度", "value", "0"),
    ("Efficiency torque breakpoints, Trq_bpts", "Efficiency torque breakpoints, Trq_bpts", "断点", "value", "[25 50 75 100 150 200 250]"),
    ("Efficiency speed breakpoints, omega_bpts", "Efficiency speed breakpoints, omega_bpts", "断点", "value", "[52.4 78.5 105 131 157 183 209 262 314 419 524]"),
    ("Efficiency temperature breakpoints, Temp_bpts", "Efficiency temperature breakpoints, Temp_bpts", "断点", "value", "[313 358]"),
    ("Gear number vector, G", "Gear number vector, G", "指定变速器挡位数", "value", "[-1, 0, 1, 2, 3, 4, 5, 6, 7, 8]"),
    ("Gear ratio vector, N", "Gear ratio vector, N", "输入速度与输出速度之比", "value", "[-4.70, 4.70, 4.700, 3.130,2.100, 1.670,1.290, 1.000,0.840, 0.670]"),
    ("Transmission inertia vector, Jout", "Transmission inertia vector, Jout", "挡位旋转惯性", "value", "[0.08 0.08 0.08 0.04 0.02 0.01 0.01 0.01 0.01 0.01]"),
    ("Damping vector, bout", "Damping vector, bout", "挡位粘性阻尼系数", "value", "[.003.001.003.0025.002.001.001.001.001.001]"),
    ("Efficiency vector, eta", "Efficiency vector, eta", "挡位效率", "value", "[0.930, 0.930, 0.930, 0.940,0.947, 0.948,0.946, 0.943,0.940, 0.935]"),
    ("Efficiency lookup table, eta_tbl", "Efficiency lookup table, eta_tbl", "挡位效率 array", "value", None),
    ("Initial output velocity, omegaout_o", "Initial output velocity, omegaout_o", "变速器", "value", "0"),
    ("Initial gear, G_o", "Initial gear, G_o", "已啮合挡位", "value", "0"),
    ("Clutch pressure time constant, tauc", "Clutch pressure time constant, tauc", "时间", "value", ".02"),
    ("Synchronization time, ts", "Synchronization time, ts", "时间", "value", ".2"),
    ("Clutch time, tc", "Clutch time, tc", "时间", "value", ".5"),
    ("Effective clutch radius, R", "Effective clutch radius, R", "半径", "value", ".25"),
    ("Clutch force gain, K_c", "Clutch force gain, K_c", "力", "value", "5e4"),
    ("Clutch static friction coefficient, mus", "Clutch static friction coefficient, mus", "系数", "value", "0.3"),
    ("Clutch kinematic friction coefficient, muk", "Clutch kinematic friction coefficient, muk", "系数", "value", "0.25"),
    ("Start simulation with clutch locked", "Start simulation with clutch locked", "选择以初始锁定离合器", "toggle", "off"),
    ("Start simulation with synchronizer locked", "Start simulation with synchronizer locked", "选择以初始锁定同步器", "toggle", "off"),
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
        parts.append("指定控制模式 = External control")
    elif _same(_v, "External control"):
        parts.append("指定控制模式 = External control")
    elif _same(_v, "Ideal integrated controller"):
        parts.append("指定控制模式 = Ideal integrated controller")
    else:
        parts.append("指定控制模式 = " + _one(_v))
    # Efficiency factors：选择量，按文档取值分支
    _v = _get(values, "Efficiency factors")
    if _v is None:
        parts.append("指定效率计算 = Gear only")
    elif _same(_v, "Gear only"):
        parts.append("指定效率计算 = Gear only")
    elif _same(_v, "Gear, input torque, input speed, and temperature"):
        parts.append("指定效率计算 = Gear, input torque, input speed, and temperature")
    else:
        parts.append("指定效率计算 = " + _one(_v))
    # Input shaft inertia, Jin：要填值或数据，取实例值或占位符
    _v = _get(values, "Input shaft inertia, Jin")
    if _v in (None, ''):
        parts.append("惯性 = 0.1")
    else:
        parts.append("惯性 = " + _one(_v))
    # Input shaft damping, bin：要填值或数据，取实例值或占位符
    _v = _get(values, "Input shaft damping, bin")
    if _v in (None, ''):
        parts.append("阻尼 = 0.001")
    else:
        parts.append("阻尼 = " + _one(_v))
    # Initial input velocity, omegain_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial input velocity, omegain_o")
    if _v in (None, ''):
        parts.append("角速度 = 0")
    else:
        parts.append("角速度 = " + _one(_v))
    # Efficiency torque breakpoints, Trq_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency torque breakpoints, Trq_bpts")
    if _v in (None, ''):
        parts.append("断点 = [25 50 75 100 150 200 250]")
    else:
        parts.append("断点 = " + _one(_v))
    # Efficiency speed breakpoints, omega_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency speed breakpoints, omega_bpts")
    if _v in (None, ''):
        parts.append("断点 = [52.4 78.5 105 131 157 183 209 262 314 419 524]")
    else:
        parts.append("断点 = " + _one(_v))
    # Efficiency temperature breakpoints, Temp_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency temperature breakpoints, Temp_bpts")
    if _v in (None, ''):
        parts.append("断点 = [313 358]")
    else:
        parts.append("断点 = " + _one(_v))
    # Gear number vector, G：要填值或数据，取实例值或占位符
    _v = _get(values, "Gear number vector, G")
    if _v in (None, ''):
        parts.append("指定变速器挡位数 = [-1, 0, 1, 2, 3, 4, 5, 6, 7, 8]")
    else:
        parts.append("指定变速器挡位数 = " + _one(_v))
    # Gear ratio vector, N：要填值或数据，取实例值或占位符
    _v = _get(values, "Gear ratio vector, N")
    if _v in (None, ''):
        parts.append("输入速度与输出速度之比 = [-4.70, 4.70, 4.700, 3.130,2.100, 1.670,1.290, 1.000,0.840, 0.670]")
    else:
        parts.append("输入速度与输出速度之比 = " + _one(_v))
    # Transmission inertia vector, Jout：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission inertia vector, Jout")
    if _v in (None, ''):
        parts.append("挡位旋转惯性 = [0.08 0.08 0.08 0.04 0.02 0.01 0.01 0.01 0.01 0.01]")
    else:
        parts.append("挡位旋转惯性 = " + _one(_v))
    # Damping vector, bout：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping vector, bout")
    if _v in (None, ''):
        parts.append("挡位粘性阻尼系数 = [.003.001.003.0025.002.001.001.001.001.001]")
    else:
        parts.append("挡位粘性阻尼系数 = " + _one(_v))
    # Efficiency vector, eta：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency vector, eta")
    if _v in (None, ''):
        parts.append("挡位效率 = [0.930, 0.930, 0.930, 0.940,0.947, 0.948,0.946, 0.943,0.940, 0.935]")
    else:
        parts.append("挡位效率 = " + _one(_v))
    # Efficiency lookup table, eta_tbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency lookup table, eta_tbl")
    if _v not in (None, ''):
        parts.append("挡位效率 array = " + _one(_v))
    # Initial output velocity, omegaout_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial output velocity, omegaout_o")
    if _v in (None, ''):
        parts.append("变速器 = 0")
    else:
        parts.append("变速器 = " + _one(_v))
    # Initial gear, G_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial gear, G_o")
    if _v in (None, ''):
        parts.append("已啮合挡位 = 0")
    else:
        parts.append("已啮合挡位 = " + _one(_v))
    # Clutch pressure time constant, tauc：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch pressure time constant, tauc")
    if _v in (None, ''):
        parts.append("时间 = .02")
    else:
        parts.append("时间 = " + _one(_v))
    # Synchronization time, ts：要填值或数据，取实例值或占位符
    _v = _get(values, "Synchronization time, ts")
    if _v in (None, ''):
        parts.append("时间 = .2")
    else:
        parts.append("时间 = " + _one(_v))
    # Clutch time, tc：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch time, tc")
    if _v in (None, ''):
        parts.append("时间 = .5")
    else:
        parts.append("时间 = " + _one(_v))
    # Effective clutch radius, R：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective clutch radius, R")
    if _v in (None, ''):
        parts.append("半径 = .25")
    else:
        parts.append("半径 = " + _one(_v))
    # Clutch force gain, K_c：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch force gain, K_c")
    if _v in (None, ''):
        parts.append("力 = 5e4")
    else:
        parts.append("力 = " + _one(_v))
    # Clutch static friction coefficient, mus：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch static friction coefficient, mus")
    if _v in (None, ''):
        parts.append("系数 = 0.3")
    else:
        parts.append("系数 = " + _one(_v))
    # Clutch kinematic friction coefficient, muk：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch kinematic friction coefficient, muk")
    if _v in (None, ''):
        parts.append("系数 = 0.25")
    else:
        parts.append("系数 = " + _one(_v))
    # Start simulation with clutch locked：开关量，if/else 分支
    _v = _get(values, "Start simulation with clutch locked")
    if _v is None:
        parts.append("选择以初始锁定离合器 = 关")
    elif _on(_v):
        parts.append("选择以初始锁定离合器 = 开")
    else:
        parts.append("选择以初始锁定离合器 = 关")
    # Start simulation with synchronizer locked：开关量，if/else 分支
    _v = _get(values, "Start simulation with synchronizer locked")
    if _v is None:
        parts.append("选择以初始锁定同步器 = 关")
    elif _on(_v):
        parts.append("选择以初始锁定同步器 = 开")
    else:
        parts.append("选择以初始锁定同步器 = 关")

