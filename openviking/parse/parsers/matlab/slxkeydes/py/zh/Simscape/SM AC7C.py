# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Electrical/Control/SM Control/SM_AC7C.md
"""块描述：SM AC7C（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM AC7C"
TITLE = "SM AC7C"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_AC7C.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "离散时间或连续时间同步电机 AC7C 励磁系统，包括自动电压调节器和励磁机"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "SM AC7C 模块实现符合 IEEE 421.5-2016[[1]](smac7c.html#mw_1512bd4a-e942-422d-a05f-fa8903f26144) 的同步电机 AC7C 型励磁系统模型。 使用此模块可对作为发电机运行、使用交流旋转励磁机的同步电机的磁场电压进行建模与控制调节。 您可以通过 Sample time (-1 for inherited) 参数在模块的连续实现和离散实现之间切换。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V_REF", "input", "电压参考值 scalar"),
    ("V_S", "input", "来自稳定器的输入 scalar"),
    ("V_T", "input", "端电压 scalar"),
    ("I_T", "input", "端电流 scalar"),
    ("V_OEL", "input", "过励限制信号 scalar"),
    ("V_UEL", "input", "欠励限制信号 scalar"),
    ("V_SCLsum", "input", "求和点定子电流限制信号 scalar"),
    ("V_OELscl", "input", "用于过励限制器的接管定子电流限制 scalar"),
    ("V_UELscl", "input", "用于欠励限制器的接管定子电流限制 scalar"),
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
    ("Initial field voltage, Efd0 (pu)", "Initial field voltage, Efd0 (pu)", "初始输出电压", "choice", "1"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "模块采样时间", "value", "-1"),
    ("Resistive component of load compensation, R_C (pu)", "Resistive component of load compensation, R_C (pu)", "补偿电阻", "value", "0"),
    ("Reactance component of load compensation, X_C (pu)", "Reactance component of load compensation, X_C (pu)", "补偿电抗", "value", "0"),
    ("Regulator input filter time constant, T_R (s)", "Regulator input filter time constant, T_R (s)", "调节器时间常数", "value", "0"),
    ("Voltage regulator proportional gain, K_PR (pu)", "Voltage regulator proportional gain, K_PR (pu)", "电压调节器的比例增益 40", "value", None),
    ("Voltage regulator integral gain, K_IR (pu/s)", "Voltage regulator integral gain, K_IR (pu/s)", "电压调节器的积分增益 5.6", "value", None),
    ("Voltage regulator derivative gain, K_DR (pu.s)", "Voltage regulator derivative gain, K_DR (pu.s)", "电压调节器的微分增益 0", "value", None),
    ("Lag time constant for derivative channel of PID controller, T_DR (s)", "Lag time constant for derivative channel of PID controller, T_DR (s)", "PID 微分通道的滞后时间常数", "value", "PID derivative channel 1"),
    ("Maximum regulator output, V_Rmax (pu)", "Maximum regulator output, V_Rmax (pu)", "调节器输出上限", "choice", "3.2"),
    ("Minimum regulator output, V_Rmin (pu)", "Minimum regulator output, V_Rmin (pu)", "调节器输出下限", "choice", "-3.2"),
    ("Field current regulator proportional gain, K_PA (pu)", "Field current regulator proportional gain, K_PA (pu)", "磁场电流调节器的比例增益", "choice", "112"),
    ("Field current regulator integral gain, K_IA (pu/s)", "Field current regulator integral gain, K_IA (pu/s)", "磁场电流调节器的积分增益", "choice", "0"),
    ("Maximum field current regulator output, V_Amax (pu)", "Maximum field current regulator output, V_Amax (pu)", "磁场电流调节器的最大输出", "choice", "65.2"),
    ("Minimum field current regulator output, V_Amin (pu)", "Minimum field current regulator output, V_Amin (pu)", "磁场电流调节器的最小输出", "choice", "-54"),
    ("Generator field voltage feedback gain, K_F1 (pu)", "Generator field voltage feedback gain, K_F1 (pu)", "发电机磁场电压反馈增益", "choice", "0"),
    ("Exciter field current feedback gain, K_F2 (pu)", "Exciter field current feedback gain, K_F2 (pu)", "励磁机磁场电流反馈增益", "choice", "0.08"),
    ("Rate feedback gain, K_F3 (pu)", "Rate feedback gain, K_F3 (pu)", "速率反馈增益", "choice", "0.01"),
    ("Rate feedback time constant, T_F (s)", "Rate feedback time constant, T_F (s)", "速率反馈时间常数", "value", "1"),
    ("Alternate PSS input locations (V_S)", "Alternate PSS input locations (V_S)", "PSS 输入位置", "choice", "Voltage error calculation"),
    ("Alternate OEL input locations (V_OEL)", "Alternate OEL input locations (V_OEL)", "OEL 输入位置", "choice", "Unused"),
    ("Alternate UEL input locations (V_UEL)", "Alternate UEL input locations (V_UEL)", "UEL 输入位置", "choice", "Unused"),
    ("Alternate SCL input locations (V_SCL)", "Alternate SCL input locations (V_SCL)", "SCL 输入位置", "choice", "Unused"),
    ("Exciter field proportional constant, K_E (pu)", "Exciter field proportional constant, K_E (pu)", "励磁机磁场增益", "value", "1"),
    ("Exciter field time constant, T_E (s)", "Exciter field time constant, T_E (s)", "励磁机磁场时间常数", "value", "1.2"),
    ("Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor proportional to commutating reactance, K_C (pu)", "整流器负载系数", "value", "0.12"),
    ("Demagnetizing factor, function of exciter alternator reactances, K_D (pu)", "Demagnetizing factor, function of exciter alternator reactances, K_D (pu)", "去磁系数", "value", "3.3"),
    ("Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "第一饱和输出电压", "value", "13.6"),
    ("Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "第一饱和查表电压", "value", "3.74"),
    ("Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "第二饱和输出电压", "value", "10.2"),
    ("Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "第二饱和查表电压", "value", "0.32"),
    ("Maximum exciter field current limit reference, V_FEmax (pu)", "Maximum exciter field current limit reference, V_FEmax (pu)", "励磁机上限", "choice", "23.2"),
    ("Minimum exciter voltage output, V_Emin (pu)", "Minimum exciter voltage output, V_Emin (pu)", "励磁机下限", "choice", "0"),
    ("Potential circuit gain coefficient, K_P (pu)", "Potential circuit gain coefficient, K_P (pu)", "电势电路增益系数", "choice", "1"),
    ("Potential circuit phase angle (degrees)", "Potential circuit phase angle (degrees)", "电势电路相位角", "choice", "0"),
    ("Potential circuit (current) gain coefficient, K_I (pu)", "Potential circuit (current) gain coefficient, K_I (pu)", "电势电路电流增益系数", "choice", "0"),
    ("Reactance associated with potential source, X_L (pu)", "Reactance associated with potential source, X_L (pu)", "与电势源相关的电抗", "choice", "0"),
    ("Gain related to regulator and alternator field power supply, K_R (pu)", "Gain related to regulator and alternator field power supply, K_R (pu)", "与调节器和交流发电机励磁电源相关的增益", "choice", "0"),
    ("Gain related to negative exciter field current capability, K_L (pu)", "Gain related to negative exciter field current capability, K_L (pu)", "与负励磁机励磁电流能力相关的增益", "choice", "0"),
    ("Rectifier loading factor proportional to commutating reactance, K_C1 (pu)", "Rectifier loading factor proportional to commutating reactance, K_C1 (pu)", "与换相电抗成比例的整流器负载系数", "choice", "0"),
    ("Maximum available exciter field voltage, V_Bmax (pu)", "Maximum available exciter field voltage, V_Bmax (pu)", "励磁机的最大可用励磁电压", "choice", "999"),
    ("Power source selector SW1", "Power source selector SW1", "电源选择器 Position", "value", "A: power source derived from terminal voltage"),
    ("Power source selector SW2", "Power source selector SW2", "电源选择器 Position", "choice", "A: use variable V_B"),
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
    # Initial field voltage, Efd0 (pu)：选择量，按文档取值分支
    _v = _get(values, "Initial field voltage, Efd0 (pu)")
    if _v is None:
        parts.append("初始输出电压 = 1")
    elif _same(_v, "1"):
        parts.append("初始输出电压 = 1")
    elif _same(_v, "real number"):
        parts.append("初始输出电压 = real number")
    else:
        parts.append("初始输出电压 = " + _one(_v))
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
        parts.append("调节器时间常数 = 0")
    else:
        parts.append("调节器时间常数 = " + _one(_v))
    # Voltage regulator proportional gain, K_PR (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator proportional gain, K_PR (pu)")
    if _v not in (None, ''):
        parts.append("电压调节器的比例增益 40 = " + _one(_v))
    # Voltage regulator integral gain, K_IR (pu/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator integral gain, K_IR (pu/s)")
    if _v not in (None, ''):
        parts.append("电压调节器的积分增益 5.6 = " + _one(_v))
    # Voltage regulator derivative gain, K_DR (pu.s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator derivative gain, K_DR (pu.s)")
    if _v not in (None, ''):
        parts.append("电压调节器的微分增益 0 = " + _one(_v))
    # Lag time constant for derivative channel of PID controller, T_DR (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lag time constant for derivative channel of PID controller, T_DR (s)")
    if _v in (None, ''):
        parts.append("PID 微分通道的滞后时间常数 = 1")
    else:
        parts.append("PID 微分通道的滞后时间常数 = " + _one(_v))
    # Maximum regulator output, V_Rmax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum regulator output, V_Rmax (pu)")
    if _v is None:
        parts.append("调节器输出上限 = 3.2")
    elif _same(_v, "3.2"):
        parts.append("调节器输出上限 = 3.2")
    elif _same(_v, "real number"):
        parts.append("调节器输出上限 = real number")
    else:
        parts.append("调节器输出上限 = " + _one(_v))
    # Minimum regulator output, V_Rmin (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum regulator output, V_Rmin (pu)")
    if _v is None:
        parts.append("调节器输出下限 = -3.2")
    elif _same(_v, "-3.2"):
        parts.append("调节器输出下限 = -3.2")
    elif _same(_v, "real number"):
        parts.append("调节器输出下限 = real number")
    else:
        parts.append("调节器输出下限 = " + _one(_v))
    # Field current regulator proportional gain, K_PA (pu)：选择量，按文档取值分支
    _v = _get(values, "Field current regulator proportional gain, K_PA (pu)")
    if _v is None:
        parts.append("磁场电流调节器的比例增益 = 112")
    elif _same(_v, "112"):
        parts.append("磁场电流调节器的比例增益 = 112")
    elif _same(_v, "real number"):
        parts.append("磁场电流调节器的比例增益 = real number")
    else:
        parts.append("磁场电流调节器的比例增益 = " + _one(_v))
    # Field current regulator integral gain, K_IA (pu/s)：选择量，按文档取值分支
    _v = _get(values, "Field current regulator integral gain, K_IA (pu/s)")
    if _v is None:
        parts.append("磁场电流调节器的积分增益 = 0")
    elif _same(_v, "0"):
        parts.append("磁场电流调节器的积分增益 = 0")
    elif _same(_v, "real number"):
        parts.append("磁场电流调节器的积分增益 = real number")
    else:
        parts.append("磁场电流调节器的积分增益 = " + _one(_v))
    # Maximum field current regulator output, V_Amax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum field current regulator output, V_Amax (pu)")
    if _v is None:
        parts.append("磁场电流调节器的最大输出 = 65.2")
    elif _same(_v, "65.2"):
        parts.append("磁场电流调节器的最大输出 = 65.2")
    elif _same(_v, "real number"):
        parts.append("磁场电流调节器的最大输出 = real number")
    else:
        parts.append("磁场电流调节器的最大输出 = " + _one(_v))
    # Minimum field current regulator output, V_Amin (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum field current regulator output, V_Amin (pu)")
    if _v is None:
        parts.append("磁场电流调节器的最小输出 = -54")
    elif _same(_v, "-54"):
        parts.append("磁场电流调节器的最小输出 = -54")
    elif _same(_v, "real number"):
        parts.append("磁场电流调节器的最小输出 = real number")
    else:
        parts.append("磁场电流调节器的最小输出 = " + _one(_v))
    # Generator field voltage feedback gain, K_F1 (pu)：选择量，按文档取值分支
    _v = _get(values, "Generator field voltage feedback gain, K_F1 (pu)")
    if _v is None:
        parts.append("发电机磁场电压反馈增益 = 0")
    elif _same(_v, "0"):
        parts.append("发电机磁场电压反馈增益 = 0")
    elif _same(_v, "real number"):
        parts.append("发电机磁场电压反馈增益 = real number")
    else:
        parts.append("发电机磁场电压反馈增益 = " + _one(_v))
    # Exciter field current feedback gain, K_F2 (pu)：选择量，按文档取值分支
    _v = _get(values, "Exciter field current feedback gain, K_F2 (pu)")
    if _v is None:
        parts.append("励磁机磁场电流反馈增益 = 0.08")
    elif _same(_v, "0.08"):
        parts.append("励磁机磁场电流反馈增益 = 0.08")
    elif _same(_v, "real number"):
        parts.append("励磁机磁场电流反馈增益 = real number")
    else:
        parts.append("励磁机磁场电流反馈增益 = " + _one(_v))
    # Rate feedback gain, K_F3 (pu)：选择量，按文档取值分支
    _v = _get(values, "Rate feedback gain, K_F3 (pu)")
    if _v is None:
        parts.append("速率反馈增益 = 0.01")
    elif _same(_v, "0.01"):
        parts.append("速率反馈增益 = 0.01")
    elif _same(_v, "real number"):
        parts.append("速率反馈增益 = real number")
    else:
        parts.append("速率反馈增益 = " + _one(_v))
    # Rate feedback time constant, T_F (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate feedback time constant, T_F (s)")
    if _v in (None, ''):
        parts.append("速率反馈时间常数 = 1")
    else:
        parts.append("速率反馈时间常数 = " + _one(_v))
    # Alternate PSS input locations (V_S)：选择量，按文档取值分支
    _v = _get(values, "Alternate PSS input locations (V_S)")
    if _v is None:
        parts.append("PSS 输入位置 = Voltage error calculation")
    elif _same(_v, "Voltage error calculation"):
        parts.append("PSS 输入位置 = Voltage error calculation")
    elif _same(_v, "After take-over UEL"):
        parts.append("PSS 输入位置 = After take-over UEL")
    else:
        parts.append("PSS 输入位置 = " + _one(_v))
    # Alternate OEL input locations (V_OEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate OEL input locations (V_OEL)")
    if _v is None:
        parts.append("OEL 输入位置 = Unused")
    elif _same(_v, "Unused"):
        parts.append("OEL 输入位置 = Unused")
    elif _same(_v, "Summation point at voltage error"):
        parts.append("OEL 输入位置 = Summation point at voltage error")
    elif _same(_v, "Take-over at voltage error"):
        parts.append("OEL 输入位置 = Take-over at voltage error")
    elif _same(_v, "Take-over at voltage regulator output"):
        parts.append("OEL 输入位置 = Take-over at voltage regulator output")
    elif _same(_v, "Take-over at output of inner loop regulator"):
        parts.append("OEL 输入位置 = Take-over at output of inner loop regulator")
    else:
        parts.append("OEL 输入位置 = " + _one(_v))
    # Alternate UEL input locations (V_UEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate UEL input locations (V_UEL)")
    if _v is None:
        parts.append("UEL 输入位置 = Unused")
    elif _same(_v, "Unused"):
        parts.append("UEL 输入位置 = Unused")
    elif _same(_v, "Summation point at voltage error"):
        parts.append("UEL 输入位置 = Summation point at voltage error")
    elif _same(_v, "Take-over at voltage error"):
        parts.append("UEL 输入位置 = Take-over at voltage error")
    elif _same(_v, "Take-over at voltage regulator output"):
        parts.append("UEL 输入位置 = Take-over at voltage regulator output")
    else:
        parts.append("UEL 输入位置 = " + _one(_v))
    # Alternate SCL input locations (V_SCL)：选择量，按文档取值分支
    _v = _get(values, "Alternate SCL input locations (V_SCL)")
    if _v is None:
        parts.append("SCL 输入位置 = Unused")
    elif _same(_v, "Unused"):
        parts.append("SCL 输入位置 = Unused")
    elif _same(_v, "Summation point at voltage error"):
        parts.append("SCL 输入位置 = Summation point at voltage error")
    elif _same(_v, "Take-over at voltage error"):
        parts.append("SCL 输入位置 = Take-over at voltage error")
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
        parts.append("励磁机磁场时间常数 = 1.2")
    else:
        parts.append("励磁机磁场时间常数 = " + _one(_v))
    # Rectifier loading factor proportional to commutating reactance, K_C (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C (pu)")
    if _v in (None, ''):
        parts.append("整流器负载系数 = 0.12")
    else:
        parts.append("整流器负载系数 = " + _one(_v))
    # Demagnetizing factor, function of exciter alternator reactances, K_D (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Demagnetizing factor, function of exciter alternator reactances, K_D (pu)")
    if _v in (None, ''):
        parts.append("去磁系数 = 3.3")
    else:
        parts.append("去磁系数 = " + _one(_v))
    # Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)")
    if _v in (None, ''):
        parts.append("第一饱和输出电压 = 13.6")
    else:
        parts.append("第一饱和输出电压 = " + _one(_v))
    # Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)")
    if _v in (None, ''):
        parts.append("第一饱和查表电压 = 3.74")
    else:
        parts.append("第一饱和查表电压 = " + _one(_v))
    # Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)")
    if _v in (None, ''):
        parts.append("第二饱和输出电压 = 10.2")
    else:
        parts.append("第二饱和输出电压 = " + _one(_v))
    # Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)")
    if _v in (None, ''):
        parts.append("第二饱和查表电压 = 0.32")
    else:
        parts.append("第二饱和查表电压 = " + _one(_v))
    # Maximum exciter field current limit reference, V_FEmax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum exciter field current limit reference, V_FEmax (pu)")
    if _v is None:
        parts.append("励磁机上限 = 23.2")
    elif _same(_v, "23.2"):
        parts.append("励磁机上限 = 23.2")
    elif _same(_v, "real number"):
        parts.append("励磁机上限 = real number")
    else:
        parts.append("励磁机上限 = " + _one(_v))
    # Minimum exciter voltage output, V_Emin (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum exciter voltage output, V_Emin (pu)")
    if _v is None:
        parts.append("励磁机下限 = 0")
    elif _same(_v, "0"):
        parts.append("励磁机下限 = 0")
    elif _same(_v, "real number"):
        parts.append("励磁机下限 = real number")
    else:
        parts.append("励磁机下限 = " + _one(_v))
    # Potential circuit gain coefficient, K_P (pu)：选择量，按文档取值分支
    _v = _get(values, "Potential circuit gain coefficient, K_P (pu)")
    if _v is None:
        parts.append("电势电路增益系数 = 1")
    elif _same(_v, "1"):
        parts.append("电势电路增益系数 = 1")
    elif _same(_v, "real number"):
        parts.append("电势电路增益系数 = real number")
    else:
        parts.append("电势电路增益系数 = " + _one(_v))
    # Potential circuit phase angle (degrees)：选择量，按文档取值分支
    _v = _get(values, "Potential circuit phase angle (degrees)")
    if _v is None:
        parts.append("电势电路相位角 = 0")
    elif _same(_v, "0"):
        parts.append("电势电路相位角 = 0")
    elif _same(_v, "real number"):
        parts.append("电势电路相位角 = real number")
    else:
        parts.append("电势电路相位角 = " + _one(_v))
    # Potential circuit (current) gain coefficient, K_I (pu)：选择量，按文档取值分支
    _v = _get(values, "Potential circuit (current) gain coefficient, K_I (pu)")
    if _v is None:
        parts.append("电势电路电流增益系数 = 0")
    elif _same(_v, "0"):
        parts.append("电势电路电流增益系数 = 0")
    elif _same(_v, "real number"):
        parts.append("电势电路电流增益系数 = real number")
    else:
        parts.append("电势电路电流增益系数 = " + _one(_v))
    # Reactance associated with potential source, X_L (pu)：选择量，按文档取值分支
    _v = _get(values, "Reactance associated with potential source, X_L (pu)")
    if _v is None:
        parts.append("与电势源相关的电抗 = 0")
    elif _same(_v, "0"):
        parts.append("与电势源相关的电抗 = 0")
    elif _same(_v, "real number"):
        parts.append("与电势源相关的电抗 = real number")
    else:
        parts.append("与电势源相关的电抗 = " + _one(_v))
    # Gain related to regulator and alternator field power supply, K_R (pu)：选择量，按文档取值分支
    _v = _get(values, "Gain related to regulator and alternator field power supply, K_R (pu)")
    if _v is None:
        parts.append("与调节器和交流发电机励磁电源相关的增益 = 0")
    elif _same(_v, "0"):
        parts.append("与调节器和交流发电机励磁电源相关的增益 = 0")
    elif _same(_v, "real number"):
        parts.append("与调节器和交流发电机励磁电源相关的增益 = real number")
    else:
        parts.append("与调节器和交流发电机励磁电源相关的增益 = " + _one(_v))
    # Gain related to negative exciter field current capability, K_L (pu)：选择量，按文档取值分支
    _v = _get(values, "Gain related to negative exciter field current capability, K_L (pu)")
    if _v is None:
        parts.append("与负励磁机励磁电流能力相关的增益 = 0")
    elif _same(_v, "0"):
        parts.append("与负励磁机励磁电流能力相关的增益 = 0")
    elif _same(_v, "real number"):
        parts.append("与负励磁机励磁电流能力相关的增益 = real number")
    else:
        parts.append("与负励磁机励磁电流能力相关的增益 = " + _one(_v))
    # Rectifier loading factor proportional to commutating reactance, K_C1 (pu)：选择量，按文档取值分支
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C1 (pu)")
    if _v is None:
        parts.append("与换相电抗成比例的整流器负载系数 = 0")
    elif _same(_v, "0"):
        parts.append("与换相电抗成比例的整流器负载系数 = 0")
    elif _same(_v, "real number"):
        parts.append("与换相电抗成比例的整流器负载系数 = real number")
    else:
        parts.append("与换相电抗成比例的整流器负载系数 = " + _one(_v))
    # Maximum available exciter field voltage, V_Bmax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum available exciter field voltage, V_Bmax (pu)")
    if _v is None:
        parts.append("励磁机的最大可用励磁电压 = 999")
    elif _same(_v, "999"):
        parts.append("励磁机的最大可用励磁电压 = 999")
    elif _same(_v, "real number"):
        parts.append("励磁机的最大可用励磁电压 = real number")
    else:
        parts.append("励磁机的最大可用励磁电压 = " + _one(_v))
    # Power source selector SW1：要填值或数据，取实例值或占位符
    _v = _get(values, "Power source selector SW1")
    if _v in (None, ''):
        parts.append("电源选择器 Position = A: power source derived from terminal voltage")
    else:
        parts.append("电源选择器 Position = " + _one(_v))
    # Power source selector SW2：选择量，按文档取值分支
    _v = _get(values, "Power source selector SW2")
    if _v is None:
        parts.append("电源选择器 Position = A: use variable V_B")
    elif _same(_v, "A: use variable V_B"):
        parts.append("电源选择器 Position = A: use variable V_B")
    elif _same(_v, "Position B: do not use variable V_B"):
        parts.append("电源选择器 Position = Position B: do not use variable V_B")
    else:
        parts.append("电源选择器 Position = " + _one(_v))

