# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Transmission/Torque Converters/Torque_Converter.md
"""块描述：Torque Converter（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Torque Converter"
TITLE = "Torque Converter"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Transmission/Torque Converters/Torque_Converter.md",
    "Simscape/Driveline/Couplings & Drives/Torque_Converter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "由泵轮、涡轮和导轮组成的三元件液力变矩器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Torque Converter 模块实现一个由泵轮、涡轮和导轮组成的三部分液力变矩器，并具有可选的离合器锁止能力。该模块可以模拟驱动（功率从泵轮流向涡轮）和滑行（涡轮功率在液力变矩器液压油中耗散）。 可以指定液力变矩器特性： 速比 — 涡轮角速度与泵轮角速度之比、扭矩比 — 涡轮扭矩与泵轮扭矩之比、容量系数参数化 — 输入转速或输入扭矩的函数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("ImpTrq", "", "施加的泵轮转矩 scalar"),
    ("TurbTrq", "", "施加的涡轮转矩 scalar"),
    ("Clutch Force", "", "施加的离合器力 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("ImpSpd", "output", "叶轮转速 scalar"),
    ("TurbSpd", "output", "涡轮转速 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Lock-up clutch configuration", "Lock-up clutch configuration", "选择锁止离合器配置", "choice", "Lock-up"),
    ("Impeller shaft inertia, Ji", "Impeller shaft inertia, Ji", "惯性", "value", ".1"),
    ("Impeller shaft viscous damping, bi", "Impeller shaft viscous damping, bi", "粘性阻尼系数", "value", ".001"),
    ("Turbine shaft inertia, Jt", "Turbine shaft inertia, Jt", "惯性", "value", ".1"),
    ("Turbine shaft viscous damping, bt", "Turbine shaft viscous damping, bt", "粘性阻尼系数", "value", ".001"),
    ("Initial impeller shaft velocity, omegai_o", "Initial impeller shaft velocity, omegai_o", "角速度", "value", "0"),
    ("Initial turbine shaft velocity, omegat_o", "Initial turbine shaft velocity, omegat_o", "角速度", "value", "0"),
    ("Speed ratio vector, phi", "Speed ratio vector, phi", "比值", "value", "[ 0 0.50 0.60 0.70 0.80 0.87 0.92 0.94 0.96 0.97]"),
    ("Capacity factor parameterization", "Capacity factor parameterization", "选择因子比类型", "choice", "Input speed / sqrt(input torque)"),
    ("Capacity vector, psi", "Capacity vector, psi", "向量", "value", "[12.2938 12.8588 13.1452 13.6285 14.6163 16.2675 19.3503 22.1046 29.9986 50.00]"),
    ("Torque ratio vector, zeta", "Torque ratio vector, zeta", "向量", "value", "[2.2320 1.5462 1.4058 1.2746 1.1528 1.0732 1.0192 0.9983 0.9983 0.9983]"),
    ("Fluid torque response time constant (set to 0 to disable), tauTC", "Fluid torque response time constant (set to 0 to disable), tauTC", "时间常数", "value", ".02"),
    ("Interpolation method", "Interpolation method", "选择插值方法", "choice", "Linear"),
    ("Clutch force equivalent net radius, Reff", "Clutch force equivalent net radius, Reff", "有效半径", "value", ".3"),
    ("Static friction coefficient, mus", "Static friction coefficient, mus", "系数", "value", "1.2"),
    ("Kinetic friction coefficient, muk", "Kinetic friction coefficient, muk", "系数", "value", "1"),
    ("Start simulation with clutch initially locked", "Start simulation with clutch initially locked", "选择以初始锁定离合器", "toggle", "off"),
    ("Lock-up speed ratio threshold, philu", "Lock-up speed ratio threshold, philu", "阈值", "value", ".85"),
    ("Minimum lock-up engagement speed, omegal", "Minimum lock-up engagement speed, omegal", "角速度", "value", "900*pi/30"),
    ("Lock-up disengagement speed, omegau", "Lock-up disengagement speed, omegau", "角速度", "value", "800*pi/30"),
    ("Lock-up clutch force gain, K_c", "Lock-up clutch force gain, K_c", "Gain", "value", "5000"),
    ("Lock-up clutch time constant, tauC", "Lock-up clutch time constant, tauC", "时间常数", "value", ".0500"),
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
    # Lock-up clutch configuration：选择量，按文档取值分支
    _v = _get(values, "Lock-up clutch configuration")
    if _v is None:
        parts.append("选择锁止离合器配置 = Lock-up")
    elif _same(_v, "Lock-up"):
        parts.append("选择锁止离合器配置 = Lock-up")
    elif _same(_v, "No lock-up"):
        parts.append("选择锁止离合器配置 = No lock-up")
    elif _same(_v, "External lock-up input"):
        parts.append("选择锁止离合器配置 = External lock-up input")
    else:
        parts.append("选择锁止离合器配置 = " + _one(_v))
    # Impeller shaft inertia, Ji：要填值或数据，取实例值或占位符
    _v = _get(values, "Impeller shaft inertia, Ji")
    if _v in (None, ''):
        parts.append("惯性 = .1")
    else:
        parts.append("惯性 = " + _one(_v))
    # Impeller shaft viscous damping, bi：要填值或数据，取实例值或占位符
    _v = _get(values, "Impeller shaft viscous damping, bi")
    if _v in (None, ''):
        parts.append("粘性阻尼系数 = .001")
    else:
        parts.append("粘性阻尼系数 = " + _one(_v))
    # Turbine shaft inertia, Jt：要填值或数据，取实例值或占位符
    _v = _get(values, "Turbine shaft inertia, Jt")
    if _v in (None, ''):
        parts.append("惯性 = .1")
    else:
        parts.append("惯性 = " + _one(_v))
    # Turbine shaft viscous damping, bt：要填值或数据，取实例值或占位符
    _v = _get(values, "Turbine shaft viscous damping, bt")
    if _v in (None, ''):
        parts.append("粘性阻尼系数 = .001")
    else:
        parts.append("粘性阻尼系数 = " + _one(_v))
    # Initial impeller shaft velocity, omegai_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial impeller shaft velocity, omegai_o")
    if _v in (None, ''):
        parts.append("角速度 = 0")
    else:
        parts.append("角速度 = " + _one(_v))
    # Initial turbine shaft velocity, omegat_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial turbine shaft velocity, omegat_o")
    if _v in (None, ''):
        parts.append("角速度 = 0")
    else:
        parts.append("角速度 = " + _one(_v))
    # Speed ratio vector, phi：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed ratio vector, phi")
    if _v in (None, ''):
        parts.append("比值 = [ 0 0.50 0.60 0.70 0.80 0.87 0.92 0.94 0.96 0.97]")
    else:
        parts.append("比值 = " + _one(_v))
    # Capacity factor parameterization：选择量，按文档取值分支
    _v = _get(values, "Capacity factor parameterization")
    if _v is None:
        parts.append("选择因子比类型 = Input speed / sqrt(input torque)")
    elif _same(_v, "Input speed / sqrt(input torque)"):
        parts.append("选择因子比类型 = Input speed / sqrt(input torque)")
    elif _same(_v, "Absorbed torque / input speed^2"):
        parts.append("选择因子比类型 = Absorbed torque / input speed^2")
    else:
        parts.append("选择因子比类型 = " + _one(_v))
    # Capacity vector, psi：要填值或数据，取实例值或占位符
    _v = _get(values, "Capacity vector, psi")
    if _v in (None, ''):
        parts.append("向量 = [12.2938 12.8588 13.1452 13.6285 14.6163 16.2675 19.3503 22.1046 29.9986 50.00]")
    else:
        parts.append("向量 = " + _one(_v))
    # Torque ratio vector, zeta：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque ratio vector, zeta")
    if _v in (None, ''):
        parts.append("向量 = [2.2320 1.5462 1.4058 1.2746 1.1528 1.0732 1.0192 0.9983 0.9983 0.9983]")
    else:
        parts.append("向量 = " + _one(_v))
    # Fluid torque response time constant (set to 0 to disable), tauTC：要填值或数据，取实例值或占位符
    _v = _get(values, "Fluid torque response time constant (set to 0 to disable), tauTC")
    if _v in (None, ''):
        parts.append("时间常数 = .02")
    else:
        parts.append("时间常数 = " + _one(_v))
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("选择插值方法 = Linear")
    elif _same(_v, "Linear"):
        parts.append("选择插值方法 = Linear")
    elif _same(_v, "Flat"):
        parts.append("选择插值方法 = Flat")
    elif _same(_v, "Nearest"):
        parts.append("选择插值方法 = Nearest")
    else:
        parts.append("选择插值方法 = " + _one(_v))
    # Clutch force equivalent net radius, Reff：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutch force equivalent net radius, Reff")
    if _v in (None, ''):
        parts.append("有效半径 = .3")
    else:
        parts.append("有效半径 = " + _one(_v))
    # Static friction coefficient, mus：要填值或数据，取实例值或占位符
    _v = _get(values, "Static friction coefficient, mus")
    if _v in (None, ''):
        parts.append("系数 = 1.2")
    else:
        parts.append("系数 = " + _one(_v))
    # Kinetic friction coefficient, muk：要填值或数据，取实例值或占位符
    _v = _get(values, "Kinetic friction coefficient, muk")
    if _v in (None, ''):
        parts.append("系数 = 1")
    else:
        parts.append("系数 = " + _one(_v))
    # Start simulation with clutch initially locked：开关量，if/else 分支
    _v = _get(values, "Start simulation with clutch initially locked")
    if _v is None:
        parts.append("选择以初始锁定离合器 = 关")
    elif _on(_v):
        parts.append("选择以初始锁定离合器 = 开")
    else:
        parts.append("选择以初始锁定离合器 = 关")
    # Lock-up speed ratio threshold, philu：要填值或数据，取实例值或占位符
    _v = _get(values, "Lock-up speed ratio threshold, philu")
    if _v in (None, ''):
        parts.append("阈值 = .85")
    else:
        parts.append("阈值 = " + _one(_v))
    # Minimum lock-up engagement speed, omegal：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum lock-up engagement speed, omegal")
    if _v in (None, ''):
        parts.append("角速度 = 900*pi/30")
    else:
        parts.append("角速度 = " + _one(_v))
    # Lock-up disengagement speed, omegau：要填值或数据，取实例值或占位符
    _v = _get(values, "Lock-up disengagement speed, omegau")
    if _v in (None, ''):
        parts.append("角速度 = 800*pi/30")
    else:
        parts.append("角速度 = " + _one(_v))
    # Lock-up clutch force gain, K_c：要填值或数据，取实例值或占位符
    _v = _get(values, "Lock-up clutch force gain, K_c")
    if _v in (None, ''):
        parts.append("Gain = 5000")
    else:
        parts.append("Gain = " + _one(_v))
    # Lock-up clutch time constant, tauC：要填值或数据，取实例值或占位符
    _v = _get(values, "Lock-up clutch time constant, tauC")
    if _v in (None, ''):
        parts.append("时间常数 = .0500")
    else:
        parts.append("时间常数 = " + _one(_v))

