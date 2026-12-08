# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Propulsion/Supervisory Controllers/Equivalent_Consumption_Minimization_Strategy.md
"""块描述：Equivalent Consumption Minimization Strategy（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Equivalent Consumption Minimization Strategy"
TITLE = "Equivalent Consumption Minimization Strategy"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Supervisory Controllers/Equivalent_Consumption_Minimization_Strategy.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "用于 P0–P4 混合动力电动汽车的能量管理控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用等效燃油消耗最小化策略 (ECMS) 模块控制混合动力电动汽车 (HEV) 的能量管理。该模块优化发动机与电机之间的转矩分配，以在保持电池荷电状态 (SOC) 的同时最小化能量消耗。 HEV P0、P1、P2、P3 和 P4 参考应用使用 Equivalent Consumption Minimization Strategy 模块进行混合动力控制。 使用 Motor location 参数指定 HEV 电机位置。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("WhlTrqCmd", "input", "车轮转矩指令 scalar"),
    ("BattSoc", "input", "电池荷电状态 scalar"),
    ("BattVolt", "input", "电池电压 scalar"),
    ("Gear", "input", "变速器挡位 scalar"),
    ("MtrSpd", "input", "电机转速 scalar"),
    ("VehSpd", "input", "车速 scalar"),
    ("TransTemp", "input", "变速器温度 scalar"),
    ("Info", "output", "模块数据 bus"),
    ("EngTrqCmd", "output", "发动机转矩指令 scalar"),
    ("MtrTrqCmd", "output", "电机转矩指令 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Motor location", "Motor location", "电机位置", "choice", "P0"),
    ("ECMS method", "ECMS method", "ECMS 方法", "choice", "Non-adaptive"),
    ("Differential gear ratio, N_diff", "Differential gear ratio, N_diff", "差速器传动比", "value", "3.32"),
    ("Differential efficiency factor, eta_diff", "Differential efficiency factor, eta_diff", "差速器效率因子", "value", "0.98"),
    ("Loaded wheel radius, Re", "Loaded wheel radius, Re", "负载车轮半径", "value", "0.327"),
    ("Transmission efficiency factors", "Transmission efficiency factors", "变速器效率因子", "choice", "Gear, input torque, input speed, and temperature"),
    ("Transmission gear number vector, G_trans", "Transmission gear number vector, G_trans", "变速器挡位编号向量", "value", "[0 1 2 3 4 5 6]"),
    ("Transmission gear ratio vector, N_trans", "Transmission gear ratio vector, N_trans", "变速器传动比向量", "value", "[1 4.212 2.637 1.8 1.386 1 0.772]"),
    ("Transmission efficiency vector, eta_trans", "Transmission efficiency vector, eta_trans", "变速器效率向量", "value", "[1 1 1 1 1 1 1]"),
    ("Transmission efficiency torque breakpoints, Trq_trans_bpts", "Transmission efficiency torque breakpoints, Trq_trans_bpts", "变速器效率转矩断点", "value", "[25 50 75 100 150 200 250]"),
    ("Transmission efficiency speed breakpoints, omega_trans_bpts", "Transmission efficiency speed breakpoints, omega_trans_bpts", "变速器效率速度断点", "value", "[500.383141080919 749.619781962827 1002.676141478941 1250.957852702297 1499.239563925654 1747.521275149011 1995.802986372368 2501.915705404595 2998.479127851308 4001.155269330249 5003.83141080919]"),
    ("Transmission efficiency temperature breakpoints, Temp_trans_bpts", "Transmission efficiency temperature breakpoints, Temp_trans_bpts", "变速器效率温度断点", "value", "[313 358]"),
    ("Transmission efficiency vector, eta_trans_tbl", "Transmission efficiency vector, eta_trans_tbl", "变速器效率向量 array", "value", None),
    ("Speed breakpoints, f_tbrake_n_bpt", "Speed breakpoints, f_tbrake_n_bpt", "速度断点", "value", "[0 750 1053.57142857143 1357.14285714286 1660.71428571429 1964.28571428571 2267.85714285714 2571.42857142857 2875 3178.57142857143 3482.14285714286 3785.71428571429 4089.28571428571 4392.85714285714 4696.42857142857 5000]"),
    ("Commanded torque breakpoints, f_tbrake_t_bpt", "Commanded torque breakpoints, f_tbrake_t_bpt", "指令转矩断点", "value", "[0 15 26.4285714285714 37.8571428571429 49.2857142857143 60.7142857142857 72.1428571428571 83.5714285714286 95 106.428571428571 117.857142857143 129.285714285714 140.714285714286 152.142857142857 163.571428571429 175]"),
    ("Brake torque map, f_tbrake", "Brake torque map, f_tbrake", "制动转矩映射表 array", "value", None),
    ("Minimum engine torque command table, f_tbrake_min", "Minimum engine torque command table, f_tbrake_min", "最小发动机转矩指令表 vector", "value", None),
    ("Fuel flow map, f_fuel", "Fuel flow map, f_fuel", "燃油流量映射表 array", "value", None),
    ("Minimum engine torque command, HEVEngTrq_min", "Minimum engine torque command, HEVEngTrq_min", "最小发动机转矩指令", "value", "16.18610438796213"),
    ("Fuel lower heating value, LHV", "Fuel lower heating value, LHV", "燃料低热值", "value", "46000000"),
    ("Engine idle speed, N_idle", "Engine idle speed, N_idle", "发动机怠速转速", "value", "750"),
    ("Battery state-of-charge breakpoints, SOC_bpt", "Battery state-of-charge breakpoints, SOC_bpt", "电池荷电状态断点", "value", "[0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1]"),
    ("Battery charge limit table, ChrgLmt", "Battery charge limit table, ChrgLmt", "电池充电限值表", "value", "[1 1 1 1 1 1 1 0.9 0.7 0.5 0]"),
    ("Battery discharge limit table, DischrgLmt", "Battery discharge limit table, DischrgLmt", "电池放电限值表", "value", "[0 0.5 0.7 0.9 1 1 1 1 1 1 1]"),
    ("Maximum battery current, BattCurrMax", "Maximum battery current, BattCurrMax", "最大电池电流", "value", "150"),
    ("DC/DC converter efficiency, eta_dcdc", "DC/DC converter efficiency, eta_dcdc", "DC/DC 变换器效率", "value", "1"),
    ("Maximum battery charge power, BattChrgPwrMax", "Maximum battery charge power, BattChrgPwrMax", "最大电池充电功率", "value", "-30000"),
    ("Maximum battery discharge power, BattDischrgPwrMax", "Maximum battery discharge power, BattDischrgPwrMax", "最大电池放电功率", "value", "46000"),
    ("Motor maximum torque table, f_tmtr_max", "Motor maximum torque table, f_tmtr_max", "电机最大转矩表 vector", "value", None),
    ("Motor speed breakpoints, f_mtr_w_bpt", "Motor speed breakpoints, f_mtr_w_bpt", "电机转速断点 vector", "value", None),
    ("Motor torque breakpoints, f_mtr_t_bpt", "Motor torque breakpoints, f_mtr_t_bpt", "电机转矩断点 vector", "value", None),
    ("Motor efficiency map, f_mtr_eta", "Motor efficiency map, f_mtr_eta", "电机效率映射表 array", "value", None),
    ("Number of motor torque calculation points, Ngrid", "Number of motor torque calculation points, Ngrid", "电机转矩计算点数", "value", "200"),
    ("P0 belt ratio, N_P0", "P0 belt ratio, N_P0", "P0 皮带传动比", "value", "3"),
    ("ECMS weighting factor, ECMS_s", "ECMS weighting factor, ECMS_s", "ECMS 加权因子", "value", "3.385"),
    ("Penalty factor power, a", "Penalty factor power, a", "惩罚因子幂", "value", "3"),
    ("Adaptive ECMS proportional gain, ECMS_Kp", "Adaptive ECMS proportional gain, ECMS_Kp", "自适应", "value", "ECMS proportional gain 0"),
    ("Adaptive ECMS integral gain, ECMS_Ki", "Adaptive ECMS integral gain, ECMS_Ki", "自适应", "value", "ECMS integral gain 0"),
    ("Constraint penalty factor, PenaltyFctr", "Constraint penalty factor, PenaltyFctr", "约束惩罚因子", "value", "10000000"),
    ("Target battery state-of-charge, SOCTrgt", "Target battery state-of-charge, SOCTrgt", "目标电池荷电状态", "value", "60"),
    ("Minimum battery state-of-charge, SOCmin", "Minimum battery state-of-charge, SOCmin", "最小电池荷电状态", "value", "40"),
    ("Maximum battery state-of-charge, SOCmax", "Maximum battery state-of-charge, SOCmax", "最大电池荷电状态", "value", "80"),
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
        parts.append("电机位置 = P0")
    elif _same(_v, "P0"):
        parts.append("电机位置 = P0")
    elif _same(_v, "P1"):
        parts.append("电机位置 = P1")
    elif _same(_v, "P2"):
        parts.append("电机位置 = P2")
    elif _same(_v, "P3"):
        parts.append("电机位置 = P3")
    elif _same(_v, "P4"):
        parts.append("电机位置 = P4")
    else:
        parts.append("电机位置 = " + _one(_v))
    # ECMS method：选择量，按文档取值分支
    _v = _get(values, "ECMS method")
    if _v is None:
        parts.append("ECMS 方法 = Non-adaptive")
    elif _same(_v, "Non-adaptive"):
        parts.append("ECMS 方法 = Non-adaptive")
    elif _same(_v, "Adaptive"):
        parts.append("ECMS 方法 = Adaptive")
    else:
        parts.append("ECMS 方法 = " + _one(_v))
    # Differential gear ratio, N_diff：要填值或数据，取实例值或占位符
    _v = _get(values, "Differential gear ratio, N_diff")
    if _v in (None, ''):
        parts.append("差速器传动比 = 3.32")
    else:
        parts.append("差速器传动比 = " + _one(_v))
    # Differential efficiency factor, eta_diff：要填值或数据，取实例值或占位符
    _v = _get(values, "Differential efficiency factor, eta_diff")
    if _v in (None, ''):
        parts.append("差速器效率因子 = 0.98")
    else:
        parts.append("差速器效率因子 = " + _one(_v))
    # Loaded wheel radius, Re：要填值或数据，取实例值或占位符
    _v = _get(values, "Loaded wheel radius, Re")
    if _v in (None, ''):
        parts.append("负载车轮半径 = 0.327")
    else:
        parts.append("负载车轮半径 = " + _one(_v))
    # Transmission efficiency factors：选择量，按文档取值分支
    _v = _get(values, "Transmission efficiency factors")
    if _v is None:
        parts.append("变速器效率因子 = Gear, input torque, input speed, and temperature")
    elif _same(_v, "Gear, input torque, input speed, and temperature"):
        parts.append("变速器效率因子 = Gear, input torque, input speed, and temperature")
    elif _same(_v, "Gear only"):
        parts.append("变速器效率因子 = Gear only")
    else:
        parts.append("变速器效率因子 = " + _one(_v))
    # Transmission gear number vector, G_trans：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission gear number vector, G_trans")
    if _v in (None, ''):
        parts.append("变速器挡位编号向量 = [0 1 2 3 4 5 6]")
    else:
        parts.append("变速器挡位编号向量 = " + _one(_v))
    # Transmission gear ratio vector, N_trans：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission gear ratio vector, N_trans")
    if _v in (None, ''):
        parts.append("变速器传动比向量 = [1 4.212 2.637 1.8 1.386 1 0.772]")
    else:
        parts.append("变速器传动比向量 = " + _one(_v))
    # Transmission efficiency vector, eta_trans：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission efficiency vector, eta_trans")
    if _v in (None, ''):
        parts.append("变速器效率向量 = [1 1 1 1 1 1 1]")
    else:
        parts.append("变速器效率向量 = " + _one(_v))
    # Transmission efficiency torque breakpoints, Trq_trans_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission efficiency torque breakpoints, Trq_trans_bpts")
    if _v in (None, ''):
        parts.append("变速器效率转矩断点 = [25 50 75 100 150 200 250]")
    else:
        parts.append("变速器效率转矩断点 = " + _one(_v))
    # Transmission efficiency speed breakpoints, omega_trans_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission efficiency speed breakpoints, omega_trans_bpts")
    if _v in (None, ''):
        parts.append("变速器效率速度断点 = [500.383141080919 749.619781962827 1002.676141478941 1250.957852702297 1499.239563925654 1747.521275149011 1995.802986372368 2501.915705404595 2998.479127851308 4001.155269330249 5003.83141080919]")
    else:
        parts.append("变速器效率速度断点 = " + _one(_v))
    # Transmission efficiency temperature breakpoints, Temp_trans_bpts：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission efficiency temperature breakpoints, Temp_trans_bpts")
    if _v in (None, ''):
        parts.append("变速器效率温度断点 = [313 358]")
    else:
        parts.append("变速器效率温度断点 = " + _one(_v))
    # Transmission efficiency vector, eta_trans_tbl：要填值或数据，取实例值或占位符
    _v = _get(values, "Transmission efficiency vector, eta_trans_tbl")
    if _v not in (None, ''):
        parts.append("变速器效率向量 array = " + _one(_v))
    # Speed breakpoints, f_tbrake_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints, f_tbrake_n_bpt")
    if _v in (None, ''):
        parts.append("速度断点 = [0 750 1053.57142857143 1357.14285714286 1660.71428571429 1964.28571428571 2267.85714285714 2571.42857142857 2875 3178.57142857143 3482.14285714286 3785.71428571429 4089.28571428571 4392.85714285714 4696.42857142857 5000]")
    else:
        parts.append("速度断点 = " + _one(_v))
    # Commanded torque breakpoints, f_tbrake_t_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Commanded torque breakpoints, f_tbrake_t_bpt")
    if _v in (None, ''):
        parts.append("指令转矩断点 = [0 15 26.4285714285714 37.8571428571429 49.2857142857143 60.7142857142857 72.1428571428571 83.5714285714286 95 106.428571428571 117.857142857143 129.285714285714 140.714285714286 152.142857142857 163.571428571429 175]")
    else:
        parts.append("指令转矩断点 = " + _one(_v))
    # Brake torque map, f_tbrake：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake torque map, f_tbrake")
    if _v not in (None, ''):
        parts.append("制动转矩映射表 array = " + _one(_v))
    # Minimum engine torque command table, f_tbrake_min：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum engine torque command table, f_tbrake_min")
    if _v not in (None, ''):
        parts.append("最小发动机转矩指令表 vector = " + _one(_v))
    # Fuel flow map, f_fuel：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel flow map, f_fuel")
    if _v not in (None, ''):
        parts.append("燃油流量映射表 array = " + _one(_v))
    # Minimum engine torque command, HEVEngTrq_min：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum engine torque command, HEVEngTrq_min")
    if _v in (None, ''):
        parts.append("最小发动机转矩指令 = 16.18610438796213")
    else:
        parts.append("最小发动机转矩指令 = " + _one(_v))
    # Fuel lower heating value, LHV：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuel lower heating value, LHV")
    if _v in (None, ''):
        parts.append("燃料低热值 = 46000000")
    else:
        parts.append("燃料低热值 = " + _one(_v))
    # Engine idle speed, N_idle：要填值或数据，取实例值或占位符
    _v = _get(values, "Engine idle speed, N_idle")
    if _v in (None, ''):
        parts.append("发动机怠速转速 = 750")
    else:
        parts.append("发动机怠速转速 = " + _one(_v))
    # Battery state-of-charge breakpoints, SOC_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Battery state-of-charge breakpoints, SOC_bpt")
    if _v in (None, ''):
        parts.append("电池荷电状态断点 = [0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1]")
    else:
        parts.append("电池荷电状态断点 = " + _one(_v))
    # Battery charge limit table, ChrgLmt：要填值或数据，取实例值或占位符
    _v = _get(values, "Battery charge limit table, ChrgLmt")
    if _v in (None, ''):
        parts.append("电池充电限值表 = [1 1 1 1 1 1 1 0.9 0.7 0.5 0]")
    else:
        parts.append("电池充电限值表 = " + _one(_v))
    # Battery discharge limit table, DischrgLmt：要填值或数据，取实例值或占位符
    _v = _get(values, "Battery discharge limit table, DischrgLmt")
    if _v in (None, ''):
        parts.append("电池放电限值表 = [0 0.5 0.7 0.9 1 1 1 1 1 1 1]")
    else:
        parts.append("电池放电限值表 = " + _one(_v))
    # Maximum battery current, BattCurrMax：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum battery current, BattCurrMax")
    if _v in (None, ''):
        parts.append("最大电池电流 = 150")
    else:
        parts.append("最大电池电流 = " + _one(_v))
    # DC/DC converter efficiency, eta_dcdc：要填值或数据，取实例值或占位符
    _v = _get(values, "DC/DC converter efficiency, eta_dcdc")
    if _v in (None, ''):
        parts.append("DC/DC 变换器效率 = 1")
    else:
        parts.append("DC/DC 变换器效率 = " + _one(_v))
    # Maximum battery charge power, BattChrgPwrMax：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum battery charge power, BattChrgPwrMax")
    if _v in (None, ''):
        parts.append("最大电池充电功率 = -30000")
    else:
        parts.append("最大电池充电功率 = " + _one(_v))
    # Maximum battery discharge power, BattDischrgPwrMax：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum battery discharge power, BattDischrgPwrMax")
    if _v in (None, ''):
        parts.append("最大电池放电功率 = 46000")
    else:
        parts.append("最大电池放电功率 = " + _one(_v))
    # Motor maximum torque table, f_tmtr_max：要填值或数据，取实例值或占位符
    _v = _get(values, "Motor maximum torque table, f_tmtr_max")
    if _v not in (None, ''):
        parts.append("电机最大转矩表 vector = " + _one(_v))
    # Motor speed breakpoints, f_mtr_w_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Motor speed breakpoints, f_mtr_w_bpt")
    if _v not in (None, ''):
        parts.append("电机转速断点 vector = " + _one(_v))
    # Motor torque breakpoints, f_mtr_t_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Motor torque breakpoints, f_mtr_t_bpt")
    if _v not in (None, ''):
        parts.append("电机转矩断点 vector = " + _one(_v))
    # Motor efficiency map, f_mtr_eta：要填值或数据，取实例值或占位符
    _v = _get(values, "Motor efficiency map, f_mtr_eta")
    if _v not in (None, ''):
        parts.append("电机效率映射表 array = " + _one(_v))
    # Number of motor torque calculation points, Ngrid：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of motor torque calculation points, Ngrid")
    if _v in (None, ''):
        parts.append("电机转矩计算点数 = 200")
    else:
        parts.append("电机转矩计算点数 = " + _one(_v))
    # P0 belt ratio, N_P0：要填值或数据，取实例值或占位符
    _v = _get(values, "P0 belt ratio, N_P0")
    if _v in (None, ''):
        parts.append("P0 皮带传动比 = 3")
    else:
        parts.append("P0 皮带传动比 = " + _one(_v))
    # ECMS weighting factor, ECMS_s：要填值或数据，取实例值或占位符
    _v = _get(values, "ECMS weighting factor, ECMS_s")
    if _v in (None, ''):
        parts.append("ECMS 加权因子 = 3.385")
    else:
        parts.append("ECMS 加权因子 = " + _one(_v))
    # Penalty factor power, a：要填值或数据，取实例值或占位符
    _v = _get(values, "Penalty factor power, a")
    if _v in (None, ''):
        parts.append("惩罚因子幂 = 3")
    else:
        parts.append("惩罚因子幂 = " + _one(_v))
    # Adaptive ECMS proportional gain, ECMS_Kp：要填值或数据，取实例值或占位符
    _v = _get(values, "Adaptive ECMS proportional gain, ECMS_Kp")
    if _v in (None, ''):
        parts.append("自适应 = ECMS 比例增益 0")
    else:
        parts.append("自适应 = " + _one(_v))
    # Adaptive ECMS integral gain, ECMS_Ki：要填值或数据，取实例值或占位符
    _v = _get(values, "Adaptive ECMS integral gain, ECMS_Ki")
    if _v in (None, ''):
        parts.append("自适应 = ECMS 积分增益 0")
    else:
        parts.append("自适应 = " + _one(_v))
    # Constraint penalty factor, PenaltyFctr：要填值或数据，取实例值或占位符
    _v = _get(values, "Constraint penalty factor, PenaltyFctr")
    if _v in (None, ''):
        parts.append("约束惩罚因子 = 10000000")
    else:
        parts.append("约束惩罚因子 = " + _one(_v))
    # Target battery state-of-charge, SOCTrgt：要填值或数据，取实例值或占位符
    _v = _get(values, "Target battery state-of-charge, SOCTrgt")
    if _v in (None, ''):
        parts.append("目标电池荷电状态 = 60")
    else:
        parts.append("目标电池荷电状态 = " + _one(_v))
    # Minimum battery state-of-charge, SOCmin：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum battery state-of-charge, SOCmin")
    if _v in (None, ''):
        parts.append("最小电池荷电状态 = 40")
    else:
        parts.append("最小电池荷电状态 = " + _one(_v))
    # Maximum battery state-of-charge, SOCmax：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum battery state-of-charge, SOCmax")
    if _v in (None, ''):
        parts.append("最大电池荷电状态 = 80")
    else:
        parts.append("最大电池荷电状态 = " + _one(_v))

