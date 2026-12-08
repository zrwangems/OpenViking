# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Controls/Controllers/I_F_Controller.md
"""块描述：I-F Controller（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "I-F Controller"
TITLE = "I-F Controller"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Controls/Controllers/I_F_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "为三相永磁同步电机实现 I-F 控制"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "I-F Controller 模块为三相永磁同步电机 (PMSM) 实现基于 I-F 控制的无传感器启动算法。 与 VbyF Controller 模块类似，I-F Controller 模块可实现无传感器电机启动，但 I-F Controller 可在电机中产生更高的启动转矩。 该模块计算 PMSM 的 d 轴和 q 轴参考电流以及参考电角度位置。它接受电角度位置、q 轴电流以及参考机械速度和实际机械速度作为输入。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Enable", "input", "启用模块算法的选项 scalar"),
    ("θ e", "input", "电机电角度位置 scalar"),
    ("ω m ref", "input", "参考电机机械速度 scalar"),
    ("ω m", "input", "电机机械速度 scalar"),
    ("I q", "input", "Q 轴定子电流 scalar"),
    ("V q", "input", "Q 轴定子电压 scalar"),
    ("ParameterBus", "input", "I-F 控制器的计算参数 bus"),
    ("I d ref", "output", "参考 d 轴电流 scalar"),
    ("I q ref", "output", "参考 q 轴电流 scalar"),
    ("θ e ref", "output", "生成的电机参考电气位置 scalar"),
    ("Status", "output", "I-F 控制状态 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Enable speed damping", "Enable speed damping", "用于使模块应用速度振荡阻尼补偿的选项", "toggle", "off"),
    ("Use input port for computed parameters (run-time motor swap)", "Use input port for computed parameters (run-time motor swap)", "用于使输入端口能够接受计算参数的选项", "toggle", "off"),
    ("Number of pole pairs", "Number of pole pairs", "电机中可用的极对数", "value", "4"),
    ("Position unit", "Position unit", "电气位置的单位", "choice", "Degrees"),
    ("Speed unit", "Speed unit", "速度输入的单位", "choice", "Degrees/Sec"),
    ("Per unit speed (RPM)", "Per unit speed (RPM)", "一个标幺值对应的速度", "value", "6000"),
    ("Current unit", "Current unit", "电机电流的单位", "choice", "SI unit"),
    ("Base current (A)", "Base current (A)", "一个标幺值对应的额定电流", "value", "21.4286"),
    ("Discrete step size (s)", "Discrete step size (s)", "连续模块执行之间的时间间隔", "value", "50e-6"),
    ("Speed to exit I-F controller (RPM), ω1", "Speed to exit I-F controller (RPM), ω1", "电机启动后", "value", "(after motor starts) at which I-F control stops 410.7"),
    ("Speed to re-enter I-F controller (RPM), ω2", "Speed to re-enter I-F controller (RPM), ω2", "重新进入", "value", "I-F control 287.49"),
    ("Maximum current (A), Imax", "Maximum current (A), Imax", "I-F 控制期间的最大电机电流", "value", "I-F control 6.39"),
    ("Maximum rate of speed change (RPM/s)", "Maximum rate of speed change (RPM/s)", "I-F 控制期间的最大速度变化率", "value", "I-F control 960"),
    ("Maximum current decay rate (A/s)", "Maximum current decay rate (A/s)", "I-F 控制期间的最大电流衰减率", "value", "I-F control 111.8250"),
    ("Idle time (s)", "Idle time (s)", "速度和电流保持恒定的时间", "value", "1"),
    ("Minimum allowed position error for transition (rad)", "Minimum allowed position error for transition (rad)", "闭环切换的阈值误差", "value", "0.1745"),
    ("Voltage unit", "Voltage unit", "定子电压的单位", "choice", "SI unit"),
    ("Base voltage (V)", "Base voltage (V)", "一个标幺值对应的额定电压", "value", "13.8564"),
    ("Damping coefficient, ζ", "Damping coefficient, ζ", "速度振荡阻尼系数值", "value", "2.6172"),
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
    # Enable speed damping：开关量，if/else 分支
    _v = _get(values, "Enable speed damping")
    if _v is None:
        parts.append("用于使模块应用速度振荡阻尼补偿的选项 = 关")
    elif _on(_v):
        parts.append("用于使模块应用速度振荡阻尼补偿的选项 = 开")
    else:
        parts.append("用于使模块应用速度振荡阻尼补偿的选项 = 关")
    # Use input port for computed parameters (run-time motor swap)：开关量，if/else 分支
    _v = _get(values, "Use input port for computed parameters (run-time motor swap)")
    if _v is None:
        parts.append("用于使输入端口能够接受计算参数的选项 = 关")
    elif _on(_v):
        parts.append("用于使输入端口能够接受计算参数的选项 = 开")
    else:
        parts.append("用于使输入端口能够接受计算参数的选项 = 关")
    # Number of pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("电机中可用的极对数 = 4")
    else:
        parts.append("电机中可用的极对数 = " + _one(_v))
    # Position unit：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("电气位置的单位 = Degrees")
    elif _same(_v, "Degrees"):
        parts.append("电气位置的单位 = Degrees")
    elif _same(_v, "Radians"):
        parts.append("电气位置的单位 = Radians")
    elif _same(_v, "Per-unit"):
        parts.append("电气位置的单位 = Per-unit")
    else:
        parts.append("电气位置的单位 = " + _one(_v))
    # Speed unit：选择量，按文档取值分支
    _v = _get(values, "Speed unit")
    if _v is None:
        parts.append("速度输入的单位 = Degrees/Sec")
    elif _same(_v, "Degrees/Sec"):
        parts.append("速度输入的单位 = Degrees/Sec")
    elif _same(_v, "Radians/Sec"):
        parts.append("速度输入的单位 = Radians/Sec")
    elif _same(_v, "RPM"):
        parts.append("速度输入的单位 = RPM")
    elif _same(_v, "Per-unit"):
        parts.append("速度输入的单位 = Per-unit")
    else:
        parts.append("速度输入的单位 = " + _one(_v))
    # Per unit speed (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Per unit speed (RPM)")
    if _v in (None, ''):
        parts.append("一个标幺值对应的速度 = 6000")
    else:
        parts.append("一个标幺值对应的速度 = " + _one(_v))
    # Current unit：选择量，按文档取值分支
    _v = _get(values, "Current unit")
    if _v is None:
        parts.append("电机电流的单位 = SI unit")
    elif _same(_v, "SI unit"):
        parts.append("电机电流的单位 = SI unit")
    elif _same(_v, "Per-unit"):
        parts.append("电机电流的单位 = Per-unit")
    else:
        parts.append("电机电流的单位 = " + _one(_v))
    # Base current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base current (A)")
    if _v in (None, ''):
        parts.append("一个标幺值对应的额定电流 = 21.4286")
    else:
        parts.append("一个标幺值对应的额定电流 = " + _one(_v))
    # Discrete step size (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("连续模块执行之间的时间间隔 = 50e-6")
    else:
        parts.append("连续模块执行之间的时间间隔 = " + _one(_v))
    # Speed to exit I-F controller (RPM), ω1：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed to exit I-F controller (RPM), ω1")
    if _v in (None, ''):
        parts.append("电机启动后 = I-F 控制停止时的速度 410.7")
    else:
        parts.append("电机启动后 = " + _one(_v))
    # Speed to re-enter I-F controller (RPM), ω2：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed to re-enter I-F controller (RPM), ω2")
    if _v in (None, ''):
        parts.append("重新进入 = I-F 控制所需的速度 287.49")
    else:
        parts.append("重新进入 = " + _one(_v))
    # Maximum current (A), Imax：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum current (A), Imax")
    if _v in (None, ''):
        parts.append("I-F 控制期间的最大电机电流 = 6.39")
    else:
        parts.append("I-F 控制期间的最大电机电流 = " + _one(_v))
    # Maximum rate of speed change (RPM/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum rate of speed change (RPM/s)")
    if _v in (None, ''):
        parts.append("I-F 控制期间的最大速度变化率 = 960")
    else:
        parts.append("I-F 控制期间的最大速度变化率 = " + _one(_v))
    # Maximum current decay rate (A/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum current decay rate (A/s)")
    if _v in (None, ''):
        parts.append("I-F 控制期间的最大电流衰减率 = 111.8250")
    else:
        parts.append("I-F 控制期间的最大电流衰减率 = " + _one(_v))
    # Idle time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Idle time (s)")
    if _v in (None, ''):
        parts.append("速度和电流保持恒定的时间 = 1")
    else:
        parts.append("速度和电流保持恒定的时间 = " + _one(_v))
    # Minimum allowed position error for transition (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum allowed position error for transition (rad)")
    if _v in (None, ''):
        parts.append("闭环切换的阈值误差 = 0.1745")
    else:
        parts.append("闭环切换的阈值误差 = " + _one(_v))
    # Voltage unit：选择量，按文档取值分支
    _v = _get(values, "Voltage unit")
    if _v is None:
        parts.append("定子电压的单位 = SI unit")
    elif _same(_v, "SI unit"):
        parts.append("定子电压的单位 = SI unit")
    elif _same(_v, "Per-unit"):
        parts.append("定子电压的单位 = Per-unit")
    else:
        parts.append("定子电压的单位 = " + _one(_v))
    # Base voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Base voltage (V)")
    if _v in (None, ''):
        parts.append("一个标幺值对应的额定电压 = 13.8564")
    else:
        parts.append("一个标幺值对应的额定电压 = " + _one(_v))
    # Damping coefficient, ζ：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping coefficient, ζ")
    if _v in (None, ''):
        parts.append("速度振荡阻尼系数值 = 2.6172")
    else:
        parts.append("速度振荡阻尼系数值 = " + _one(_v))

