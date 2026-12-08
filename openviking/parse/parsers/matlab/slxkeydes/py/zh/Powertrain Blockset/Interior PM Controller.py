# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Propulsion/Electric Motor Controllers/Interior_PM_Controller.md
"""块描述：Interior PM Controller（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Interior PM Controller"
TITLE = "Interior PM Controller"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Propulsion/Electric Motor Controllers/Interior_PM_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "用于内置式永磁同步电机的基于转矩的磁场定向控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Interior PM Controller 模块为内置式永磁同步电机 (PMSM) 实现基于转矩的磁场定向控制器，并可选配外环速度控制器。内部转矩控制实现最大转矩电流比 (MTPA) 和弱磁策略。您可以指定速度控制或转矩控制类型。 Interior PM Controller 实现速度控制、转矩确定、调节器、变换和电机相关的方程。 下图展示了该模块中的信息流。 该模块实现的方程使用以下变量。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("SpdReq", "input", "转子速度指令 scalar"),
    ("TrqCmd", "input", "扭矩指令 scalar"),
    ("BusVolt", "input", "直流母线电压 scalar"),
    ("PhaseCurrA", "input", "电流 scalar"),
    ("PhaseCurrB", "input", "电流 scalar"),
    ("SpdFdbk", "input", "旋翼转速 scalar"),
    ("PosFdbk", "input", "转子电角度 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("BusCurr", "output", "总线电流 scalar"),
    ("PhaseVolt", "output", "定子端电压 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Control Type", "Control Type", "选择控制 Speed", "choice", "Control"),
    ("Stator resistance, Rs", "Stator resistance, Rs", "电阻", "value", "0.02"),
    ("D-axis inductance, Ld", "D-axis inductance, Ld", "电感", "value", "1.7e-3"),
    ("Q-axis inductance, Lq", "Q-axis inductance, Lq", "电感", "value", "3.2e-3"),
    ("Permanent magnet flux, lambda_pm", "Permanent magnet flux, lambda_pm", "磁链", "value", "0.2205"),
    ("Number of pole pairs, PolePairs", "Number of pole pairs, PolePairs", "极数", "value", "4"),
    ("Physical inertia, viscous damping, static friction, Mechanical", "Physical inertia, viscous damping, static friction, Mechanical", "惯量、阻尼、摩擦", "value", "[0.0027, 4.924e-4, 0]"),
    ("Motor constraint", "Motor constraint", "电机约束 Maximum", "choice", "Torque"),
    ("Maximum current, I_max", "Maximum current, I_max", "电流", "value", "44"),
    ("Maximum torque, T_max", "Maximum torque, T_max", "转矩", "value", "60"),
    ("MTPA table breakpoints, bp", "MTPA table breakpoints, bp", "断点数", "value", "10"),
    ("Calculate MTPA Table Data", "Calculate MTPA Table Data", "派生参数 button", "action", None),
    ("Torque Breakpoints, T_mtpa", "Torque Breakpoints, T_mtpa", "派生", "value", "[0 6.41323967543524 12.8472271930531 19.3221671098192 25.8572437875407 32.4702594835269 39.177408529382 45.9931820911486 52.930379967864 60.0001984561834]"),
    ("D-axis table data, id_mtpa", "D-axis table data, id_mtpa", "派生", "value", "[0 -0.159333276810563 -0.633258709677809 -1.41005695027301 -2.47173666500257 -3.79592548539108 -5.35786489234899 -7.13217478652462 -9.09420364751938 -11.2209236729158]"),
    ("Q-axis table data, iq_mtpa", "Q-axis table data, iq_mtpa", "派生", "value", "[0 4.84224935172196 9.66902512748937 14.4660510262181 19.2212063070062 23.9250934510846 28.5711892538614 33.1556572971289 37.6769488702032 42.1353166357157]"),
    ("D, Q, and max current limits, idq_limits", "D, Q, and max current limits, idq_limits", "派生", "value", "[-11.2210468862948 42.1352838229553 43.6038305205566]"),
    ("Bandwidth of the current regulator, EV_current", "Bandwidth of the current regulator, EV_current", "带宽", "value", "200"),
    ("Sample time for the torque control, Tst", "Sample time for the torque control, Tst", "时间", "value", "5e-5"),
    ("Calculate Current Regulator Gains", "Calculate Current Regulator Gains", "派生参数 button", "action", None),
    ("D-axis proportional gain, Kp_d", "D-axis proportional gain, Kp_d", "派生", "value", "2.1363"),
    ("Q-axis proportional gain, Kp_q", "Q-axis proportional gain, Kp_q", "派生", "value", "4.0212"),
    ("D and Q axis integral gain, Ki", "D and Q axis integral gain, Ki", "派生", "value", "25.1327"),
    ("Bandwidth of the motion controller, EV_motion", "Bandwidth of the motion controller, EV_motion", "带宽", "value", "[20, 4, 0.8]"),
    ("Bandwidth of the state filter, EV_sf", "Bandwidth of the state filter, EV_sf", "带宽", "value", "200"),
    ("Calculate Speed Regulator Gains", "Calculate Speed Regulator Gains", "派生参数 button", "action", None),
    ("Proportional gain, ba", "Proportional gain, ba", "派生", "value", "3.7477"),
    ("Angular gain, Ksa", "Angular gain, Ksa", "派生", "value", "94.0877"),
    ("Rotational gain, Kisa", "Rotational gain, Kisa", "派生", "value", "381.7822"),
    ("Speed regulation time constant, Ksf", "Speed regulation time constant, Ksf", "派生", "value", "1217.9727"),
    ("Inertia compensation, Jcomp", "Inertia compensation, Jcomp", "派生", "value", "0.025"),
    ("Viscous damping compensation, Fv", "Viscous damping compensation, Fv", "派生", "value", "0"),
    ("Static friction, Fs", "Static friction, Fs", "派生", "value", "0"),
    ("Parameterize losses by", "Parameterize losses by", "选择类型", "choice", "Single efficiency measurement"),
    ("Overall inverter efficiency, eff", "Overall inverter efficiency, eff", "常量", "value", "98"),
    ("Vector of speeds (w) for tabulated loss, w_loss_bp", "Vector of speeds (w) for tabulated loss, w_loss_bp", "断点", "value", "[0 200 400 600 800 1000]"),
    ("Vector of torques (T) for tabulated loss, T_loss_bp", "Vector of torques (T) for tabulated loss, T_loss_bp", "断点", "value", "[0 25 50 75 100]"),
    ("Corresponding losses, losses_table", "Corresponding losses, losses_table", "表", "value", "[100 100 100 100 100;100 150 200 250 300;100 200 300 400 500;100 250 400 550 700;100 300 500 700 900;100 350 600 850 1100]"),
    ("Vector of speeds (w) for tabulated efficiency, w_eff_bp", "Vector of speeds (w) for tabulated efficiency, w_eff_bp", "断点", "value", "[200 400 600 800 1000]"),
    ("Vector of torques (T) for tabulated efficiency, T_eff_bp", "Vector of torques (T) for tabulated efficiency, T_eff_bp", "断点", "value", "[25 50 75 100]"),
    ("Corresponding efficiency, efficiency_table", "Corresponding efficiency, efficiency_table", "表", "value", "[96.2 98.1 98.7 99;98.1 99 99.4 99.5;98.7 99.4 99.6 99.7;99 99.5 99.7 99.8;99.2 99.6 99.7 99.8]"),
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
    # Control Type：选择量，按文档取值分支
    _v = _get(values, "Control Type")
    if _v is None:
        parts.append("选择控制 Speed = Control")
    elif _same(_v, "Control"):
        parts.append("选择控制 Speed = Control")
    elif _same(_v, "Torque Control"):
        parts.append("选择控制 Speed = Torque Control")
    else:
        parts.append("选择控制 Speed = " + _one(_v))
    # Stator resistance, Rs：要填值或数据，取实例值或占位符
    _v = _get(values, "Stator resistance, Rs")
    if _v in (None, ''):
        parts.append("电阻 = 0.02")
    else:
        parts.append("电阻 = " + _one(_v))
    # D-axis inductance, Ld：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis inductance, Ld")
    if _v in (None, ''):
        parts.append("电感 = 1.7e-3")
    else:
        parts.append("电感 = " + _one(_v))
    # Q-axis inductance, Lq：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis inductance, Lq")
    if _v in (None, ''):
        parts.append("电感 = 3.2e-3")
    else:
        parts.append("电感 = " + _one(_v))
    # Permanent magnet flux, lambda_pm：要填值或数据，取实例值或占位符
    _v = _get(values, "Permanent magnet flux, lambda_pm")
    if _v in (None, ''):
        parts.append("磁链 = 0.2205")
    else:
        parts.append("磁链 = " + _one(_v))
    # Number of pole pairs, PolePairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs, PolePairs")
    if _v in (None, ''):
        parts.append("极数 = 4")
    else:
        parts.append("极数 = " + _one(_v))
    # Physical inertia, viscous damping, static friction, Mechanical：要填值或数据，取实例值或占位符
    _v = _get(values, "Physical inertia, viscous damping, static friction, Mechanical")
    if _v in (None, ''):
        parts.append("惯量、阻尼、摩擦 = [0.0027, 4.924e-4, 0]")
    else:
        parts.append("惯量、阻尼、摩擦 = " + _one(_v))
    # Motor constraint：选择量，按文档取值分支
    _v = _get(values, "Motor constraint")
    if _v is None:
        parts.append("电机约束 Maximum = Torque")
    elif _same(_v, "Torque"):
        parts.append("电机约束 Maximum = Torque")
    elif _same(_v, "Maximum Current"):
        parts.append("电机约束 Maximum = Maximum Current")
    else:
        parts.append("电机约束 Maximum = " + _one(_v))
    # Maximum current, I_max：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum current, I_max")
    if _v in (None, ''):
        parts.append("电流 = 44")
    else:
        parts.append("电流 = " + _one(_v))
    # Maximum torque, T_max：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum torque, T_max")
    if _v in (None, ''):
        parts.append("转矩 = 60")
    else:
        parts.append("转矩 = " + _one(_v))
    # MTPA table breakpoints, bp：要填值或数据，取实例值或占位符
    _v = _get(values, "MTPA table breakpoints, bp")
    if _v in (None, ''):
        parts.append("断点数 = 10")
    else:
        parts.append("断点数 = " + _one(_v))
    # Calculate MTPA Table Data：按钮型，只有帮助说明
    parts.append("派生参数")
    # Torque Breakpoints, T_mtpa：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque Breakpoints, T_mtpa")
    if _v in (None, ''):
        parts.append("派生 = [0 6.41323967543524 12.8472271930531 19.3221671098192 25.8572437875407 32.4702594835269 39.177408529382 45.9931820911486 52.930379967864 60.0001984561834]")
    else:
        parts.append("派生 = " + _one(_v))
    # D-axis table data, id_mtpa：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis table data, id_mtpa")
    if _v in (None, ''):
        parts.append("派生 = [0 -0.159333276810563 -0.633258709677809 -1.41005695027301 -2.47173666500257 -3.79592548539108 -5.35786489234899 -7.13217478652462 -9.09420364751938 -11.2209236729158]")
    else:
        parts.append("派生 = " + _one(_v))
    # Q-axis table data, iq_mtpa：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis table data, iq_mtpa")
    if _v in (None, ''):
        parts.append("派生 = [0 4.84224935172196 9.66902512748937 14.4660510262181 19.2212063070062 23.9250934510846 28.5711892538614 33.1556572971289 37.6769488702032 42.1353166357157]")
    else:
        parts.append("派生 = " + _one(_v))
    # D, Q, and max current limits, idq_limits：要填值或数据，取实例值或占位符
    _v = _get(values, "D, Q, and max current limits, idq_limits")
    if _v in (None, ''):
        parts.append("派生 = [-11.2210468862948 42.1352838229553 43.6038305205566]")
    else:
        parts.append("派生 = " + _one(_v))
    # Bandwidth of the current regulator, EV_current：要填值或数据，取实例值或占位符
    _v = _get(values, "Bandwidth of the current regulator, EV_current")
    if _v in (None, ''):
        parts.append("带宽 = 200")
    else:
        parts.append("带宽 = " + _one(_v))
    # Sample time for the torque control, Tst：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time for the torque control, Tst")
    if _v in (None, ''):
        parts.append("时间 = 5e-5")
    else:
        parts.append("时间 = " + _one(_v))
    # Calculate Current Regulator Gains：按钮型，只有帮助说明
    parts.append("派生参数")
    # D-axis proportional gain, Kp_d：要填值或数据，取实例值或占位符
    _v = _get(values, "D-axis proportional gain, Kp_d")
    if _v in (None, ''):
        parts.append("派生 = 2.1363")
    else:
        parts.append("派生 = " + _one(_v))
    # Q-axis proportional gain, Kp_q：要填值或数据，取实例值或占位符
    _v = _get(values, "Q-axis proportional gain, Kp_q")
    if _v in (None, ''):
        parts.append("派生 = 4.0212")
    else:
        parts.append("派生 = " + _one(_v))
    # D and Q axis integral gain, Ki：要填值或数据，取实例值或占位符
    _v = _get(values, "D and Q axis integral gain, Ki")
    if _v in (None, ''):
        parts.append("派生 = 25.1327")
    else:
        parts.append("派生 = " + _one(_v))
    # Bandwidth of the motion controller, EV_motion：要填值或数据，取实例值或占位符
    _v = _get(values, "Bandwidth of the motion controller, EV_motion")
    if _v in (None, ''):
        parts.append("带宽 = [20, 4, 0.8]")
    else:
        parts.append("带宽 = " + _one(_v))
    # Bandwidth of the state filter, EV_sf：要填值或数据，取实例值或占位符
    _v = _get(values, "Bandwidth of the state filter, EV_sf")
    if _v in (None, ''):
        parts.append("带宽 = 200")
    else:
        parts.append("带宽 = " + _one(_v))
    # Calculate Speed Regulator Gains：按钮型，只有帮助说明
    parts.append("派生参数")
    # Proportional gain, ba：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain, ba")
    if _v in (None, ''):
        parts.append("派生 = 3.7477")
    else:
        parts.append("派生 = " + _one(_v))
    # Angular gain, Ksa：要填值或数据，取实例值或占位符
    _v = _get(values, "Angular gain, Ksa")
    if _v in (None, ''):
        parts.append("派生 = 94.0877")
    else:
        parts.append("派生 = " + _one(_v))
    # Rotational gain, Kisa：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotational gain, Kisa")
    if _v in (None, ''):
        parts.append("派生 = 381.7822")
    else:
        parts.append("派生 = " + _one(_v))
    # Speed regulation time constant, Ksf：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed regulation time constant, Ksf")
    if _v in (None, ''):
        parts.append("派生 = 1217.9727")
    else:
        parts.append("派生 = " + _one(_v))
    # Inertia compensation, Jcomp：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia compensation, Jcomp")
    if _v in (None, ''):
        parts.append("派生 = 0.025")
    else:
        parts.append("派生 = " + _one(_v))
    # Viscous damping compensation, Fv：要填值或数据，取实例值或占位符
    _v = _get(values, "Viscous damping compensation, Fv")
    if _v in (None, ''):
        parts.append("派生 = 0")
    else:
        parts.append("派生 = " + _one(_v))
    # Static friction, Fs：要填值或数据，取实例值或占位符
    _v = _get(values, "Static friction, Fs")
    if _v in (None, ''):
        parts.append("派生 = 0")
    else:
        parts.append("派生 = " + _one(_v))
    # Parameterize losses by：选择量，按文档取值分支
    _v = _get(values, "Parameterize losses by")
    if _v is None:
        parts.append("选择类型 = Single efficiency measurement")
    elif _same(_v, "Single efficiency measurement"):
        parts.append("选择类型 = Single efficiency measurement")
    elif _same(_v, "Tabulated loss data"):
        parts.append("选择类型 = Tabulated loss data")
    elif _same(_v, "Tabulated efficiency data"):
        parts.append("选择类型 = Tabulated efficiency data")
    else:
        parts.append("选择类型 = " + _one(_v))
    # Overall inverter efficiency, eff：要填值或数据，取实例值或占位符
    _v = _get(values, "Overall inverter efficiency, eff")
    if _v in (None, ''):
        parts.append("常量 = 98")
    else:
        parts.append("常量 = " + _one(_v))
    # Vector of speeds (w) for tabulated loss, w_loss_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of speeds (w) for tabulated loss, w_loss_bp")
    if _v in (None, ''):
        parts.append("断点 = [0 200 400 600 800 1000]")
    else:
        parts.append("断点 = " + _one(_v))
    # Vector of torques (T) for tabulated loss, T_loss_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of torques (T) for tabulated loss, T_loss_bp")
    if _v in (None, ''):
        parts.append("断点 = [0 25 50 75 100]")
    else:
        parts.append("断点 = " + _one(_v))
    # Corresponding losses, losses_table：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding losses, losses_table")
    if _v in (None, ''):
        parts.append("表 = [100 100 100 100 100;100 150 200 250 300;100 200 300 400 500;100 250 400 550 700;100 300 500 700 900;100 350 600 850 1100]")
    else:
        parts.append("表 = " + _one(_v))
    # Vector of speeds (w) for tabulated efficiency, w_eff_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of speeds (w) for tabulated efficiency, w_eff_bp")
    if _v in (None, ''):
        parts.append("断点 = [200 400 600 800 1000]")
    else:
        parts.append("断点 = " + _one(_v))
    # Vector of torques (T) for tabulated efficiency, T_eff_bp：要填值或数据，取实例值或占位符
    _v = _get(values, "Vector of torques (T) for tabulated efficiency, T_eff_bp")
    if _v in (None, ''):
        parts.append("断点 = [25 50 75 100]")
    else:
        parts.append("断点 = " + _one(_v))
    # Corresponding efficiency, efficiency_table：要填值或数据，取实例值或占位符
    _v = _get(values, "Corresponding efficiency, efficiency_table")
    if _v in (None, ''):
        parts.append("表 = [96.2 98.1 98.7 99;98.1 99 99.4 99.5;98.7 99.4 99.6 99.7;99 99.5 99.7 99.8;99.2 99.6 99.7 99.8]")
    else:
        parts.append("表 = " + _one(_v))

