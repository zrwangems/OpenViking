# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Propulsion/Electric Motors and Inverters/Three_Phase_Voltage_Source_Inverter.md
"""块描述：Three-Phase Voltage Source Inverter（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Three-Phase Voltage Source Inverter"
TITLE = "Three-Phase Voltage Source Inverter"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Electric Motors and Inverters/Three_Phase_Voltage_Source_Inverter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "三相电压源逆变器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "三相电压源逆变器模块实现一个三相电压源逆变器，为平衡三相负载生成中性点电压指令。为连续矢量调制或逆变器开关输入信号配置电压开关函数。您可以将该模块集成到闭环模型中，以仿真功率逆变器。该模块控制理想开关状态。 要启用适用于限制内存的代码生成目标的功率损耗计算，请选择 Enable memory optimized 2D LUT。点击 Calibrate Maps，以将逆变器功率损耗查找表虚拟标定为电机转矩和电机转速的函数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("PhaseVoltCmd", "input", "a、b、c 相对中性点电压指令 1 -by- 3 array"),
    ("SwitchCmd", "input", "开关指令 1 -by- 3 array"),
    ("BusVolt", "input", "电源总线电压 bus"),
    ("PhaseCurr", "input", "a、b、c 相电流 1 -by- 3 array"),
    ("MtrTrq", "input", "电机转矩 scalar"),
    ("MtrSpd", "input", "电机转速 scalar"),
    ("InvrtrTemp", "input", "逆变器工作温度 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("PhaseVolt", "output", "a、b、c 相线对中性点电压 1 -by- 3 array"),
    ("BusCurr", "output", "电源总线电流 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input inverter temperature", "Input inverter temperature", "创建输入端口", "toggle", "off"),
    ("Enable memory optimized 2D LUT", "Enable memory optimized 2D LUT", "选择", "toggle", "off"),
    ("Calibrate Maps", "Calibrate Maps", "使用测量数据校准表 selection", "value", None),
    ("Switching voltage function", "Switching voltage function", "选择", "choice", "Commanded phase voltage"),
    ("Breakpoints for speeds (w), w_eff_bp", "Breakpoints for speeds (w), w_eff_bp", "速度断点", "value", "[-1000 -500 0 500 1000]"),
    ("Resample storage size for w_eff_bp, n1", "Resample storage size for w_eff_bp, n1", "转速位数", "value", "128"),
    ("Breakpoints for load input (T), T_eff_bp", "Breakpoints for load input (T), T_eff_bp", "扭矩断点", "value", "[-200 -100 0 100 200]"),
    ("Resample storage size for T_eff_bp, n2", "Resample storage size for T_eff_bp, n2", "转矩位数", "value", "128"),
    ("Breakpoints for temperature input, Temp_eff_bp", "Breakpoints for temperature input, Temp_eff_bp", "温度断点", "value", "[213.15 293.15 373.15]"),
    ("Corresponding power loss, ploss_table", "Corresponding power loss, ploss_table", "二维查找表", "value", "[1 0.999 0.989 0.997 0.996;0.995 0.994 0.993 0.992 0.991;0.990 0.989 0.988 0.987 0.986;0.985 0.984 0.983 0.982 0.981;0.980 0.979 0.978 0.977 0.976]"),
    ("Corresponding power loss, ploss_table_3d", "Corresponding power loss, ploss_table_3d", "三维查找表 M -by- N -by- L array", "value", None),
    ("w_eff_bp max endpoint, u1max", "w_eff_bp max endpoint, u1max", "速度断点", "value", "1000"),
    ("w_eff_bp min endpoint, u1min", "w_eff_bp min endpoint, u1min", "速度断点", "value", "-1000"),
    ("T_eff_bp max endpoint, u2max", "T_eff_bp max endpoint, u2max", "转矩断点", "value", "200"),
    ("T_eff_bp min endpoint, u2min", "T_eff_bp min endpoint, u2min", "转矩断点", "value", "-200"),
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
    # Input inverter temperature：开关量，if/else 分支
    _v = _get(values, "Input inverter temperature")
    if _v is None:
        parts.append("创建输入端口 = 关")
    elif _on(_v):
        parts.append("创建输入端口 = 开")
    else:
        parts.append("创建输入端口 = 关")
    # Enable memory optimized 2D LUT：开关量，if/else 分支
    _v = _get(values, "Enable memory optimized 2D LUT")
    if _v is None:
        parts.append("选择 = 关")
    elif _on(_v):
        parts.append("选择 = 开")
    else:
        parts.append("选择 = 关")
    # Calibrate Maps：要填值或数据，取实例值或占位符
    _v = _get(values, "Calibrate Maps")
    if _v not in (None, ''):
        parts.append("使用测量数据校准表 selection = " + _one(_v))
    # Switching voltage function：选择量，按文档取值分支
    _v = _get(values, "Switching voltage function")
    if _v is None:
        parts.append("选择 = Commanded phase voltage")
    elif _same(_v, "Commanded phase voltage"):
        parts.append("选择 = Commanded phase voltage")
    elif _same(_v, "Switch inputs"):
        parts.append("选择 = Switch inputs")
    else:
        parts.append("选择 = " + _one(_v))
    # Breakpoints for speeds (w), w_eff_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints for speeds (w), w_eff_bp")
    if _v in (None, ''):
        parts.append("速度断点 = [-1000 -500 0 500 1000]")
    else:
        parts.append("速度断点 = " + _one(_v))
    # Resample storage size for w_eff_bp, n1：要填值或数据，取实例值或占位符
    _v = _get(values, "Resample storage size for w_eff_bp, n1")
    if _v in (None, ''):
        parts.append("转速位数 = 128")
    else:
        parts.append("转速位数 = " + _one(_v))
    # Breakpoints for load input (T), T_eff_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints for load input (T), T_eff_bp")
    if _v in (None, ''):
        parts.append("扭矩断点 = [-200 -100 0 100 200]")
    else:
        parts.append("扭矩断点 = " + _one(_v))
    # Resample storage size for T_eff_bp, n2：要填值或数据，取实例值或占位符
    _v = _get(values, "Resample storage size for T_eff_bp, n2")
    if _v in (None, ''):
        parts.append("转矩位数 = 128")
    else:
        parts.append("转矩位数 = " + _one(_v))
    # Breakpoints for temperature input, Temp_eff_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints for temperature input, Temp_eff_bp")
    if _v in (None, ''):
        parts.append("温度断点 = [213.15 293.15 373.15]")
    else:
        parts.append("温度断点 = " + _one(_v))
    # Corresponding power loss, ploss_table：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding power loss, ploss_table")
    if _v in (None, ''):
        parts.append("二维查找表 = [1 0.999 0.989 0.997 0.996;0.995 0.994 0.993 0.992 0.991;0.990 0.989 0.988 0.987 0.986;0.985 0.984 0.983 0.982 0.981;0.980 0.979 0.978 0.977 0.976]")
    else:
        parts.append("二维查找表 = " + _one(_v))
    # Corresponding power loss, ploss_table_3d：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding power loss, ploss_table_3d")
    if _v not in (None, ''):
        parts.append("三维查找表 M -by- N -by- L array = " + _one(_v))
    # w_eff_bp max endpoint, u1max：要填值或数据，取实例值或占位符
    _v = _get(values, "w_eff_bp max endpoint, u1max")
    if _v in (None, ''):
        parts.append("速度断点 = 1000")
    else:
        parts.append("速度断点 = " + _one(_v))
    # w_eff_bp min endpoint, u1min：要填值或数据，取实例值或占位符
    _v = _get(values, "w_eff_bp min endpoint, u1min")
    if _v in (None, ''):
        parts.append("速度断点 = -1000")
    else:
        parts.append("速度断点 = " + _one(_v))
    # T_eff_bp max endpoint, u2max：要填值或数据，取实例值或占位符
    _v = _get(values, "T_eff_bp max endpoint, u2max")
    if _v in (None, ''):
        parts.append("转矩断点 = 200")
    else:
        parts.append("转矩断点 = " + _one(_v))
    # T_eff_bp min endpoint, u2min：要填值或数据，取实例值或占位符
    _v = _get(values, "T_eff_bp min endpoint, u2min")
    if _v in (None, ''):
        parts.append("转矩断点 = -200")
    else:
        parts.append("转矩断点 = " + _one(_v))

