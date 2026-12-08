# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Electrical/Control/SM Control/SM_AC11C.md
"""块描述：SM AC11C（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM AC11C"
TITLE = "SM AC11C"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_AC11C.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "离散时间或连续时间同步电机 AC11C 励磁系统，包括自动电压调节器和励磁机"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "SM AC11C 模块实现符合 IEEE Std 421.5-2016 [[1]](smac11c.html#mw_d5526e8a-938d-4a48-8410-3f5e3d6ab031) 的同步电机 AC11C 型励磁系统模型。 使用此模块可对同步电机作为发电机运行时的励磁电压控制和调节进行建模，该同步电机使用交流旋转励磁机。 通过使用 采样时间（-1 表示继承）参数，可在模块的连续实现和离散实现之间切换。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V_REF", "input", "电压参考值 scalar"),
    ("V_S", "input", "来自稳定器的输入 scalar"),
    ("V_T", "input", "端电压 scalar"),
    ("I_T", "input", "端电流 scalar"),
    ("V_OEL", "input", "过励限制信号 scalar"),
    ("V_UEL", "input", "欠励限制信号 scalar"),
    ("V_SCLsum", "input", "求和点定子电流限制信号 scalar"),
    ("V_SCLoel", "input", "用于过励限制器的接管定子电流限制 scalar"),
    ("V_SCLuel", "input", "用于欠励限制器的接管定子电流限制 scalar"),
    ("Ifd_pu", "input", "实测励磁电流 scalar"),
    ("Efd_pu", "output", "励磁电压 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Initial field voltage, Efd0 (pu)", "Initial field voltage, Efd0 (pu)", "初始输出电压", "value", "1"),
    ("Initial terminal voltage, Vt0 (pu)", "Initial terminal voltage, Vt0 (pu)", "初始机端电压", "value", "1"),
    ("Initial terminal current, It0 (pu)", "Initial terminal current, It0 (pu)", "初始机端电流", "value", "1"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "模块采样时间", "value", "-1"),
    ("Resistive component of load compensation, R_C (pu)", "Resistive component of load compensation, R_C (pu)", "补偿电阻", "value", "0"),
    ("Reactance component of load compensation, X_C (pu)", "Reactance component of load compensation, X_C (pu)", "补偿电抗", "value", "0"),
    ("Regulator input filter time constant, T_R (s)", "Regulator input filter time constant, T_R (s)", "调节器时间常数", "value", "0.01"),
    ("Voltage regulator proportional gain, K_PA (pu)", "Voltage regulator proportional gain, K_PA (pu)", "电压调节器的比例增益 30", "value", None),
    ("Voltage regulator integral time constant, T_IA (s)", "Voltage regulator integral time constant, T_IA (s)", "电压调节器的积分时间常数 2", "value", None),
    ("UEL regulator proportional gain, K_PU (pu)", "UEL regulator proportional gain, K_PU (pu)", "UEL 调节器的比例增益 30", "value", None),
    ("UEL regulator integral time constant, T_IU (s)", "UEL regulator integral time constant, T_IU (s)", "UEL 调节器的积分时间常数 2", "value", None),
    ("Voltage and UEL regulator derivative gain, K_B (pu)", "Voltage and UEL regulator derivative gain, K_B (pu)", "电压调节器和 UEL 调节器的微分增益 3", "value", None),
    ("Time constant for derivative element, T_B (s)", "Time constant for derivative element, T_B (s)", "微分元件的时间常数 0.4", "value", None),
    ("OEL regulator proportional gain, K_PO (pu)", "OEL regulator proportional gain, K_PO (pu)", "OEL 调节器的比例增益 30", "value", None),
    ("OEL regulator integral time constant, T_IO (s)", "OEL regulator integral time constant, T_IO (s)", "OEL 调节器的积分时间常数 2", "value", None),
    ("Maximum regulator output, V_Rmax (pu)", "Maximum regulator output, V_Rmax (pu)", "调节器最大输出", "value", "20"),
    ("Minimum regulator output, V_Rmin (pu)", "Minimum regulator output, V_Rmin (pu)", "调节器最小输出", "value", "-20"),
    ("Maximum PSS regulator output, V_RSmax (pu)", "Maximum PSS regulator output, V_RSmax (pu)", "PSS 调节器最大输出", "value", "PSS regulator output 3"),
    ("Minimum PSS regulator output, V_RSmin (pu)", "Minimum PSS regulator output, V_RSmin (pu)", "PSS 调节器最小输出", "value", "PSS regulator output -3"),
    ("Maximum exciter output, V_Amax (pu)", "Maximum exciter output, V_Amax (pu)", "最大励磁机输出", "value", "20"),
    ("Minimum exciter output, V_Amin (pu)", "Minimum exciter output, V_Amin (pu)", "最小励磁机输出", "value", "0"),
    ("Alternate PSS input locations (V_S)", "Alternate PSS input locations (V_S)", "PSS 输入位置 Output of AVR", "choice", "(after take-over limits)"),
    ("Alternate OEL input locations (V_OEL)", "Alternate OEL input locations (V_OEL)", "OEL 输入位置", "choice", "Take-over at voltage error"),
    ("Alternate UEL input locations (V_UEL)", "Alternate UEL input locations (V_UEL)", "UEL 输入位置", "choice", "Take-over at voltage error"),
    ("Alternate SCL input locations (V_SCL)", "Alternate SCL input locations (V_SCL)", "SCL 输入位置", "choice", "Take-over at voltage error"),
    ("Exciter field proportional constant, K_E (pu)", "Exciter field proportional constant, K_E (pu)", "励磁机磁场增益", "value", "1"),
    ("Exciter field time constant, T_E (s)", "Exciter field time constant, T_E (s)", "励磁机磁场时间常数", "value", "0.4"),
    ("Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor proportional to commutating reactance, K_C (pu)", "整流器负载系数", "value", "0.173"),
    ("Demagnetizing factor, function of exciter alternator reactances, K_D (pu)", "Demagnetizing factor, function of exciter alternator reactances, K_D (pu)", "去磁系数", "value", "1"),
    ("Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "第一饱和输出电压", "value", "7.4"),
    ("Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "第一饱和查表电压", "value", "0.214"),
    ("Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "第二饱和输出电压", "value", "5.55"),
    ("Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "第二饱和查表电压", "value", "0.044"),
    ("Maximum exciter field current, V_FEmax (pu)", "Maximum exciter field current, V_FEmax (pu)", "励磁机上限", "value", "20"),
    ("Minimum exciter output limit, V_Emin (pu)", "Minimum exciter output limit, V_Emin (pu)", "励磁机下限", "value", "0"),
    ("Potential circuit (voltage) gain coefficient, K_P (pu)", "Potential circuit (voltage) gain coefficient, K_P (pu)", "电势电路增益系数", "value", "1"),
    ("Potential circuit phase angle (degrees)", "Potential circuit phase angle (degrees)", "电势电路相位角", "value", "0"),
    ("Potential circuit (current) gain coefficient, K_I (pu)", "Potential circuit (current) gain coefficient, K_I (pu)", "电势电路电流增益系数", "value", "0"),
    ("Reactance associated with potential source, X_L (pu)", "Reactance associated with potential source, X_L (pu)", "与电势源相关的电抗", "value", "0"),
    ("Rectifier loading factor proportional to commutating reactance, K_C1 (pu)", "Rectifier loading factor proportional to commutating reactance, K_C1 (pu)", "与换相电抗成正比的整流器负载系数", "value", "0"),
    ("Power source selector SW1", "Power source selector SW1", "电源选择器 Position", "value", "B: power source independent of the terminal conditions"),
    ("Maximum available exciter voltage, V_B1max (pu)", "Maximum available exciter voltage, V_B1max (pu)", "最大可用励磁机磁场电压", "value", "1.5"),
    ("Rectifier loading factor proportional to commutating reactance, K_C2 (pu)", "Rectifier loading factor proportional to commutating reactance, K_C2 (pu)", "与换相电抗成正比的整流器负载系数", "value", "0"),
    ("Additive potential circuit (current) gain coefficient, K_I2 (pu)", "Additive potential circuit (current) gain coefficient, K_I2 (pu)", "附加电路电流增益系数", "value", "0"),
    ("Maximum available exciter voltage, V_B2max (pu)", "Maximum available exciter voltage, V_B2max (pu)", "最大可用励磁机电压", "value", "0"),
    ("Additive independent source, K_BOOST (pu)", "Additive independent source, K_BOOST (pu)", "附加独立源 0", "value", None),
    ("Reference value for applying additive (boost) circuit, V_BOOST (pu)", "Reference value for applying additive (boost) circuit, V_BOOST (pu)", "施加升压电路的参考值 0", "value", None),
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
    # Initial field voltage, Efd0 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial field voltage, Efd0 (pu)")
    if _v in (None, ''):
        parts.append("初始输出电压 = 1")
    else:
        parts.append("初始输出电压 = " + _one(_v))
    # Initial terminal voltage, Vt0 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial terminal voltage, Vt0 (pu)")
    if _v in (None, ''):
        parts.append("初始机端电压 = 1")
    else:
        parts.append("初始机端电压 = " + _one(_v))
    # Initial terminal current, It0 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial terminal current, It0 (pu)")
    if _v in (None, ''):
        parts.append("初始机端电流 = 1")
    else:
        parts.append("初始机端电流 = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("模块采样时间 = -1")
    else:
        parts.append("模块采样时间 = " + _one(_v))
    # Resistive component of load compensation, R_C (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Resistive component of load compensation, R_C (pu)")
    if _v in (None, ''):
        parts.append("补偿电阻 = 0")
    else:
        parts.append("补偿电阻 = " + _one(_v))
    # Reactance component of load compensation, X_C (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reactance component of load compensation, X_C (pu)")
    if _v in (None, ''):
        parts.append("补偿电抗 = 0")
    else:
        parts.append("补偿电抗 = " + _one(_v))
    # Regulator input filter time constant, T_R (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator input filter time constant, T_R (s)")
    if _v in (None, ''):
        parts.append("调节器时间常数 = 0.01")
    else:
        parts.append("调节器时间常数 = " + _one(_v))
    # Voltage regulator proportional gain, K_PA (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator proportional gain, K_PA (pu)")
    if _v not in (None, ''):
        parts.append("电压调节器的比例增益 30 = " + _one(_v))
    # Voltage regulator integral time constant, T_IA (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator integral time constant, T_IA (s)")
    if _v not in (None, ''):
        parts.append("电压调节器的积分时间常数 2 = " + _one(_v))
    # UEL regulator proportional gain, K_PU (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "UEL regulator proportional gain, K_PU (pu)")
    if _v not in (None, ''):
        parts.append("UEL 调节器的比例增益 30 = " + _one(_v))
    # UEL regulator integral time constant, T_IU (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "UEL regulator integral time constant, T_IU (s)")
    if _v not in (None, ''):
        parts.append("UEL 调节器的积分时间常数 2 = " + _one(_v))
    # Voltage and UEL regulator derivative gain, K_B (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage and UEL regulator derivative gain, K_B (pu)")
    if _v not in (None, ''):
        parts.append("电压调节器和 UEL 调节器的微分增益 3 = " + _one(_v))
    # Time constant for derivative element, T_B (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time constant for derivative element, T_B (s)")
    if _v not in (None, ''):
        parts.append("微分元件的时间常数 0.4 = " + _one(_v))
    # OEL regulator proportional gain, K_PO (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "OEL regulator proportional gain, K_PO (pu)")
    if _v not in (None, ''):
        parts.append("OEL 调节器的比例增益 30 = " + _one(_v))
    # OEL regulator integral time constant, T_IO (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "OEL regulator integral time constant, T_IO (s)")
    if _v not in (None, ''):
        parts.append("OEL 调节器的积分时间常数 2 = " + _one(_v))
    # Maximum regulator output, V_Rmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum regulator output, V_Rmax (pu)")
    if _v in (None, ''):
        parts.append("调节器最大输出 = 20")
    else:
        parts.append("调节器最大输出 = " + _one(_v))
    # Minimum regulator output, V_Rmin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum regulator output, V_Rmin (pu)")
    if _v in (None, ''):
        parts.append("调节器最小输出 = -20")
    else:
        parts.append("调节器最小输出 = " + _one(_v))
    # Maximum PSS regulator output, V_RSmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum PSS regulator output, V_RSmax (pu)")
    if _v in (None, ''):
        parts.append("PSS 调节器最大输出 = 3")
    else:
        parts.append("PSS 调节器最大输出 = " + _one(_v))
    # Minimum PSS regulator output, V_RSmin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum PSS regulator output, V_RSmin (pu)")
    if _v in (None, ''):
        parts.append("PSS 调节器最小输出 = -3")
    else:
        parts.append("PSS 调节器最小输出 = " + _one(_v))
    # Maximum exciter output, V_Amax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum exciter output, V_Amax (pu)")
    if _v in (None, ''):
        parts.append("最大励磁机输出 = 20")
    else:
        parts.append("最大励磁机输出 = " + _one(_v))
    # Minimum exciter output, V_Amin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum exciter output, V_Amin (pu)")
    if _v in (None, ''):
        parts.append("最小励磁机输出 = 0")
    else:
        parts.append("最小励磁机输出 = " + _one(_v))
    # Alternate PSS input locations (V_S)：选择量，按文档取值分支
    _v = _get(values, "Alternate PSS input locations (V_S)")
    if _v is None:
        parts.append("PSS 输入位置 Output of AVR = (after take-over limits)")
    elif _same(_v, "(after take-over limits)"):
        parts.append("PSS 输入位置 Output of AVR = (after take-over limits)")
    elif _same(_v, "Voltage error calculation"):
        parts.append("PSS 输入位置 Output of AVR = Voltage error calculation")
    elif _same(_v, "Voltage error or after take-over limits"):
        parts.append("PSS 输入位置 Output of AVR = Voltage error or after take-over limits")
    else:
        parts.append("PSS 输入位置 Output of AVR = " + _one(_v))
    # Alternate OEL input locations (V_OEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate OEL input locations (V_OEL)")
    if _v is None:
        parts.append("OEL 输入位置 = Take-over at voltage error")
    elif _same(_v, "Take-over at voltage error"):
        parts.append("OEL 输入位置 = Take-over at voltage error")
    elif _same(_v, "Unused"):
        parts.append("OEL 输入位置 = Unused")
    elif _same(_v, "Summation point at voltage error"):
        parts.append("OEL 输入位置 = Summation point at voltage error")
    elif _same(_v, "Take-over at voltage regulator output"):
        parts.append("OEL 输入位置 = Take-over at voltage regulator output")
    else:
        parts.append("OEL 输入位置 = " + _one(_v))
    # Alternate UEL input locations (V_UEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate UEL input locations (V_UEL)")
    if _v is None:
        parts.append("UEL 输入位置 = Take-over at voltage error")
    elif _same(_v, "Take-over at voltage error"):
        parts.append("UEL 输入位置 = Take-over at voltage error")
    elif _same(_v, "Unused"):
        parts.append("UEL 输入位置 = Unused")
    elif _same(_v, "Summation point at voltage error"):
        parts.append("UEL 输入位置 = Summation point at voltage error")
    elif _same(_v, "Take-over at voltage regulator output"):
        parts.append("UEL 输入位置 = Take-over at voltage regulator output")
    else:
        parts.append("UEL 输入位置 = " + _one(_v))
    # Alternate SCL input locations (V_SCL)：选择量，按文档取值分支
    _v = _get(values, "Alternate SCL input locations (V_SCL)")
    if _v is None:
        parts.append("SCL 输入位置 = Take-over at voltage error")
    elif _same(_v, "Take-over at voltage error"):
        parts.append("SCL 输入位置 = Take-over at voltage error")
    elif _same(_v, "Unused"):
        parts.append("SCL 输入位置 = Unused")
    elif _same(_v, "Summation point at voltage error"):
        parts.append("SCL 输入位置 = Summation point at voltage error")
    elif _same(_v, "Take-over at voltage regulator output"):
        parts.append("SCL 输入位置 = Take-over at voltage regulator output")
    else:
        parts.append("SCL 输入位置 = " + _one(_v))
    # Exciter field proportional constant, K_E (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field proportional constant, K_E (pu)")
    if _v in (None, ''):
        parts.append("励磁机磁场增益 = 1")
    else:
        parts.append("励磁机磁场增益 = " + _one(_v))
    # Exciter field time constant, T_E (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field time constant, T_E (s)")
    if _v in (None, ''):
        parts.append("励磁机磁场时间常数 = 0.4")
    else:
        parts.append("励磁机磁场时间常数 = " + _one(_v))
    # Rectifier loading factor proportional to commutating reactance, K_C (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C (pu)")
    if _v in (None, ''):
        parts.append("整流器负载系数 = 0.173")
    else:
        parts.append("整流器负载系数 = " + _one(_v))
    # Demagnetizing factor, function of exciter alternator reactances, K_D (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Demagnetizing factor, function of exciter alternator reactances, K_D (pu)")
    if _v in (None, ''):
        parts.append("去磁系数 = 1")
    else:
        parts.append("去磁系数 = " + _one(_v))
    # Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)")
    if _v in (None, ''):
        parts.append("第一饱和输出电压 = 7.4")
    else:
        parts.append("第一饱和输出电压 = " + _one(_v))
    # Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)")
    if _v in (None, ''):
        parts.append("第一饱和查表电压 = 0.214")
    else:
        parts.append("第一饱和查表电压 = " + _one(_v))
    # Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)")
    if _v in (None, ''):
        parts.append("第二饱和输出电压 = 5.55")
    else:
        parts.append("第二饱和输出电压 = " + _one(_v))
    # Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)")
    if _v in (None, ''):
        parts.append("第二饱和查表电压 = 0.044")
    else:
        parts.append("第二饱和查表电压 = " + _one(_v))
    # Maximum exciter field current, V_FEmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum exciter field current, V_FEmax (pu)")
    if _v in (None, ''):
        parts.append("励磁机上限 = 20")
    else:
        parts.append("励磁机上限 = " + _one(_v))
    # Minimum exciter output limit, V_Emin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum exciter output limit, V_Emin (pu)")
    if _v in (None, ''):
        parts.append("励磁机下限 = 0")
    else:
        parts.append("励磁机下限 = " + _one(_v))
    # Potential circuit (voltage) gain coefficient, K_P (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Potential circuit (voltage) gain coefficient, K_P (pu)")
    if _v in (None, ''):
        parts.append("电势电路增益系数 = 1")
    else:
        parts.append("电势电路增益系数 = " + _one(_v))
    # Potential circuit phase angle (degrees)：要填值或数据，取实例值或占位符
    _v = _get(values, "Potential circuit phase angle (degrees)")
    if _v in (None, ''):
        parts.append("电势电路相位角 = 0")
    else:
        parts.append("电势电路相位角 = " + _one(_v))
    # Potential circuit (current) gain coefficient, K_I (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Potential circuit (current) gain coefficient, K_I (pu)")
    if _v in (None, ''):
        parts.append("电势电路电流增益系数 = 0")
    else:
        parts.append("电势电路电流增益系数 = " + _one(_v))
    # Reactance associated with potential source, X_L (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reactance associated with potential source, X_L (pu)")
    if _v in (None, ''):
        parts.append("与电势源相关的电抗 = 0")
    else:
        parts.append("与电势源相关的电抗 = " + _one(_v))
    # Rectifier loading factor proportional to commutating reactance, K_C1 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C1 (pu)")
    if _v in (None, ''):
        parts.append("与换相电抗成正比的整流器负载系数 = 0")
    else:
        parts.append("与换相电抗成正比的整流器负载系数 = " + _one(_v))
    # Power source selector SW1：要填值或数据，取实例值或占位符
    _v = _get(values, "Power source selector SW1")
    if _v in (None, ''):
        parts.append("电源选择器 Position = B: power source independent of the terminal conditions")
    else:
        parts.append("电源选择器 Position = " + _one(_v))
    # Maximum available exciter voltage, V_B1max (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum available exciter voltage, V_B1max (pu)")
    if _v in (None, ''):
        parts.append("最大可用励磁机磁场电压 = 1.5")
    else:
        parts.append("最大可用励磁机磁场电压 = " + _one(_v))
    # Rectifier loading factor proportional to commutating reactance, K_C2 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C2 (pu)")
    if _v in (None, ''):
        parts.append("与换相电抗成正比的整流器负载系数 = 0")
    else:
        parts.append("与换相电抗成正比的整流器负载系数 = " + _one(_v))
    # Additive potential circuit (current) gain coefficient, K_I2 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Additive potential circuit (current) gain coefficient, K_I2 (pu)")
    if _v in (None, ''):
        parts.append("附加电路电流增益系数 = 0")
    else:
        parts.append("附加电路电流增益系数 = " + _one(_v))
    # Maximum available exciter voltage, V_B2max (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum available exciter voltage, V_B2max (pu)")
    if _v in (None, ''):
        parts.append("最大可用励磁机电压 = 0")
    else:
        parts.append("最大可用励磁机电压 = " + _one(_v))
    # Additive independent source, K_BOOST (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Additive independent source, K_BOOST (pu)")
    if _v not in (None, ''):
        parts.append("附加独立源 0 = " + _one(_v))
    # Reference value for applying additive (boost) circuit, V_BOOST (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference value for applying additive (boost) circuit, V_BOOST (pu)")
    if _v not in (None, ''):
        parts.append("施加升压电路的参考值 0 = " + _one(_v))

