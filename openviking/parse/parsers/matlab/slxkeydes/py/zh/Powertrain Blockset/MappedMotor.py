# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Propulsion/Electric Motors and Inverters/Mapped_Motor.md
"""块描述：MappedMotor（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "MappedMotor"
TITLE = "Mapped Motor"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Electric Motors and Inverters/Mapped_Motor.md",
    "Vehicle Dynamics Blockset/Powertrain/Propulsion/Mapped_Motor.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "以转矩控制模式运行的映射电机和驱动电子设备"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Mapped Motor 模块实现以转矩控制模式运行的映射电机和驱动电子设备。输出转矩跟踪转矩参考需求，同时包含电机与电机驱动组合的时间常数。当您不知道电机的详细物理参数时，可使用该模块进行快速系统级仿真，例如用于电机功率和转矩权衡研究。根据您的需求，可以使用具有不同详细程度的映射表。 您可以指定： 端口配置 — 输入转矩或电机轴转速、电气转矩范围 — 通过转矩-转速包络、最大电机功率和转矩，或转矩-转速-电压包络进行参数化。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("BattVolt", "input", "电池电压 scalar"),
    ("TrqCmd", "input", "指令电机转矩 scalar"),
    ("LdTrq", "input", "电机负载转矩 scalar"),
    ("MtrSpd", "input", "电机输出轴转速 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("BattCurr", "output", "电池电流 scalar"),
    ("MtrTrq", "output", "电机转矩 scalar"),
    ("MtrSpd", "output", "电机轴转速 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Port configuration", "Port configuration", "端口配置", "choice", "Torque"),
    ("Import Torque Limits Calibration", "Import Torque Limits Calibration", "直接导入转矩限制校准表的方法 selection", "value", None),
    ("Calibrate Maps", "Calibrate Maps", "使用实测数据校准损耗表的方法 selection", "value", None),
    ("Import Loss Calibration", "Import Loss Calibration", "直接导入损耗校准表的方法 selection", "value", None),
    ("Import Efficiency Calibration", "Import Efficiency Calibration", "直接导入效率校准表的方法 selection", "value", None),
    ("Parameterized by", "Parameterized by", "转矩包络的参数化方法", "choice", "Tabulated torque-speed envelope"),
    ("Speed breakpoints for maximum torque, w_t", "Speed breakpoints for maximum torque, w_t", "转速", "value", "[0 375 750 800]"),
    ("Maximum torque values, T_t", "Maximum torque values, T_t", "转矩", "value", "[0.09 0.08 0.07 0]"),
    ("Maximum torque, torque_max", "Maximum torque, torque_max", "转矩", "value", "0.1"),
    ("Maximum power, power_max", "Maximum power, power_max", "功率", "value", "30"),
    ("Torque control time constant, Tc", "Torque control time constant, Tc", "时间常数", "value", "0.02"),
    ("Maximum torque as a function of speed and voltage, Tmax_w_V", "Maximum torque as a function of speed and voltage, Tmax_w_V", "转矩", "value", "[0.09 0.09 0.09;0.08 0.08 0.08;0.07 0.07 0.07;0 0 0]"),
    ("Speed breakpoints for maximum torque, w_Tmax_bp", "Speed breakpoints for maximum torque, w_Tmax_bp", "转速", "value", "[ 0 375 750 800 ]"),
    ("Voltage breakpoints for maximum torque, V_Tmax_bp", "Voltage breakpoints for maximum torque, V_Tmax_bp", "电压", "value", "[ 500 750 900 ]"),
    ("Minimum torque as a function of speed and voltage, Tmin_w_V", "Minimum torque as a function of speed and voltage, Tmin_w_V", "转矩", "value", "[-0.09 -0.09 -0.09;-0.08 -0.08 -0.08;-0.07 -0.07 -0.07;0 0 0]"),
    ("Speed breakpoints for minimum torque, w_Tmin_bp", "Speed breakpoints for minimum torque, w_Tmin_bp", "转速", "value", "[ 0 375 750 800 ]"),
    ("Voltage breakpoints for minimum torque, V_Tmin_bp", "Voltage breakpoints for minimum torque, V_Tmin_bp", "电压", "value", "[ 500 750 900 ]"),
    ("Parameterize losses by", "Parameterize losses by", "电气损耗的参数化方法", "value", "Single efficiency measurement"),
    ("Motor and drive overall efficiency, eff", "Motor and drive overall efficiency, eff", "电机和电机驱动器的组合效率 η 0，在效率设定点处测量，以百分比表示", "value", "100"),
    ("Speed at which efficiency is measured, w_eff", "Speed at which efficiency is measured, w_eff", "速度", "value", "375"),
    ("Torque at which efficiency is measured, T_eff", "Torque at which efficiency is measured, T_eff", "转矩", "value", "0.08"),
    ("Iron losses, Piron", "Iron losses, Piron", "功率", "value", "0"),
    ("Fixed losses independent of torque and speed, Pbase", "Fixed losses independent of torque and speed, Pbase", "功率", "value", "0"),
    ("Speed breakpoints for losses, w_eff_bp", "Speed breakpoints for losses, w_eff_bp", "断点", "value", "[-800 -400 0 400 800]"),
    ("Torque breakpoints for losses, T_eff_bp", "Torque breakpoints for losses, T_eff_bp", "断点", "value", "[0 0.03 0.06 0.09]"),
    ("Temperature breakpoints for losses, Temp_eff_bp", "Temperature breakpoints for losses, Temp_eff_bp", "断点", "value", "[233.15 293.15 373.15]"),
    ("Voltage breakpoints for losses, V_eff_bp", "Voltage breakpoints for losses, V_eff_bp", "断点", "value", "[500 700 900]"),
    ("Loss table, losses_table", "Loss table, losses_table", "二维查找表 M -by- N matrix", "value", None),
    ("Loss table, losses_table_3d", "Loss table, losses_table_3d", "3-D 查找表 M -by- N -by- L array", "value", None),
    ("Loss table, losses_table_4d", "Loss table, losses_table_4d", "4-D 查找表 N -by- M -by- K -by- L array", "value", None),
    ("Efficiency table, efficiency_table", "Efficiency table, efficiency_table", "二维查找表 M -by- N matrix", "value", None),
    ("Efficiency table, efficiency_table_3d", "Efficiency table, efficiency_table_3d", "3-D 查找表 M -by- N -by- L array", "value", None),
    ("Efficiency table, efficiency_table_4d", "Efficiency table, efficiency_table_4d", "4-D 查找表 N -by- M -by- K -by- L array", "value", None),
    ("Rotor inertia, J", "Rotor inertia, J", "惯性", "value", "5e-6"),
    ("Rotor damping, b", "Rotor damping, b", "阻尼", "value", "1e-5"),
    ("Initial rotor speed, omega_o", "Initial rotor speed, omega_o", "速度", "value", "0"),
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
    # Port configuration：选择量，按文档取值分支
    _v = _get(values, "Port configuration")
    if _v is None:
        parts.append("端口配置 = Torque")
    elif _same(_v, "Torque"):
        parts.append("端口配置 = Torque")
    elif _same(_v, "Speed"):
        parts.append("端口配置 = Speed")
    else:
        parts.append("端口配置 = " + _one(_v))
    # Import Torque Limits Calibration：要填值或数据，取实例值或占位符
    _v = _get(values, "Import Torque Limits Calibration")
    if _v not in (None, ''):
        parts.append("直接导入转矩限制校准表的方法 selection = " + _one(_v))
    # Calibrate Maps：要填值或数据，取实例值或占位符
    _v = _get(values, "Calibrate Maps")
    if _v not in (None, ''):
        parts.append("使用实测数据校准损耗表的方法 selection = " + _one(_v))
    # Import Loss Calibration：要填值或数据，取实例值或占位符
    _v = _get(values, "Import Loss Calibration")
    if _v not in (None, ''):
        parts.append("直接导入损耗校准表的方法 selection = " + _one(_v))
    # Import Efficiency Calibration：要填值或数据，取实例值或占位符
    _v = _get(values, "Import Efficiency Calibration")
    if _v not in (None, ''):
        parts.append("直接导入效率校准表的方法 selection = " + _one(_v))
    # Parameterized by：选择量，按文档取值分支
    _v = _get(values, "Parameterized by")
    if _v is None:
        parts.append("转矩包络的参数化方法 = Tabulated torque-speed envelope")
    elif _same(_v, "Tabulated torque-speed envelope"):
        parts.append("转矩包络的参数化方法 = Tabulated torque-speed envelope")
    elif _same(_v, "Maximum torque and power"):
        parts.append("转矩包络的参数化方法 = Maximum torque and power")
    elif _same(_v, "Tabulated torque-speed-voltage envelope"):
        parts.append("转矩包络的参数化方法 = Tabulated torque-speed-voltage envelope")
    else:
        parts.append("转矩包络的参数化方法 = " + _one(_v))
    # Speed breakpoints for maximum torque, w_t：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints for maximum torque, w_t")
    if _v in (None, ''):
        parts.append("转速 = [0 375 750 800]")
    else:
        parts.append("转速 = " + _one(_v))
    # Maximum torque values, T_t：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum torque values, T_t")
    if _v in (None, ''):
        parts.append("转矩 = [0.09 0.08 0.07 0]")
    else:
        parts.append("转矩 = " + _one(_v))
    # Maximum torque, torque_max：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum torque, torque_max")
    if _v in (None, ''):
        parts.append("转矩 = 0.1")
    else:
        parts.append("转矩 = " + _one(_v))
    # Maximum power, power_max：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum power, power_max")
    if _v in (None, ''):
        parts.append("功率 = 30")
    else:
        parts.append("功率 = " + _one(_v))
    # Torque control time constant, Tc：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque control time constant, Tc")
    if _v in (None, ''):
        parts.append("时间常数 = 0.02")
    else:
        parts.append("时间常数 = " + _one(_v))
    # Maximum torque as a function of speed and voltage, Tmax_w_V：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum torque as a function of speed and voltage, Tmax_w_V")
    if _v in (None, ''):
        parts.append("转矩 = [0.09 0.09 0.09;0.08 0.08 0.08;0.07 0.07 0.07;0 0 0]")
    else:
        parts.append("转矩 = " + _one(_v))
    # Speed breakpoints for maximum torque, w_Tmax_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints for maximum torque, w_Tmax_bp")
    if _v in (None, ''):
        parts.append("转速 = [ 0 375 750 800 ]")
    else:
        parts.append("转速 = " + _one(_v))
    # Voltage breakpoints for maximum torque, V_Tmax_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage breakpoints for maximum torque, V_Tmax_bp")
    if _v in (None, ''):
        parts.append("电压 = [ 500 750 900 ]")
    else:
        parts.append("电压 = " + _one(_v))
    # Minimum torque as a function of speed and voltage, Tmin_w_V：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum torque as a function of speed and voltage, Tmin_w_V")
    if _v in (None, ''):
        parts.append("转矩 = [-0.09 -0.09 -0.09;-0.08 -0.08 -0.08;-0.07 -0.07 -0.07;0 0 0]")
    else:
        parts.append("转矩 = " + _one(_v))
    # Speed breakpoints for minimum torque, w_Tmin_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints for minimum torque, w_Tmin_bp")
    if _v in (None, ''):
        parts.append("转速 = [ 0 375 750 800 ]")
    else:
        parts.append("转速 = " + _one(_v))
    # Voltage breakpoints for minimum torque, V_Tmin_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage breakpoints for minimum torque, V_Tmin_bp")
    if _v in (None, ''):
        parts.append("电压 = [ 500 750 900 ]")
    else:
        parts.append("电压 = " + _one(_v))
    # Parameterize losses by：要填值或数据，取实例值或占位符
    _v = _get(values, "Parameterize losses by")
    if _v in (None, ''):
        parts.append("电气损耗的参数化方法 = Single efficiency measurement")
    else:
        parts.append("电气损耗的参数化方法 = " + _one(_v))
    # Motor and drive overall efficiency, eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Motor and drive overall efficiency, eff")
    if _v in (None, ''):
        parts.append("电机和电机驱动器的组合效率 η 0，在效率设定点处测量，以百分比表示 = 100")
    else:
        parts.append("电机和电机驱动器的组合效率 η 0，在效率设定点处测量，以百分比表示 = " + _one(_v))
    # Speed at which efficiency is measured, w_eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed at which efficiency is measured, w_eff")
    if _v in (None, ''):
        parts.append("速度 = 375")
    else:
        parts.append("速度 = " + _one(_v))
    # Torque at which efficiency is measured, T_eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque at which efficiency is measured, T_eff")
    if _v in (None, ''):
        parts.append("转矩 = 0.08")
    else:
        parts.append("转矩 = " + _one(_v))
    # Iron losses, Piron：要填值或数据，取实例值或占位符
    _v = _get(values, "Iron losses, Piron")
    if _v in (None, ''):
        parts.append("功率 = 0")
    else:
        parts.append("功率 = " + _one(_v))
    # Fixed losses independent of torque and speed, Pbase：要填值或数据，取实例值或占位符
    _v = _get(values, "Fixed losses independent of torque and speed, Pbase")
    if _v in (None, ''):
        parts.append("功率 = 0")
    else:
        parts.append("功率 = " + _one(_v))
    # Speed breakpoints for losses, w_eff_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed breakpoints for losses, w_eff_bp")
    if _v in (None, ''):
        parts.append("断点 = [-800 -400 0 400 800]")
    else:
        parts.append("断点 = " + _one(_v))
    # Torque breakpoints for losses, T_eff_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque breakpoints for losses, T_eff_bp")
    if _v in (None, ''):
        parts.append("断点 = [0 0.03 0.06 0.09]")
    else:
        parts.append("断点 = " + _one(_v))
    # Temperature breakpoints for losses, Temp_eff_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Temperature breakpoints for losses, Temp_eff_bp")
    if _v in (None, ''):
        parts.append("断点 = [233.15 293.15 373.15]")
    else:
        parts.append("断点 = " + _one(_v))
    # Voltage breakpoints for losses, V_eff_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage breakpoints for losses, V_eff_bp")
    if _v in (None, ''):
        parts.append("断点 = [500 700 900]")
    else:
        parts.append("断点 = " + _one(_v))
    # Loss table, losses_table：要填值或数据，取实例值或占位符
    _v = _get(values, "Loss table, losses_table")
    if _v not in (None, ''):
        parts.append("二维查找表 M -by- N matrix = " + _one(_v))
    # Loss table, losses_table_3d：要填值或数据，取实例值或占位符
    _v = _get(values, "Loss table, losses_table_3d")
    if _v not in (None, ''):
        parts.append("3-D 查找表 M -by- N -by- L array = " + _one(_v))
    # Loss table, losses_table_4d：要填值或数据，取实例值或占位符
    _v = _get(values, "Loss table, losses_table_4d")
    if _v not in (None, ''):
        parts.append("4-D 查找表 N -by- M -by- K -by- L array = " + _one(_v))
    # Efficiency table, efficiency_table：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency table, efficiency_table")
    if _v not in (None, ''):
        parts.append("二维查找表 M -by- N matrix = " + _one(_v))
    # Efficiency table, efficiency_table_3d：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency table, efficiency_table_3d")
    if _v not in (None, ''):
        parts.append("3-D 查找表 M -by- N -by- L array = " + _one(_v))
    # Efficiency table, efficiency_table_4d：要填值或数据，取实例值或占位符
    _v = _get(values, "Efficiency table, efficiency_table_4d")
    if _v not in (None, ''):
        parts.append("4-D 查找表 N -by- M -by- K -by- L array = " + _one(_v))
    # Rotor inertia, J：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotor inertia, J")
    if _v in (None, ''):
        parts.append("惯性 = 5e-6")
    else:
        parts.append("惯性 = " + _one(_v))
    # Rotor damping, b：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotor damping, b")
    if _v in (None, ''):
        parts.append("阻尼 = 1e-5")
    else:
        parts.append("阻尼 = " + _one(_v))
    # Initial rotor speed, omega_o：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial rotor speed, omega_o")
    if _v in (None, ''):
        parts.append("速度 = 0")
    else:
        parts.append("速度 = " + _one(_v))

