# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Vehicle Dynamics Blockset/Powertrain/Drivetrain/Final Drive Unit/Active_Differential.md
"""块描述：Active Slip Differential（Vehicle Dynamics Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Active Slip Differential"
TITLE = "Active Differential"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Powertrain/Drivetrain/Final Drive Unit/Active_Differential.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Spur or planetary active differential gear"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Active Differential block implements an active differential to account for the power transfer from the transmission to the axles."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Prs1", "unknown", "Clutch 1 pressure scalar"),
    ("Prs2", "unknown", "Clutch 2 pressure scalar"),
    ("DriveshftTrq", "unknown", "Driveshaft torque scalar"),
    ("Axl1Trq", "unknown", "Torque scalar"),
    ("Axl2Trq", "unknown", "Torque scalar"),
    ("Info", "output", "Bus signal bus"),
    ("DriveshftSpd", "output", "Angular velocity scalar"),
    ("Axl1Spd", "output", "Angular velocity scalar"),
    ("Axl2Spd", "output", "Angular velocity scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Active differential type", "Active differential type", "Differential", "choice", "Spur gears, superposition clutches"),
    ("Clutch 1 to differential case gear ratio, Ns1", "Clutch 1 to differential case gear ratio, Ns1", "Clutch 1-spur gear ratio", "value", ".875"),
    ("Clutch 2 to differential case gear ratio, Ns2", "Clutch 2 to differential case gear ratio, Ns2", "Clutch 2-spur gear ratio", "value", "1.125"),
    ("Three-gang gear inertia, Jgc", "Three-gang gear inertia, Jgc", "Rotational inertia", "value", ".003"),
    ("Axle 1 planetary carrier to axle gear ratio, Np1", "Axle 1 planetary carrier to axle gear ratio, Np1", "Planetary 1 carrier gear ratio", "value", "1.125"),
    ("Axle 1 sun gear inertia, Js1", "Axle 1 sun gear inertia, Js1", "Planetary 1 sun gear inertia", "value", ".001"),
    ("Axle 1 carrier inertia, Jc1", "Axle 1 carrier inertia, Jc1", "Planetary 1 carrier inertia", "value", ".001"),
    ("Axle 1 ring inertia, Jr1", "Axle 1 ring inertia, Jr1", "Planetary 1 ring gear inertia", "value", ".002"),
    ("Axle 2 planetary carrier to axle gear ratio, Np2", "Axle 2 planetary carrier to axle gear ratio, Np2", "Planetary 2 carrier gear ratio", "value", "1.125"),
    ("Axle 2 sun gear inertia, Js2", "Axle 2 sun gear inertia, Js2", "Planetary 2 sun gear inertia", "value", ".001"),
    ("Axle 2 carrier inertia, Jc2", "Axle 2 carrier inertia, Jc2", "Planetary 2 carrier inertia", "value", ".001"),
    ("Axle 2 ring inertia, Jr2", "Axle 2 ring inertia, Jr2", "Planetary 2 ring gear inertia", "value", ".002"),
    ("Crown wheel (ring gear) located", "Crown wheel (ring gear) located", "Specify crown wheel connection", "choice", "To the left of center-line"),
    ("Carrier to drive shaft ratio, NC/ND", "Carrier to drive shaft ratio, NC/ND", "Ratio", "value", "4"),
    ("Carrier inertia, Jd", "Carrier inertia, Jd", "Inertia", "value", ".1"),
    ("Carrier damping, bd", "Carrier damping, bd", "Damping", "value", "1e-3"),
    ("Axle 1 inertia, Jw1", "Axle 1 inertia, Jw1", "Inertia", "value", ".1"),
    ("Axle 1 damping, bw1", "Axle 1 damping, bw1", "Damping", "value", "1e-3"),
    ("Axle 2 inertia, Jw2", "Axle 2 inertia, Jw2", "Inertia", "value", ".1"),
    ("Axle 2 damping, bw2", "Axle 2 damping, bw2", "Damping", "value", "1e-3"),
    ("Axle 1 initial velocity, omegaw1o", "Axle 1 initial velocity, omegaw1o", "Angular velocity", "value", "0"),
    ("Axle 2 initial velocity, omegaw2o", "Axle 2 initial velocity, omegaw2o", "Angular velocity", "value", "0"),
    ("Coupling type", "Coupling type", "Torque coupling", "choice", "Ideal pre-loaded clutch"),
    ("Effective applied pressure area", "Effective applied pressure area", "Pressure area", "value", "0.01"),
    ("Number of disks, Ndisks", "Number of disks, Ndisks", "Torque coupling", "value", "4"),
    ("Effective radius, Reff", "Effective radius, Reff", "Radius", "value", ".20"),
    ("Nominal preload force, Fc", "Nominal preload force, Fc", "Force", "value", "500"),
    ("Friction coefficient vector, mu", "Friction coefficient vector, mu", "Friction", "value", "[.16 0.13 0.115 0.11 0.105 0.1025 0.10125.10125]"),
    ("Slip speed vector, dw", "Slip speed vector, dw", "Angular velocity", "value", "[0 10 20 40 60 80 100 500]"),
    ("Torque - slip speed matrix, TdPdw", "Torque - slip speed matrix, TdPdw", "Clutch torque", "value", "[-1000,-500,-90,-50,-5,0,5,50,90,500,1000].*ones(11)"),
    ("Clutch pressure vector, pT", "Clutch pressure vector, pT", "Clutch pressure breakpoints", "value", "[0 1e3 5e3 7e3 1e4 2e4 5e4 1e5 5e5 1e6 5e6]"),
    ("Slip speed vector, dwT", "Slip speed vector, dwT", "Slip speed breakpoints", "value", "[-500 -200, -175, -100, - 50, 0, 50, 100, 175, 200, 500]"),
    ("Coupling time constant, tauC", "Coupling time constant, tauC", "Constant", "value", ".01"),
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
    # Active differential type：选择量，按文档取值分支
    _v = _get(values, "Active differential type")
    if _v is None:
        parts.append("Differential = Spur gears, superposition clutches")
    elif _same(_v, "Spur gears, superposition clutches"):
        parts.append("Differential = Spur gears, superposition clutches")
    elif _same(_v, "Double planetary gears, stationary clutches"):
        parts.append("Differential = Double planetary gears, stationary clutches")
    else:
        parts.append("Differential = " + _one(_v))
    # Clutch 1 to differential case gear ratio, Ns1：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch 1 to differential case gear ratio, Ns1")
    if _v in (None, ''):
        parts.append("Clutch 1-spur gear ratio = .875")
    else:
        parts.append("Clutch 1-spur gear ratio = " + _one(_v))
    # Clutch 2 to differential case gear ratio, Ns2：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch 2 to differential case gear ratio, Ns2")
    if _v in (None, ''):
        parts.append("Clutch 2-spur gear ratio = 1.125")
    else:
        parts.append("Clutch 2-spur gear ratio = " + _one(_v))
    # Three-gang gear inertia, Jgc：要填值或数据，取实例值或占位符
    _v = _get(values, "Three-gang gear inertia, Jgc")
    if _v in (None, ''):
        parts.append("Rotational inertia = .003")
    else:
        parts.append("Rotational inertia = " + _one(_v))
    # Axle 1 planetary carrier to axle gear ratio, Np1：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 planetary carrier to axle gear ratio, Np1")
    if _v in (None, ''):
        parts.append("Planetary 1 carrier gear ratio = 1.125")
    else:
        parts.append("Planetary 1 carrier gear ratio = " + _one(_v))
    # Axle 1 sun gear inertia, Js1：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 sun gear inertia, Js1")
    if _v in (None, ''):
        parts.append("Planetary 1 sun gear inertia = .001")
    else:
        parts.append("Planetary 1 sun gear inertia = " + _one(_v))
    # Axle 1 carrier inertia, Jc1：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 carrier inertia, Jc1")
    if _v in (None, ''):
        parts.append("Planetary 1 carrier inertia = .001")
    else:
        parts.append("Planetary 1 carrier inertia = " + _one(_v))
    # Axle 1 ring inertia, Jr1：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 ring inertia, Jr1")
    if _v in (None, ''):
        parts.append("Planetary 1 ring gear inertia = .002")
    else:
        parts.append("Planetary 1 ring gear inertia = " + _one(_v))
    # Axle 2 planetary carrier to axle gear ratio, Np2：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 planetary carrier to axle gear ratio, Np2")
    if _v in (None, ''):
        parts.append("Planetary 2 carrier gear ratio = 1.125")
    else:
        parts.append("Planetary 2 carrier gear ratio = " + _one(_v))
    # Axle 2 sun gear inertia, Js2：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 sun gear inertia, Js2")
    if _v in (None, ''):
        parts.append("Planetary 2 sun gear inertia = .001")
    else:
        parts.append("Planetary 2 sun gear inertia = " + _one(_v))
    # Axle 2 carrier inertia, Jc2：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 carrier inertia, Jc2")
    if _v in (None, ''):
        parts.append("Planetary 2 carrier inertia = .001")
    else:
        parts.append("Planetary 2 carrier inertia = " + _one(_v))
    # Axle 2 ring inertia, Jr2：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 ring inertia, Jr2")
    if _v in (None, ''):
        parts.append("Planetary 2 ring gear inertia = .002")
    else:
        parts.append("Planetary 2 ring gear inertia = " + _one(_v))
    # Crown wheel (ring gear) located：选择量，按文档取值分支
    _v = _get(values, "Crown wheel (ring gear) located")
    if _v is None:
        parts.append("Specify crown wheel connection = To the left of center-line")
    elif _same(_v, "To the left of center-line"):
        parts.append("Specify crown wheel connection = To the left of center-line")
    elif _same(_v, "To the right of center-line"):
        parts.append("Specify crown wheel connection = To the right of center-line")
    else:
        parts.append("Specify crown wheel connection = " + _one(_v))
    # Carrier to drive shaft ratio, NC/ND：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier to drive shaft ratio, NC/ND")
    if _v in (None, ''):
        parts.append("Ratio = 4")
    else:
        parts.append("Ratio = " + _one(_v))
    # Carrier inertia, Jd：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier inertia, Jd")
    if _v in (None, ''):
        parts.append("Inertia = .1")
    else:
        parts.append("Inertia = " + _one(_v))
    # Carrier damping, bd：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier damping, bd")
    if _v in (None, ''):
        parts.append("Damping = 1e-3")
    else:
        parts.append("Damping = " + _one(_v))
    # Axle 1 inertia, Jw1：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 inertia, Jw1")
    if _v in (None, ''):
        parts.append("Inertia = .1")
    else:
        parts.append("Inertia = " + _one(_v))
    # Axle 1 damping, bw1：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 damping, bw1")
    if _v in (None, ''):
        parts.append("Damping = 1e-3")
    else:
        parts.append("Damping = " + _one(_v))
    # Axle 2 inertia, Jw2：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 inertia, Jw2")
    if _v in (None, ''):
        parts.append("Inertia = .1")
    else:
        parts.append("Inertia = " + _one(_v))
    # Axle 2 damping, bw2：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 damping, bw2")
    if _v in (None, ''):
        parts.append("Damping = 1e-3")
    else:
        parts.append("Damping = " + _one(_v))
    # Axle 1 initial velocity, omegaw1o：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 initial velocity, omegaw1o")
    if _v in (None, ''):
        parts.append("Angular velocity = 0")
    else:
        parts.append("Angular velocity = " + _one(_v))
    # Axle 2 initial velocity, omegaw2o：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 initial velocity, omegaw2o")
    if _v in (None, ''):
        parts.append("Angular velocity = 0")
    else:
        parts.append("Angular velocity = " + _one(_v))
    # Coupling type：选择量，按文档取值分支
    _v = _get(values, "Coupling type")
    if _v is None:
        parts.append("Torque coupling = Ideal pre-loaded clutch")
    elif _same(_v, "Ideal pre-loaded clutch"):
        parts.append("Torque coupling = Ideal pre-loaded clutch")
    elif _same(_v, "Slip speed dependent torque data"):
        parts.append("Torque coupling = Slip speed dependent torque data")
    elif _same(_v, "Input torque dependent torque data"):
        parts.append("Torque coupling = Input torque dependent torque data")
    else:
        parts.append("Torque coupling = " + _one(_v))
    # Effective applied pressure area：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective applied pressure area")
    if _v in (None, ''):
        parts.append("Pressure area = 0.01")
    else:
        parts.append("Pressure area = " + _one(_v))
    # Number of disks, Ndisks：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of disks, Ndisks")
    if _v in (None, ''):
        parts.append("Torque coupling = 4")
    else:
        parts.append("Torque coupling = " + _one(_v))
    # Effective radius, Reff：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective radius, Reff")
    if _v in (None, ''):
        parts.append("Radius = .20")
    else:
        parts.append("Radius = " + _one(_v))
    # Nominal preload force, Fc：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal preload force, Fc")
    if _v in (None, ''):
        parts.append("Force = 500")
    else:
        parts.append("Force = " + _one(_v))
    # Friction coefficient vector, mu：要填值或数据，取实例值或占位符
    _v = _get(values, "Friction coefficient vector, mu")
    if _v in (None, ''):
        parts.append("Friction = [.16 0.13 0.115 0.11 0.105 0.1025 0.10125.10125]")
    else:
        parts.append("Friction = " + _one(_v))
    # Slip speed vector, dw：要填值或数据，取实例值或占位符
    _v = _get(values, "Slip speed vector, dw")
    if _v in (None, ''):
        parts.append("Angular velocity = [0 10 20 40 60 80 100 500]")
    else:
        parts.append("Angular velocity = " + _one(_v))
    # Torque - slip speed matrix, TdPdw：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque - slip speed matrix, TdPdw")
    if _v in (None, ''):
        parts.append("Clutch torque = [-1000,-500,-90,-50,-5,0,5,50,90,500,1000].*ones(11)")
    else:
        parts.append("Clutch torque = " + _one(_v))
    # Clutch pressure vector, pT：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch pressure vector, pT")
    if _v in (None, ''):
        parts.append("Clutch pressure breakpoints = [0 1e3 5e3 7e3 1e4 2e4 5e4 1e5 5e5 1e6 5e6]")
    else:
        parts.append("Clutch pressure breakpoints = " + _one(_v))
    # Slip speed vector, dwT：要填值或数据，取实例值或占位符
    _v = _get(values, "Slip speed vector, dwT")
    if _v in (None, ''):
        parts.append("Slip speed breakpoints = [-500 -200, -175, -100, - 50, 0, 50, 100, 175, 200, 500]")
    else:
        parts.append("Slip speed breakpoints = " + _one(_v))
    # Coupling time constant, tauC：要填值或数据，取实例值或占位符
    _v = _get(values, "Coupling time constant, tauC")
    if _v in (None, ''):
        parts.append("Constant = .01")
    else:
        parts.append("Constant = " + _one(_v))

