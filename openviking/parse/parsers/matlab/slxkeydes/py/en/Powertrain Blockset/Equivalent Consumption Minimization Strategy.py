# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Propulsion/Supervisory Controllers/Equivalent_Consumption_Minimization_Strategy.md
"""块描述：Equivalent Consumption Minimization Strategy（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Equivalent Consumption Minimization Strategy"
TITLE = "Equivalent Consumption Minimization Strategy"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Supervisory Controllers/Equivalent_Consumption_Minimization_Strategy.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Energy management controller for P0–P4 hybrid electric vehicles"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Equivalent Consumption Minimization Strategy (ECMS) block to control the energy management of hybrid electric vehicles (HEVs)."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("WhlTrqCmd", "input", "Wheel torque command scalar"),
    ("BattSoc", "input", "Battery state of charge scalar"),
    ("BattVolt", "input", "Battery voltage scalar"),
    ("Gear", "input", "Transmission gear scalar"),
    ("MtrSpd", "input", "Motor speed scalar"),
    ("VehSpd", "input", "Vehicle speed scalar"),
    ("TransTemp", "input", "Transmission temperature scalar"),
    ("Info", "output", "Block data bus"),
    ("EngTrqCmd", "output", "Engine torque command scalar"),
    ("MtrTrqCmd", "output", "Motor torque command scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Motor location", "Motor location", "Location of motor", "choice", "P0"),
    ("ECMS method", "ECMS method", "ECMS method", "choice", "Non-adaptive"),
    ("Differential gear ratio, N_diff", "Differential gear ratio, N_diff", "Differential gear ratio", "value", "3.32"),
    ("Differential efficiency factor, eta_diff", "Differential efficiency factor, eta_diff", "Differential efficiency factor", "value", "0.98"),
    ("Loaded wheel radius, Re", "Loaded wheel radius, Re", "Loaded wheel radius", "value", "0.327"),
    ("Transmission efficiency factors", "Transmission efficiency factors", "Transmission efficiency factors", "choice", "Gear, input torque, input speed, and temperature"),
    ("Transmission gear number vector, G_trans", "Transmission gear number vector, G_trans", "Transmission gear number vector", "value", "[0 1 2 3 4 5 6]"),
    ("Transmission gear ratio vector, N_trans", "Transmission gear ratio vector, N_trans", "Transmission gear ratio vector", "value", "[1 4.212 2.637 1.8 1.386 1 0.772]"),
    ("Transmission efficiency vector, eta_trans", "Transmission efficiency vector, eta_trans", "Transmission efficiency vector", "value", "[1 1 1 1 1 1 1]"),
    ("Transmission efficiency torque breakpoints, Trq_trans_bpts", "Transmission efficiency torque breakpoints, Trq_trans_bpts", "Transmission efficiency torque breakpoints", "value", "[25 50 75 100 150 200 250]"),
    ("Transmission efficiency speed breakpoints, omega_trans_bpts", "Transmission efficiency speed breakpoints, omega_trans_bpts", "Transmission efficiency speed breakpoints", "value", "[500.383141080919 749.619781962827 1002.676141478941 1250.957852702297 1499.239563925654 1747.521275149011 1995.802986372368 2501.915705404595 2998.479127851308 4001.155269330249 5003.83141080919]"),
    ("Transmission efficiency temperature breakpoints, Temp_trans_bpts", "Transmission efficiency temperature breakpoints, Temp_trans_bpts", "Transmission efficiency temperature breakpoints", "value", "[313 358]"),
    ("Transmission efficiency vector, eta_trans_tbl", "Transmission efficiency vector, eta_trans_tbl", "Transmission efficiency vector array", "value", None),
    ("Speed breakpoints, f_tbrake_n_bpt", "Speed breakpoints, f_tbrake_n_bpt", "Speed breakpoints", "value", "[0 750 1053.57142857143 1357.14285714286 1660.71428571429 1964.28571428571 2267.85714285714 2571.42857142857 2875 3178.57142857143 3482.14285714286 3785.71428571429 4089.28571428571 4392.85714285714 4696.42857142857 5000]"),
    ("Commanded torque breakpoints, f_tbrake_t_bpt", "Commanded torque breakpoints, f_tbrake_t_bpt", "Commanded torque breakpoints", "value", "[0 15 26.4285714285714 37.8571428571429 49.2857142857143 60.7142857142857 72.1428571428571 83.5714285714286 95 106.428571428571 117.857142857143 129.285714285714 140.714285714286 152.142857142857 163.571428571429 175]"),
    ("Brake torque map, f_tbrake", "Brake torque map, f_tbrake", "Brake torque map array", "value", None),
    ("Minimum engine torque command table, f_tbrake_min", "Minimum engine torque command table, f_tbrake_min", "Minimum engine torque command table vector", "value", None),
    ("Fuel flow map, f_fuel", "Fuel flow map, f_fuel", "Fuel flow map array", "value", None),
    ("Minimum engine torque command, HEVEngTrq_min", "Minimum engine torque command, HEVEngTrq_min", "Minimum engine torque command", "value", "16.18610438796213"),
    ("Fuel lower heating value, LHV", "Fuel lower heating value, LHV", "Fuel lower heating value", "value", "46000000"),
    ("Engine idle speed, N_idle", "Engine idle speed, N_idle", "Engine idle speed", "value", "750"),
    ("Battery state-of-charge breakpoints, SOC_bpt", "Battery state-of-charge breakpoints, SOC_bpt", "Battery state-of-charge breakpoints", "value", "[0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1]"),
    ("Battery charge limit table, ChrgLmt", "Battery charge limit table, ChrgLmt", "Battery charge limit table", "value", "[1 1 1 1 1 1 1 0.9 0.7 0.5 0]"),
    ("Battery discharge limit table, DischrgLmt", "Battery discharge limit table, DischrgLmt", "Battery discharge limit table", "value", "[0 0.5 0.7 0.9 1 1 1 1 1 1 1]"),
    ("Maximum battery current, BattCurrMax", "Maximum battery current, BattCurrMax", "Maximum battery current", "value", "150"),
    ("DC/DC converter efficiency, eta_dcdc", "DC/DC converter efficiency, eta_dcdc", "DC/DC converter efficiency", "value", "1"),
    ("Maximum battery charge power, BattChrgPwrMax", "Maximum battery charge power, BattChrgPwrMax", "Maximum battery charge power", "value", "-30000"),
    ("Maximum battery discharge power, BattDischrgPwrMax", "Maximum battery discharge power, BattDischrgPwrMax", "Maximum battery discharge power", "value", "46000"),
    ("Motor maximum torque table, f_tmtr_max", "Motor maximum torque table, f_tmtr_max", "Motor maximum torque table vector", "value", None),
    ("Motor speed breakpoints, f_mtr_w_bpt", "Motor speed breakpoints, f_mtr_w_bpt", "Motor speed breakpoints vector", "value", None),
    ("Motor torque breakpoints, f_mtr_t_bpt", "Motor torque breakpoints, f_mtr_t_bpt", "Motor torque breakpoints vector", "value", None),
    ("Motor efficiency map, f_mtr_eta", "Motor efficiency map, f_mtr_eta", "Motor efficiency map array", "value", None),
    ("Number of motor torque calculation points, Ngrid", "Number of motor torque calculation points, Ngrid", "Number of motor torque calculation points", "value", "200"),
    ("P0 belt ratio, N_P0", "P0 belt ratio, N_P0", "P0 belt ratio", "value", "3"),
    ("ECMS weighting factor, ECMS_s", "ECMS weighting factor, ECMS_s", "ECMS weighting factor", "value", "3.385"),
    ("Penalty factor power, a", "Penalty factor power, a", "Penalty factor power", "value", "3"),
    ("Adaptive ECMS proportional gain, ECMS_Kp", "Adaptive ECMS proportional gain, ECMS_Kp", "Adaptive", "value", "ECMS proportional gain 0"),
    ("Adaptive ECMS integral gain, ECMS_Ki", "Adaptive ECMS integral gain, ECMS_Ki", "Adaptive", "value", "ECMS integral gain 0"),
    ("Constraint penalty factor, PenaltyFctr", "Constraint penalty factor, PenaltyFctr", "Constraint penalty factor", "value", "10000000"),
    ("Target battery state-of-charge, SOCTrgt", "Target battery state-of-charge, SOCTrgt", "Target battery state-of-charge", "value", "60"),
    ("Minimum battery state-of-charge, SOCmin", "Minimum battery state-of-charge, SOCmin", "Minimum battery state-of-charge", "value", "40"),
    ("Maximum battery state-of-charge, SOCmax", "Maximum battery state-of-charge, SOCmax", "Maximum battery state-of-charge", "value", "80"),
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
    # Motor location：选择量，按文档取值分支
    _v = _get(values, "Motor location")
    if _v is None:
        parts.append("Location of motor = P0")
    elif _same(_v, "P0"):
        parts.append("Location of motor = P0")
    elif _same(_v, "P1"):
        parts.append("Location of motor = P1")
    elif _same(_v, "P2"):
        parts.append("Location of motor = P2")
    elif _same(_v, "P3"):
        parts.append("Location of motor = P3")
    elif _same(_v, "P4"):
        parts.append("Location of motor = P4")
    else:
        parts.append("Location of motor = " + _one(_v))
    # ECMS method：选择量，按文档取值分支
    _v = _get(values, "ECMS method")
    if _v is None:
        parts.append("ECMS method = Non-adaptive")
    elif _same(_v, "Non-adaptive"):
        parts.append("ECMS method = Non-adaptive")
    elif _same(_v, "Adaptive"):
        parts.append("ECMS method = Adaptive")
    else:
        parts.append("ECMS method = " + _one(_v))
    # Differential gear ratio, N_diff：要填值或数据，取实例值或占位符
    _v = _get(values, "Differential gear ratio, N_diff")
    if _v in (None, ''):
        parts.append("Differential gear ratio = 3.32")
    else:
        parts.append("Differential gear ratio = " + _one(_v))
    # Differential efficiency factor, eta_diff：要填值或数据，取实例值或占位符
    _v = _get(values, "Differential efficiency factor, eta_diff")
    if _v in (None, ''):
        parts.append("Differential efficiency factor = 0.98")
    else:
        parts.append("Differential efficiency factor = " + _one(_v))
    # Loaded wheel radius, Re：要填值或数据，取实例值或占位符
    _v = _get(values, "Loaded wheel radius, Re")
    if _v in (None, ''):
        parts.append("Loaded wheel radius = 0.327")
    else:
        parts.append("Loaded wheel radius = " + _one(_v))
    # Transmission efficiency factors：选择量，按文档取值分支
    _v = _get(values, "Transmission efficiency factors")
    if _v is None:
        parts.append("Transmission efficiency factors = Gear, input torque, input speed, and temperature")
    elif _same(_v, "Gear, input torque, input speed, and temperature"):
        parts.append("Transmission efficiency factors = Gear, input torque, input speed, and temperature")
    elif _same(_v, "Gear only"):
        parts.append("Transmission efficiency factors = Gear only")
    else:
        parts.append("Transmission efficiency factors = " + _one(_v))
    # Transmission gear number vector, G_trans：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission gear number vector, G_trans")
    if _v in (None, ''):
        parts.append("Transmission gear number vector = [0 1 2 3 4 5 6]")
    else:
        parts.append("Transmission gear number vector = " + _one(_v))
    # Transmission gear ratio vector, N_trans：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission gear ratio vector, N_trans")
    if _v in (None, ''):
        parts.append("Transmission gear ratio vector = [1 4.212 2.637 1.8 1.386 1 0.772]")
    else:
        parts.append("Transmission gear ratio vector = " + _one(_v))
    # Transmission efficiency vector, eta_trans：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission efficiency vector, eta_trans")
    if _v in (None, ''):
        parts.append("Transmission efficiency vector = [1 1 1 1 1 1 1]")
    else:
        parts.append("Transmission efficiency vector = " + _one(_v))
    # Transmission efficiency torque breakpoints, Trq_trans_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission efficiency torque breakpoints, Trq_trans_bpts")
    if _v in (None, ''):
        parts.append("Transmission efficiency torque breakpoints = [25 50 75 100 150 200 250]")
    else:
        parts.append("Transmission efficiency torque breakpoints = " + _one(_v))
    # Transmission efficiency speed breakpoints, omega_trans_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission efficiency speed breakpoints, omega_trans_bpts")
    if _v in (None, ''):
        parts.append("Transmission efficiency speed breakpoints = [500.383141080919 749.619781962827 1002.676141478941 1250.957852702297 1499.239563925654 1747.521275149011 1995.802986372368 2501.915705404595 2998.479127851308 4001.155269330249 5003.83141080919]")
    else:
        parts.append("Transmission efficiency speed breakpoints = " + _one(_v))
    # Transmission efficiency temperature breakpoints, Temp_trans_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission efficiency temperature breakpoints, Temp_trans_bpts")
    if _v in (None, ''):
        parts.append("Transmission efficiency temperature breakpoints = [313 358]")
    else:
        parts.append("Transmission efficiency temperature breakpoints = " + _one(_v))
    # Transmission efficiency vector, eta_trans_tbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission efficiency vector, eta_trans_tbl")
    if _v not in (None, ''):
        parts.append("Transmission efficiency vector array = " + _one(_v))
    # Speed breakpoints, f_tbrake_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints, f_tbrake_n_bpt")
    if _v in (None, ''):
        parts.append("Speed breakpoints = [0 750 1053.57142857143 1357.14285714286 1660.71428571429 1964.28571428571 2267.85714285714 2571.42857142857 2875 3178.57142857143 3482.14285714286 3785.71428571429 4089.28571428571 4392.85714285714 4696.42857142857 5000]")
    else:
        parts.append("Speed breakpoints = " + _one(_v))
    # Commanded torque breakpoints, f_tbrake_t_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Commanded torque breakpoints, f_tbrake_t_bpt")
    if _v in (None, ''):
        parts.append("Commanded torque breakpoints = [0 15 26.4285714285714 37.8571428571429 49.2857142857143 60.7142857142857 72.1428571428571 83.5714285714286 95 106.428571428571 117.857142857143 129.285714285714 140.714285714286 152.142857142857 163.571428571429 175]")
    else:
        parts.append("Commanded torque breakpoints = " + _one(_v))
    # Brake torque map, f_tbrake：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake torque map, f_tbrake")
    if _v not in (None, ''):
        parts.append("Brake torque map array = " + _one(_v))
    # Minimum engine torque command table, f_tbrake_min：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum engine torque command table, f_tbrake_min")
    if _v not in (None, ''):
        parts.append("Minimum engine torque command table vector = " + _one(_v))
    # Fuel flow map, f_fuel：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel flow map, f_fuel")
    if _v not in (None, ''):
        parts.append("Fuel flow map array = " + _one(_v))
    # Minimum engine torque command, HEVEngTrq_min：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum engine torque command, HEVEngTrq_min")
    if _v in (None, ''):
        parts.append("Minimum engine torque command = 16.18610438796213")
    else:
        parts.append("Minimum engine torque command = " + _one(_v))
    # Fuel lower heating value, LHV：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel lower heating value, LHV")
    if _v in (None, ''):
        parts.append("Fuel lower heating value = 46000000")
    else:
        parts.append("Fuel lower heating value = " + _one(_v))
    # Engine idle speed, N_idle：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine idle speed, N_idle")
    if _v in (None, ''):
        parts.append("Engine idle speed = 750")
    else:
        parts.append("Engine idle speed = " + _one(_v))
    # Battery state-of-charge breakpoints, SOC_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Battery state-of-charge breakpoints, SOC_bpt")
    if _v in (None, ''):
        parts.append("Battery state-of-charge breakpoints = [0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1]")
    else:
        parts.append("Battery state-of-charge breakpoints = " + _one(_v))
    # Battery charge limit table, ChrgLmt：要填值或数据，取实例值或占位符
    _v = _get(values, "Battery charge limit table, ChrgLmt")
    if _v in (None, ''):
        parts.append("Battery charge limit table = [1 1 1 1 1 1 1 0.9 0.7 0.5 0]")
    else:
        parts.append("Battery charge limit table = " + _one(_v))
    # Battery discharge limit table, DischrgLmt：要填值或数据，取实例值或占位符
    _v = _get(values, "Battery discharge limit table, DischrgLmt")
    if _v in (None, ''):
        parts.append("Battery discharge limit table = [0 0.5 0.7 0.9 1 1 1 1 1 1 1]")
    else:
        parts.append("Battery discharge limit table = " + _one(_v))
    # Maximum battery current, BattCurrMax：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum battery current, BattCurrMax")
    if _v in (None, ''):
        parts.append("Maximum battery current = 150")
    else:
        parts.append("Maximum battery current = " + _one(_v))
    # DC/DC converter efficiency, eta_dcdc：要填值或数据，取实例值或占位符
    _v = _get(values, "DC/DC converter efficiency, eta_dcdc")
    if _v in (None, ''):
        parts.append("DC/DC converter efficiency = 1")
    else:
        parts.append("DC/DC converter efficiency = " + _one(_v))
    # Maximum battery charge power, BattChrgPwrMax：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum battery charge power, BattChrgPwrMax")
    if _v in (None, ''):
        parts.append("Maximum battery charge power = -30000")
    else:
        parts.append("Maximum battery charge power = " + _one(_v))
    # Maximum battery discharge power, BattDischrgPwrMax：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum battery discharge power, BattDischrgPwrMax")
    if _v in (None, ''):
        parts.append("Maximum battery discharge power = 46000")
    else:
        parts.append("Maximum battery discharge power = " + _one(_v))
    # Motor maximum torque table, f_tmtr_max：要填值或数据，取实例值或占位符
    _v = _get(values, "Motor maximum torque table, f_tmtr_max")
    if _v not in (None, ''):
        parts.append("Motor maximum torque table vector = " + _one(_v))
    # Motor speed breakpoints, f_mtr_w_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Motor speed breakpoints, f_mtr_w_bpt")
    if _v not in (None, ''):
        parts.append("Motor speed breakpoints vector = " + _one(_v))
    # Motor torque breakpoints, f_mtr_t_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Motor torque breakpoints, f_mtr_t_bpt")
    if _v not in (None, ''):
        parts.append("Motor torque breakpoints vector = " + _one(_v))
    # Motor efficiency map, f_mtr_eta：要填值或数据，取实例值或占位符
    _v = _get(values, "Motor efficiency map, f_mtr_eta")
    if _v not in (None, ''):
        parts.append("Motor efficiency map array = " + _one(_v))
    # Number of motor torque calculation points, Ngrid：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of motor torque calculation points, Ngrid")
    if _v in (None, ''):
        parts.append("Number of motor torque calculation points = 200")
    else:
        parts.append("Number of motor torque calculation points = " + _one(_v))
    # P0 belt ratio, N_P0：要填值或数据，取实例值或占位符
    _v = _get(values, "P0 belt ratio, N_P0")
    if _v in (None, ''):
        parts.append("P0 belt ratio = 3")
    else:
        parts.append("P0 belt ratio = " + _one(_v))
    # ECMS weighting factor, ECMS_s：要填值或数据，取实例值或占位符
    _v = _get(values, "ECMS weighting factor, ECMS_s")
    if _v in (None, ''):
        parts.append("ECMS weighting factor = 3.385")
    else:
        parts.append("ECMS weighting factor = " + _one(_v))
    # Penalty factor power, a：要填值或数据，取实例值或占位符
    _v = _get(values, "Penalty factor power, a")
    if _v in (None, ''):
        parts.append("Penalty factor power = 3")
    else:
        parts.append("Penalty factor power = " + _one(_v))
    # Adaptive ECMS proportional gain, ECMS_Kp：要填值或数据，取实例值或占位符
    _v = _get(values, "Adaptive ECMS proportional gain, ECMS_Kp")
    if _v in (None, ''):
        parts.append("Adaptive = ECMS proportional gain 0")
    else:
        parts.append("Adaptive = " + _one(_v))
    # Adaptive ECMS integral gain, ECMS_Ki：要填值或数据，取实例值或占位符
    _v = _get(values, "Adaptive ECMS integral gain, ECMS_Ki")
    if _v in (None, ''):
        parts.append("Adaptive = ECMS integral gain 0")
    else:
        parts.append("Adaptive = " + _one(_v))
    # Constraint penalty factor, PenaltyFctr：要填值或数据，取实例值或占位符
    _v = _get(values, "Constraint penalty factor, PenaltyFctr")
    if _v in (None, ''):
        parts.append("Constraint penalty factor = 10000000")
    else:
        parts.append("Constraint penalty factor = " + _one(_v))
    # Target battery state-of-charge, SOCTrgt：要填值或数据，取实例值或占位符
    _v = _get(values, "Target battery state-of-charge, SOCTrgt")
    if _v in (None, ''):
        parts.append("Target battery state-of-charge = 60")
    else:
        parts.append("Target battery state-of-charge = " + _one(_v))
    # Minimum battery state-of-charge, SOCmin：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum battery state-of-charge, SOCmin")
    if _v in (None, ''):
        parts.append("Minimum battery state-of-charge = 40")
    else:
        parts.append("Minimum battery state-of-charge = " + _one(_v))
    # Maximum battery state-of-charge, SOCmax：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum battery state-of-charge, SOCmax")
    if _v in (None, ''):
        parts.append("Maximum battery state-of-charge = 80")
    else:
        parts.append("Maximum battery state-of-charge = " + _one(_v))

