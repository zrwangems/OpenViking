# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Electrical/Control/SM Control/SM_DC4C.md
"""块描述：SM DC4C（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM DC4C"
TITLE = "SM DC4C"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_DC4C.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "离散时间或连续时间同步电机 DC4C 励磁系统，包括自动电压调节器和励磁机"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "SM DC4C 模块对符合 IEEE 421.5-2016[[1]](smdc2c.html#mw_1dd89075-3941-451a-bc2a-de9b6fbcef24) 的同步电机 DC4C 型励磁系统进行建模。 使用此模块对同步电机的励磁电压进行控制和调节建模，该同步电机作为发电机运行并使用直流换向器旋转励磁机。 可以使用 Sample time (-1 for inherited) 参数在模块的连续实现和离散实现之间切换。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V_REF", "input", "电压参考值 scalar"),
    ("V_S", "input", "来自稳定器的输入 scalar"),
    ("V_T", "input", "端电压 scalar"),
    ("I_T", "input", "端电流 scalar"),
    ("V_OEL", "input", "过励限制信号 scalar"),
    ("V_UEL", "input", "欠励限制信号 scalar"),
    ("V_SCLsum", "input", "求和点定子电流限制信号 scalar"),
    ("V_OELscl", "input", "接管定子电流限值 (OEL) scalar"),
    ("V_UELscl", "input", "接管定子电流限值 (UEL) scalar"),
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
    ("Initial terminal voltage, Vt0 (pu)", "Initial terminal voltage, Vt0 (pu)", "初始机端电压", "choice", "1"),
    ("Initial terminal current, It0 (pu)", "Initial terminal current, It0 (pu)", "初始机端电流", "choice", "1"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "模块采样时间", "value", "-1"),
    ("Resistive component of load compensation, R_C (pu)", "Resistive component of load compensation, R_C (pu)", "补偿电阻", "value", "0"),
    ("Reactance component of load compensation, X_C (pu)", "Reactance component of load compensation, X_C (pu)", "补偿电抗", "value", "0"),
    ("Regulator input filter time constant, T_R (s)", "Regulator input filter time constant, T_R (s)", "调节器时间常数", "value", "0"),
    ("Regulator proportional gain, K_PR (pu)", "Regulator proportional gain, K_PR (pu)", "调节器的比例增益", "value", "80"),
    ("Regulator integral gain, K_IR (pu/s)", "Regulator integral gain, K_IR (pu/s)", "调节器的积分增益", "value", "20"),
    ("Regulator derivative gain, K_DR (pu.s)", "Regulator derivative gain, K_DR (pu.s)", "调节器的微分增益", "value", "20"),
    ("Regulator derivative filter time constant, T_DR (s)", "Regulator derivative filter time constant, T_DR (s)", "PID 微分通道的滤波时间常数", "value", "PID derivative channel 0.01"),
    ("Regulator output gain, K_A (pu)", "Regulator output gain, K_A (pu)", "调节器增益", "value", "1"),
    ("Regulator time constant, T_A (s)", "Regulator time constant, T_A (s)", "调节器时间常数", "value", "0.02"),
    ("Rate feedback gain, K_F (pu)", "Rate feedback gain, K_F (pu)", "速率反馈增益", "value", "0"),
    ("Rate feedback time constant, T_F (s)", "Rate feedback time constant, T_F (s)", "速率反馈时间常数", "value", "1"),
    ("Maximum controller output, V_Rmax (pu)", "Maximum controller output, V_Rmax (pu)", "控制器输出上限", "choice", "2.7"),
    ("Minimum controller output, V_Rmin (pu)", "Minimum controller output, V_Rmin (pu)", "控制器输出下限", "choice", "-2.7"),
    ("Alternate OEL input locations (V_OEL)", "Alternate OEL input locations (V_OEL)", "过励限制器输入位置", "choice", "Unused"),
    ("Alternate UEL input locations (V_UEL)", "Alternate UEL input locations (V_UEL)", "欠励限制器输入位置", "choice", "Unused"),
    ("Alternate SCL input locations (V_SCL)", "Alternate SCL input locations (V_SCL)", "定子电流限制器输入位置", "choice", "Unused"),
    ("Exciter field proportional constant, K_E (pu)", "Exciter field proportional constant, K_E (pu)", "励磁机磁场增益", "value", "1"),
    ("Exciter field time constant, T_E (s)", "Exciter field time constant, T_E (s)", "励磁机磁场时间常数", "value", "0.8"),
    ("Lower limit, E_FDmin (pu)", "Lower limit, E_FDmin (pu)", "励磁电压下限", "value", "-99"),
    ("Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "第一饱和输出电压", "value", "4.8"),
    ("Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "第一饱和查表电压", "value", "1.54"),
    ("Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "第二饱和输出电压", "value", "3.6"),
    ("Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "第二饱和查表电压", "value", "1.26"),
    ("Potential circuit gain coefficient, K_P (pu)", "Potential circuit gain coefficient, K_P (pu)", "电势电路增益系数", "choice", "1"),
    ("Potential circuit phase angle (degrees)", "Potential circuit phase angle (degrees)", "电势电路相位角", "choice", "0"),
    ("Potential circuit (current) gain coefficient, K_I (pu)", "Potential circuit (current) gain coefficient, K_I (pu)", "电势电路电流增益系数", "choice", "0"),
    ("Reactance associated with potential source, X_L (pu)", "Reactance associated with potential source, X_L (pu)", "与电势源相关的电抗", "choice", "0"),
    ("Rectifier loading factor proportional to commutating reactance, K_C1 (pu)", "Rectifier loading factor proportional to commutating reactance, K_C1 (pu)", "与换相电抗成正比的整流器负载系数", "choice", "0"),
    ("Logical switch 1", "Logical switch 1", "逻辑开关位置 Position", "value", "A: power source derived from terminal voltage"),
    ("Maximum available exciter field voltage, V_Bmax (pu)", "Maximum available exciter field voltage, V_Bmax (pu)", "最大可用励磁机磁场电压", "choice", "1.5"),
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
    # Initial terminal voltage, Vt0 (pu)：选择量，按文档取值分支
    _v = _get(values, "Initial terminal voltage, Vt0 (pu)")
    if _v is None:
        parts.append("初始机端电压 = 1")
    elif _same(_v, "1"):
        parts.append("初始机端电压 = 1")
    elif _same(_v, "real number"):
        parts.append("初始机端电压 = real number")
    else:
        parts.append("初始机端电压 = " + _one(_v))
    # Initial terminal current, It0 (pu)：选择量，按文档取值分支
    _v = _get(values, "Initial terminal current, It0 (pu)")
    if _v is None:
        parts.append("初始机端电流 = 1")
    elif _same(_v, "1"):
        parts.append("初始机端电流 = 1")
    elif _same(_v, "real number"):
        parts.append("初始机端电流 = real number")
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
        parts.append("调节器时间常数 = 0")
    else:
        parts.append("调节器时间常数 = " + _one(_v))
    # Regulator proportional gain, K_PR (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator proportional gain, K_PR (pu)")
    if _v in (None, ''):
        parts.append("调节器的比例增益 = 80")
    else:
        parts.append("调节器的比例增益 = " + _one(_v))
    # Regulator integral gain, K_IR (pu/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator integral gain, K_IR (pu/s)")
    if _v in (None, ''):
        parts.append("调节器的积分增益 = 20")
    else:
        parts.append("调节器的积分增益 = " + _one(_v))
    # Regulator derivative gain, K_DR (pu.s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator derivative gain, K_DR (pu.s)")
    if _v in (None, ''):
        parts.append("调节器的微分增益 = 20")
    else:
        parts.append("调节器的微分增益 = " + _one(_v))
    # Regulator derivative filter time constant, T_DR (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator derivative filter time constant, T_DR (s)")
    if _v in (None, ''):
        parts.append("PID 微分通道的滤波时间常数 = 0.01")
    else:
        parts.append("PID 微分通道的滤波时间常数 = " + _one(_v))
    # Regulator output gain, K_A (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator output gain, K_A (pu)")
    if _v in (None, ''):
        parts.append("调节器增益 = 1")
    else:
        parts.append("调节器增益 = " + _one(_v))
    # Regulator time constant, T_A (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator time constant, T_A (s)")
    if _v in (None, ''):
        parts.append("调节器时间常数 = 0.02")
    else:
        parts.append("调节器时间常数 = " + _one(_v))
    # Rate feedback gain, K_F (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate feedback gain, K_F (pu)")
    if _v in (None, ''):
        parts.append("速率反馈增益 = 0")
    else:
        parts.append("速率反馈增益 = " + _one(_v))
    # Rate feedback time constant, T_F (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate feedback time constant, T_F (s)")
    if _v in (None, ''):
        parts.append("速率反馈时间常数 = 1")
    else:
        parts.append("速率反馈时间常数 = " + _one(_v))
    # Maximum controller output, V_Rmax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum controller output, V_Rmax (pu)")
    if _v is None:
        parts.append("控制器输出上限 = 2.7")
    elif _same(_v, "2.7"):
        parts.append("控制器输出上限 = 2.7")
    elif _same(_v, "real number"):
        parts.append("控制器输出上限 = real number")
    else:
        parts.append("控制器输出上限 = " + _one(_v))
    # Minimum controller output, V_Rmin (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum controller output, V_Rmin (pu)")
    if _v is None:
        parts.append("控制器输出下限 = -2.7")
    elif _same(_v, "-2.7"):
        parts.append("控制器输出下限 = -2.7")
    elif _same(_v, "real number"):
        parts.append("控制器输出下限 = real number")
    else:
        parts.append("控制器输出下限 = " + _one(_v))
    # Alternate OEL input locations (V_OEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate OEL input locations (V_OEL)")
    if _v is None:
        parts.append("过励限制器输入位置 = Unused")
    elif _same(_v, "Unused"):
        parts.append("过励限制器输入位置 = Unused")
    elif _same(_v, "Summation point"):
        parts.append("过励限制器输入位置 = Summation point")
    elif _same(_v, "Take-over"):
        parts.append("过励限制器输入位置 = Take-over")
    else:
        parts.append("过励限制器输入位置 = " + _one(_v))
    # Alternate UEL input locations (V_UEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate UEL input locations (V_UEL)")
    if _v is None:
        parts.append("欠励限制器输入位置 = Unused")
    elif _same(_v, "Unused"):
        parts.append("欠励限制器输入位置 = Unused")
    elif _same(_v, "Summation point"):
        parts.append("欠励限制器输入位置 = Summation point")
    elif _same(_v, "Take-over"):
        parts.append("欠励限制器输入位置 = Take-over")
    else:
        parts.append("欠励限制器输入位置 = " + _one(_v))
    # Alternate SCL input locations (V_SCL)：选择量，按文档取值分支
    _v = _get(values, "Alternate SCL input locations (V_SCL)")
    if _v is None:
        parts.append("定子电流限制器输入位置 = Unused")
    elif _same(_v, "Unused"):
        parts.append("定子电流限制器输入位置 = Unused")
    elif _same(_v, "Summation point"):
        parts.append("定子电流限制器输入位置 = Summation point")
    elif _same(_v, "Take-over"):
        parts.append("定子电流限制器输入位置 = Take-over")
    else:
        parts.append("定子电流限制器输入位置 = " + _one(_v))
    # Exciter field proportional constant, K_E (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field proportional constant, K_E (pu)")
    if _v in (None, ''):
        parts.append("励磁机磁场增益 = 1")
    else:
        parts.append("励磁机磁场增益 = " + _one(_v))
    # Exciter field time constant, T_E (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field time constant, T_E (s)")
    if _v in (None, ''):
        parts.append("励磁机磁场时间常数 = 0.8")
    else:
        parts.append("励磁机磁场时间常数 = " + _one(_v))
    # Lower limit, E_FDmin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower limit, E_FDmin (pu)")
    if _v in (None, ''):
        parts.append("励磁电压下限 = -99")
    else:
        parts.append("励磁电压下限 = " + _one(_v))
    # Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)")
    if _v in (None, ''):
        parts.append("第一饱和输出电压 = 4.8")
    else:
        parts.append("第一饱和输出电压 = " + _one(_v))
    # Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)")
    if _v in (None, ''):
        parts.append("第一饱和查表电压 = 1.54")
    else:
        parts.append("第一饱和查表电压 = " + _one(_v))
    # Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)")
    if _v in (None, ''):
        parts.append("第二饱和输出电压 = 3.6")
    else:
        parts.append("第二饱和输出电压 = " + _one(_v))
    # Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)")
    if _v in (None, ''):
        parts.append("第二饱和查表电压 = 1.26")
    else:
        parts.append("第二饱和查表电压 = " + _one(_v))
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
    # Rectifier loading factor proportional to commutating reactance, K_C1 (pu)：选择量，按文档取值分支
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C1 (pu)")
    if _v is None:
        parts.append("与换相电抗成正比的整流器负载系数 = 0")
    elif _same(_v, "0"):
        parts.append("与换相电抗成正比的整流器负载系数 = 0")
    elif _same(_v, "real number"):
        parts.append("与换相电抗成正比的整流器负载系数 = real number")
    else:
        parts.append("与换相电抗成正比的整流器负载系数 = " + _one(_v))
    # Logical switch 1：要填值或数据，取实例值或占位符
    _v = _get(values, "Logical switch 1")
    if _v in (None, ''):
        parts.append("逻辑开关位置 Position = A: power source derived from terminal voltage")
    else:
        parts.append("逻辑开关位置 Position = " + _one(_v))
    # Maximum available exciter field voltage, V_Bmax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum available exciter field voltage, V_Bmax (pu)")
    if _v is None:
        parts.append("最大可用励磁机磁场电压 = 1.5")
    elif _same(_v, "1.5"):
        parts.append("最大可用励磁机磁场电压 = 1.5")
    elif _same(_v, "real number"):
        parts.append("最大可用励磁机磁场电压 = real number")
    else:
        parts.append("最大可用励磁机磁场电压 = " + _one(_v))

