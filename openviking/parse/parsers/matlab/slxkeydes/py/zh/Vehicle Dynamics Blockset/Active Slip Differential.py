# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Powertrain/Drivetrain/Final Drive Unit/Active_Differential.md
"""块描述：Active Slip Differential（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Active Slip Differential"
TITLE = "Active Differential"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Powertrain/Drivetrain/Final Drive Unit/Active_Differential.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "直齿或行星式主动差速器齿轮"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Active Differential 模块实现主动差速器，用于考虑从变速器到车轴的功率传递。该模块将主动差速器建模为开式差速器与直齿轮或行星差速齿轮组耦合。该模块使用外部压力信号来调节离合器压力，从而加速或减速每个车轴的旋转。 在硬件在环 (HIL) 和优化工作流中使用该模块，当您想要将变速器扭矩引导至特定车轴时，动态地将传动轴与车轮车轴耦合。对于详细的前轮驱动研究，使用该模块将传动轴与万向节耦合。该模块适用于系统级闭环控制研究，例如横摆稳定性和扭矩矢量分配。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Prs1", "", "离合器 1 压力 scalar"),
    ("Prs2", "", "离合器 2 压力 scalar"),
    ("DriveshftTrq", "", "传动轴扭矩 scalar"),
    ("Axl1Trq", "", "转矩 scalar"),
    ("Axl2Trq", "", "转矩 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("DriveshftSpd", "output", "角速度 scalar"),
    ("Axl1Spd", "output", "角速度 scalar"),
    ("Axl2Spd", "output", "角速度 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Active differential type", "Active differential type", "差速器", "choice", "Spur gears, superposition clutches"),
    ("Clutch 1 to differential case gear ratio, Ns1", "Clutch 1 to differential case gear ratio, Ns1", "离合器 1-直齿轮传动比", "value", ".875"),
    ("Clutch 2 to differential case gear ratio, Ns2", "Clutch 2 to differential case gear ratio, Ns2", "离合器 2-直齿轮传动比", "value", "1.125"),
    ("Three-gang gear inertia, Jgc", "Three-gang gear inertia, Jgc", "转动惯量", "value", ".003"),
    ("Axle 1 planetary carrier to axle gear ratio, Np1", "Axle 1 planetary carrier to axle gear ratio, Np1", "行星齿轮 1 行星架齿轮比", "value", "1.125"),
    ("Axle 1 sun gear inertia, Js1", "Axle 1 sun gear inertia, Js1", "行星齿轮 1 太阳轮转动惯量", "value", ".001"),
    ("Axle 1 carrier inertia, Jc1", "Axle 1 carrier inertia, Jc1", "行星齿轮 1 行星架转动惯量", "value", ".001"),
    ("Axle 1 ring inertia, Jr1", "Axle 1 ring inertia, Jr1", "行星齿轮 1 齿圈转动惯量", "value", ".002"),
    ("Axle 2 planetary carrier to axle gear ratio, Np2", "Axle 2 planetary carrier to axle gear ratio, Np2", "行星齿轮 2 行星架齿轮比", "value", "1.125"),
    ("Axle 2 sun gear inertia, Js2", "Axle 2 sun gear inertia, Js2", "行星齿轮 2 太阳轮转动惯量", "value", ".001"),
    ("Axle 2 carrier inertia, Jc2", "Axle 2 carrier inertia, Jc2", "行星齿轮 2 行星架转动惯量", "value", ".001"),
    ("Axle 2 ring inertia, Jr2", "Axle 2 ring inertia, Jr2", "行星齿轮 2 齿圈转动惯量", "value", ".002"),
    ("Crown wheel (ring gear) located", "Crown wheel (ring gear) located", "指定冠状齿轮连接", "choice", "To the left of center-line"),
    ("Carrier to drive shaft ratio, NC/ND", "Carrier to drive shaft ratio, NC/ND", "比值", "value", "4"),
    ("Carrier inertia, Jd", "Carrier inertia, Jd", "惯性", "value", ".1"),
    ("Carrier damping, bd", "Carrier damping, bd", "阻尼", "value", "1e-3"),
    ("Axle 1 inertia, Jw1", "Axle 1 inertia, Jw1", "惯性", "value", ".1"),
    ("Axle 1 damping, bw1", "Axle 1 damping, bw1", "阻尼", "value", "1e-3"),
    ("Axle 2 inertia, Jw2", "Axle 2 inertia, Jw2", "惯性", "value", ".1"),
    ("Axle 2 damping, bw2", "Axle 2 damping, bw2", "阻尼", "value", "1e-3"),
    ("Axle 1 initial velocity, omegaw1o", "Axle 1 initial velocity, omegaw1o", "角速度", "value", "0"),
    ("Axle 2 initial velocity, omegaw2o", "Axle 2 initial velocity, omegaw2o", "角速度", "value", "0"),
    ("Coupling type", "Coupling type", "扭矩耦合", "choice", "Ideal pre-loaded clutch"),
    ("Effective applied pressure area", "Effective applied pressure area", "压力面积", "value", "0.01"),
    ("Number of disks, Ndisks", "Number of disks, Ndisks", "扭矩耦合", "value", "4"),
    ("Effective radius, Reff", "Effective radius, Reff", "半径", "value", ".20"),
    ("Nominal preload force, Fc", "Nominal preload force, Fc", "力", "value", "500"),
    ("Friction coefficient vector, mu", "Friction coefficient vector, mu", "摩擦", "value", "[.16 0.13 0.115 0.11 0.105 0.1025 0.10125.10125]"),
    ("Slip speed vector, dw", "Slip speed vector, dw", "角速度", "value", "[0 10 20 40 60 80 100 500]"),
    ("Torque - slip speed matrix, TdPdw", "Torque - slip speed matrix, TdPdw", "离合器扭矩", "value", "[-1000,-500,-90,-50,-5,0,5,50,90,500,1000].*ones(11)"),
    ("Clutch pressure vector, pT", "Clutch pressure vector, pT", "离合器压力断点", "value", "[0 1e3 5e3 7e3 1e4 2e4 5e4 1e5 5e5 1e6 5e6]"),
    ("Slip speed vector, dwT", "Slip speed vector, dwT", "滑差速度断点", "value", "[-500 -200, -175, -100, - 50, 0, 50, 100, 175, 200, 500]"),
    ("Coupling time constant, tauC", "Coupling time constant, tauC", "常量", "value", ".01"),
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
        parts.append("差速器 = Spur gears, superposition clutches")
    elif _same(_v, "Spur gears, superposition clutches"):
        parts.append("差速器 = Spur gears, superposition clutches")
    elif _same(_v, "Double planetary gears, stationary clutches"):
        parts.append("差速器 = Double planetary gears, stationary clutches")
    else:
        parts.append("差速器 = " + _one(_v))
    # Clutch 1 to differential case gear ratio, Ns1：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch 1 to differential case gear ratio, Ns1")
    if _v in (None, ''):
        parts.append("离合器 1-直齿轮传动比 = .875")
    else:
        parts.append("离合器 1-直齿轮传动比 = " + _one(_v))
    # Clutch 2 to differential case gear ratio, Ns2：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch 2 to differential case gear ratio, Ns2")
    if _v in (None, ''):
        parts.append("离合器 2-直齿轮传动比 = 1.125")
    else:
        parts.append("离合器 2-直齿轮传动比 = " + _one(_v))
    # Three-gang gear inertia, Jgc：要填值或数据，取实例值或占位符
    _v = _get(values, "Three-gang gear inertia, Jgc")
    if _v in (None, ''):
        parts.append("转动惯量 = .003")
    else:
        parts.append("转动惯量 = " + _one(_v))
    # Axle 1 planetary carrier to axle gear ratio, Np1：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 planetary carrier to axle gear ratio, Np1")
    if _v in (None, ''):
        parts.append("行星齿轮 1 行星架齿轮比 = 1.125")
    else:
        parts.append("行星齿轮 1 行星架齿轮比 = " + _one(_v))
    # Axle 1 sun gear inertia, Js1：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 sun gear inertia, Js1")
    if _v in (None, ''):
        parts.append("行星齿轮 1 太阳轮转动惯量 = .001")
    else:
        parts.append("行星齿轮 1 太阳轮转动惯量 = " + _one(_v))
    # Axle 1 carrier inertia, Jc1：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 carrier inertia, Jc1")
    if _v in (None, ''):
        parts.append("行星齿轮 1 行星架转动惯量 = .001")
    else:
        parts.append("行星齿轮 1 行星架转动惯量 = " + _one(_v))
    # Axle 1 ring inertia, Jr1：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 ring inertia, Jr1")
    if _v in (None, ''):
        parts.append("行星齿轮 1 齿圈转动惯量 = .002")
    else:
        parts.append("行星齿轮 1 齿圈转动惯量 = " + _one(_v))
    # Axle 2 planetary carrier to axle gear ratio, Np2：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 planetary carrier to axle gear ratio, Np2")
    if _v in (None, ''):
        parts.append("行星齿轮 2 行星架齿轮比 = 1.125")
    else:
        parts.append("行星齿轮 2 行星架齿轮比 = " + _one(_v))
    # Axle 2 sun gear inertia, Js2：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 sun gear inertia, Js2")
    if _v in (None, ''):
        parts.append("行星齿轮 2 太阳轮转动惯量 = .001")
    else:
        parts.append("行星齿轮 2 太阳轮转动惯量 = " + _one(_v))
    # Axle 2 carrier inertia, Jc2：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 carrier inertia, Jc2")
    if _v in (None, ''):
        parts.append("行星齿轮 2 行星架转动惯量 = .001")
    else:
        parts.append("行星齿轮 2 行星架转动惯量 = " + _one(_v))
    # Axle 2 ring inertia, Jr2：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 ring inertia, Jr2")
    if _v in (None, ''):
        parts.append("行星齿轮 2 齿圈转动惯量 = .002")
    else:
        parts.append("行星齿轮 2 齿圈转动惯量 = " + _one(_v))
    # Crown wheel (ring gear) located：选择量，按文档取值分支
    _v = _get(values, "Crown wheel (ring gear) located")
    if _v is None:
        parts.append("指定冠状齿轮连接 = To the left of center-line")
    elif _same(_v, "To the left of center-line"):
        parts.append("指定冠状齿轮连接 = To the left of center-line")
    elif _same(_v, "To the right of center-line"):
        parts.append("指定冠状齿轮连接 = To the right of center-line")
    else:
        parts.append("指定冠状齿轮连接 = " + _one(_v))
    # Carrier to drive shaft ratio, NC/ND：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier to drive shaft ratio, NC/ND")
    if _v in (None, ''):
        parts.append("比值 = 4")
    else:
        parts.append("比值 = " + _one(_v))
    # Carrier inertia, Jd：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier inertia, Jd")
    if _v in (None, ''):
        parts.append("惯性 = .1")
    else:
        parts.append("惯性 = " + _one(_v))
    # Carrier damping, bd：要填值或数据，取实例值或占位符
    _v = _get(values, "Carrier damping, bd")
    if _v in (None, ''):
        parts.append("阻尼 = 1e-3")
    else:
        parts.append("阻尼 = " + _one(_v))
    # Axle 1 inertia, Jw1：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 inertia, Jw1")
    if _v in (None, ''):
        parts.append("惯性 = .1")
    else:
        parts.append("惯性 = " + _one(_v))
    # Axle 1 damping, bw1：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 damping, bw1")
    if _v in (None, ''):
        parts.append("阻尼 = 1e-3")
    else:
        parts.append("阻尼 = " + _one(_v))
    # Axle 2 inertia, Jw2：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 inertia, Jw2")
    if _v in (None, ''):
        parts.append("惯性 = .1")
    else:
        parts.append("惯性 = " + _one(_v))
    # Axle 2 damping, bw2：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 damping, bw2")
    if _v in (None, ''):
        parts.append("阻尼 = 1e-3")
    else:
        parts.append("阻尼 = " + _one(_v))
    # Axle 1 initial velocity, omegaw1o：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 1 initial velocity, omegaw1o")
    if _v in (None, ''):
        parts.append("角速度 = 0")
    else:
        parts.append("角速度 = " + _one(_v))
    # Axle 2 initial velocity, omegaw2o：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle 2 initial velocity, omegaw2o")
    if _v in (None, ''):
        parts.append("角速度 = 0")
    else:
        parts.append("角速度 = " + _one(_v))
    # Coupling type：选择量，按文档取值分支
    _v = _get(values, "Coupling type")
    if _v is None:
        parts.append("扭矩耦合 = Ideal pre-loaded clutch")
    elif _same(_v, "Ideal pre-loaded clutch"):
        parts.append("扭矩耦合 = Ideal pre-loaded clutch")
    elif _same(_v, "Slip speed dependent torque data"):
        parts.append("扭矩耦合 = Slip speed dependent torque data")
    elif _same(_v, "Input torque dependent torque data"):
        parts.append("扭矩耦合 = Input torque dependent torque data")
    else:
        parts.append("扭矩耦合 = " + _one(_v))
    # Effective applied pressure area：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective applied pressure area")
    if _v in (None, ''):
        parts.append("压力面积 = 0.01")
    else:
        parts.append("压力面积 = " + _one(_v))
    # Number of disks, Ndisks：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of disks, Ndisks")
    if _v in (None, ''):
        parts.append("扭矩耦合 = 4")
    else:
        parts.append("扭矩耦合 = " + _one(_v))
    # Effective radius, Reff：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective radius, Reff")
    if _v in (None, ''):
        parts.append("半径 = .20")
    else:
        parts.append("半径 = " + _one(_v))
    # Nominal preload force, Fc：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal preload force, Fc")
    if _v in (None, ''):
        parts.append("力 = 500")
    else:
        parts.append("力 = " + _one(_v))
    # Friction coefficient vector, mu：要填值或数据，取实例值或占位符
    _v = _get(values, "Friction coefficient vector, mu")
    if _v in (None, ''):
        parts.append("摩擦 = [.16 0.13 0.115 0.11 0.105 0.1025 0.10125.10125]")
    else:
        parts.append("摩擦 = " + _one(_v))
    # Slip speed vector, dw：要填值或数据，取实例值或占位符
    _v = _get(values, "Slip speed vector, dw")
    if _v in (None, ''):
        parts.append("角速度 = [0 10 20 40 60 80 100 500]")
    else:
        parts.append("角速度 = " + _one(_v))
    # Torque - slip speed matrix, TdPdw：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque - slip speed matrix, TdPdw")
    if _v in (None, ''):
        parts.append("离合器扭矩 = [-1000,-500,-90,-50,-5,0,5,50,90,500,1000].*ones(11)")
    else:
        parts.append("离合器扭矩 = " + _one(_v))
    # Clutch pressure vector, pT：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch pressure vector, pT")
    if _v in (None, ''):
        parts.append("离合器压力断点 = [0 1e3 5e3 7e3 1e4 2e4 5e4 1e5 5e5 1e6 5e6]")
    else:
        parts.append("离合器压力断点 = " + _one(_v))
    # Slip speed vector, dwT：要填值或数据，取实例值或占位符
    _v = _get(values, "Slip speed vector, dwT")
    if _v in (None, ''):
        parts.append("滑差速度断点 = [-500 -200, -175, -100, - 50, 0, 50, 100, 175, 200, 500]")
    else:
        parts.append("滑差速度断点 = " + _one(_v))
    # Coupling time constant, tauC：要填值或数据，取实例值或占位符
    _v = _get(values, "Coupling time constant, tauC")
    if _v in (None, ''):
        parts.append("常量 = .01")
    else:
        parts.append("常量 = " + _one(_v))

