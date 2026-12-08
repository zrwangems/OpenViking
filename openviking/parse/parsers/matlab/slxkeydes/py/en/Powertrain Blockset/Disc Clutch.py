# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Drivetrain/Couplings/Disc_Clutch.md
"""块描述：Disc Clutch（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Disc Clutch"
TITLE = "Disc Clutch"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Drivetrain/Couplings/Disc_Clutch.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Idealized disc clutch coupler"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Disc Clutch block implements an idealized disc clutch coupler. The block couples the rotary input and output shafts through an idealized friction model."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Press", "input", "Applied clutch pressure scalar"),
    ("BTrq", "input", "Applied input torque scalar"),
    ("FTrq", "input", "Applied load torque scalar"),
    ("B", "input", "Applied drive shaft angular speed and torque two-way connector port"),
    ("Info", "output", "Bus signal bus"),
    ("BSpd", "output", "Angular speed scalar"),
    ("FSpd", "output", "Angular speed scalar"),
    ("F", "output", "Output velocity and torque two-way connector port"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Port Configuration", "Port Configuration", "Specify configuration", "choice", "Simulink"),
    ("Clutch force equivalent net radius, Reff", "Clutch force equivalent net radius, Reff", "Radius", "value", "1"),
    ("Number of disks, Ndisk", "Number of disks, Ndisk", "Ratio", "value", "1"),
    ("Effective applied pressure area, Aeff", "Effective applied pressure area, Aeff", "Pressure area", "value", ".01"),
    ("Engagement pressure threshold, Peng", "Engagement pressure threshold, Peng", "Pressure threshold", "value", "0"),
    ("Input shaft inertia, Jin", "Input shaft inertia, Jin", "Inertia", "value", ".1"),
    ("Output shaft inertia, Jout", "Output shaft inertia, Jout", "Inertia", "value", ".1"),
    ("Kinetic friction coefficient, muk", "Kinetic friction coefficient, muk", "Coefficient", "value", ".3"),
    ("Static friction coefficient, mus", "Static friction coefficient, mus", "Coefficient", "value", ".5"),
    ("Input shaft viscous damping, bin", "Input shaft viscous damping, bin", "Damping", "value", ".001"),
    ("Output shaft viscous damping, bout", "Output shaft viscous damping, bout", "Damping", "value", ".001"),
    ("Initial input shaft velocity, win_o", "Initial input shaft velocity, win_o", "Initial velocity", "value", "0"),
    ("Initial output shaft velocity, wout_o", "Initial output shaft velocity, wout_o", "Initial velocity", "value", "0"),
    ("Clutch actuation time constant, tauC", "Clutch actuation time constant, tauC", "Constant", "value", ".01"),
    ("Start simulation with clutch locked", "Start simulation with clutch locked", "Select to initially lock clutch", "toggle", "off"),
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
    # Clutch force equivalent net radius, Reff：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch force equivalent net radius, Reff")
    if _v in (None, ''):
        parts.append("Radius = 1")
    else:
        parts.append("Radius = " + _one(_v))
    # Number of disks, Ndisk：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of disks, Ndisk")
    if _v in (None, ''):
        parts.append("Ratio = 1")
    else:
        parts.append("Ratio = " + _one(_v))
    # Effective applied pressure area, Aeff：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective applied pressure area, Aeff")
    if _v in (None, ''):
        parts.append("Pressure area = .01")
    else:
        parts.append("Pressure area = " + _one(_v))
    # Engagement pressure threshold, Peng：要填值或数据，取实例值或占位符
    _v = _get(values, "Engagement pressure threshold, Peng")
    if _v in (None, ''):
        parts.append("Pressure threshold = 0")
    else:
        parts.append("Pressure threshold = " + _one(_v))
    # Input shaft inertia, Jin：要填值或数据，取实例值或占位符
    _v = _get(values, "Input shaft inertia, Jin")
    if _v in (None, ''):
        parts.append("Inertia = .1")
    else:
        parts.append("Inertia = " + _one(_v))
    # Output shaft inertia, Jout：要填值或数据，取实例值或占位符
    _v = _get(values, "Output shaft inertia, Jout")
    if _v in (None, ''):
        parts.append("Inertia = .1")
    else:
        parts.append("Inertia = " + _one(_v))
    # Kinetic friction coefficient, muk：要填值或数据，取实例值或占位符
    _v = _get(values, "Kinetic friction coefficient, muk")
    if _v in (None, ''):
        parts.append("Coefficient = .3")
    else:
        parts.append("Coefficient = " + _one(_v))
    # Static friction coefficient, mus：要填值或数据，取实例值或占位符
    _v = _get(values, "Static friction coefficient, mus")
    if _v in (None, ''):
        parts.append("Coefficient = .5")
    else:
        parts.append("Coefficient = " + _one(_v))
    # Input shaft viscous damping, bin：要填值或数据，取实例值或占位符
    _v = _get(values, "Input shaft viscous damping, bin")
    if _v in (None, ''):
        parts.append("Damping = .001")
    else:
        parts.append("Damping = " + _one(_v))
    # Output shaft viscous damping, bout：要填值或数据，取实例值或占位符
    _v = _get(values, "Output shaft viscous damping, bout")
    if _v in (None, ''):
        parts.append("Damping = .001")
    else:
        parts.append("Damping = " + _one(_v))
    # Initial input shaft velocity, win_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial input shaft velocity, win_o")
    if _v in (None, ''):
        parts.append("Initial velocity = 0")
    else:
        parts.append("Initial velocity = " + _one(_v))
    # Initial output shaft velocity, wout_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial output shaft velocity, wout_o")
    if _v in (None, ''):
        parts.append("Initial velocity = 0")
    else:
        parts.append("Initial velocity = " + _one(_v))
    # Clutch actuation time constant, tauC：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch actuation time constant, tauC")
    if _v in (None, ''):
        parts.append("Constant = .01")
    else:
        parts.append("Constant = " + _one(_v))
    # Start simulation with clutch locked：开关量，if/else 分支
    _v = _get(values, "Start simulation with clutch locked")
    if _v is None:
        parts.append("Select to initially lock clutch = off")
    elif _on(_v):
        parts.append("Select to initially lock clutch = on")
    else:
        parts.append("Select to initially lock clutch = off")

