# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Electrical/Control/SM Control/SM_ST1C.md
"""块描述：SM ST1C（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM ST1C"
TITLE = "SM ST1C"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_ST1C.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "离散时间或连续时间同步电机 ST1C 静态励磁系统，带自动电压调节器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "SM ST1C 模块实现符合 IEEE 421.5-2016[[1]](smst1c.html#mw_96b3140f-9482-425a-a5c7-33b04b5602ce) 的同步电机型 ST1C 静态励磁系统模型。 使用此模块可对同步电机励磁电压的控制与调节进行建模。 您可以使用 Sample time (-1 for inherited) 参数在模块的连续实现和离散实现之间切换。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V_REF", "input", "电压参考值 scalar"),
    ("V_S", "input", "来自稳定器的输入 scalar"),
    ("V_T", "input", "端电压 scalar"),
    ("I_T", "input", "端电流 scalar"),
    ("V_OEL", "input", "过励限制信号 scalar"),
    ("V_UEL", "input", "欠励限制信号 scalar"),
    ("V_SCLsum", "input", "求和点定子电流限制信号 scalar"),
    ("V_SCLoel", "input", "接管定子电流限值 (OEL) scalar"),
    ("V_SCLuel", "input", "接管定子电流限值 (UEL) scalar"),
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
    ("Regulator input filter time constant, T_R (s)", "Regulator input filter time constant, T_R (s)", "调节器时间常数", "value", "0.02"),
    ("Regulator output gain, K_A (pu)", "Regulator output gain, K_A (pu)", "调节器增益", "value", "210"),
    ("Regulator output time constant, T_A (s)", "Regulator output time constant, T_A (s)", "调节器时间常数", "value", "0"),
    ("Regulator denominator (lag) time constant, T_B (s)", "Regulator denominator (lag) time constant, T_B (s)", "第一个超前-滞后环节的调节器滞后时间常数", "value", "1"),
    ("Regulator numerator (lead) time constant, T_C (s)", "Regulator numerator (lead) time constant, T_C (s)", "第一个超前-滞后环节的调节器超前时间常数", "value", "1"),
    ("Regulator denominator (lag) time constant, T_B 1(s)", "Regulator denominator (lag) time constant, T_B 1(s)", "第二个超前-滞后环节的调节器滞后时间常数", "value", "0"),
    ("Regulator numerator (lead) time constant, T_C1 (s)", "Regulator numerator (lead) time constant, T_C1 (s)", "第二个超前-滞后环节的调节器超前时间常数", "value", "0"),
    ("Rate feedback gain, K_F (pu)", "Rate feedback gain, K_F (pu)", "速率反馈增益", "value", "0"),
    ("Rate feedback time constant, T_F (s)", "Rate feedback time constant, T_F (s)", "速率反馈时间常数", "value", "1"),
    ("Maximum regulator output, V_Amax (pu)", "Maximum regulator output, V_Amax (pu)", "调节器输出上限", "choice", "6.43"),
    ("Minimum regulator output, V_Amin (pu)", "Minimum regulator output, V_Amin (pu)", "调节器输出下限", "choice", "-6"),
    ("Maximum voltage error (regulator input), V_Imax (pu)", "Maximum voltage error (regulator input), V_Imax (pu)", "电压上限", "choice", "99"),
    ("Minimum voltage error (regulator input), V_Imin (pu)", "Minimum voltage error (regulator input), V_Imin (pu)", "电压下限", "choice", "-99"),
    ("Alternate PSS input locations (V_S)", "Alternate PSS input locations (V_S)", "PSS 输入位置", "choice", "Summation point at voltage error"),
    ("Alternate OEL input locations (V_OEL)", "Alternate OEL input locations (V_OEL)", "OEL 输入位置", "choice", "Unused"),
    ("Alternate UEL input locations (V_UEL)", "Alternate UEL input locations (V_UEL)", "UEL 输入位置", "choice", "Unused"),
    ("Alternate SCL input locations (V_SCL)", "Alternate SCL input locations (V_SCL)", "SCL 输入位置", "choice", "Unused"),
    ("Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor proportional to commutating reactance, K_C (pu)", "整流器负载系数", "value", "0.038"),
    ("Exciter output current limiter gain, K_LR (pu)", "Exciter output current limiter gain, K_LR (pu)", "励磁机输出电流限制器增益", "choice", "4.54"),
    ("Exciter output current limit reference, I_LR (pu)", "Exciter output current limit reference, I_LR (pu)", "励磁机输出电流限制参考值", "choice", "4.4"),
    ("Maximum exciter output, V_Rmax (pu)", "Maximum exciter output, V_Rmax (pu)", "励磁机上限", "choice", "6.43"),
    ("Minimum exciter output, V_Rmin (pu)", "Minimum exciter output, V_Rmin (pu)", "励磁机下限", "choice", "-6"),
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
        parts.append("调节器时间常数 = 0.02")
    else:
        parts.append("调节器时间常数 = " + _one(_v))
    # Regulator output gain, K_A (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator output gain, K_A (pu)")
    if _v in (None, ''):
        parts.append("调节器增益 = 210")
    else:
        parts.append("调节器增益 = " + _one(_v))
    # Regulator output time constant, T_A (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator output time constant, T_A (s)")
    if _v in (None, ''):
        parts.append("调节器时间常数 = 0")
    else:
        parts.append("调节器时间常数 = " + _one(_v))
    # Regulator denominator (lag) time constant, T_B (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator denominator (lag) time constant, T_B (s)")
    if _v in (None, ''):
        parts.append("第一个超前-滞后环节的调节器滞后时间常数 = 1")
    else:
        parts.append("第一个超前-滞后环节的调节器滞后时间常数 = " + _one(_v))
    # Regulator numerator (lead) time constant, T_C (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator numerator (lead) time constant, T_C (s)")
    if _v in (None, ''):
        parts.append("第一个超前-滞后环节的调节器超前时间常数 = 1")
    else:
        parts.append("第一个超前-滞后环节的调节器超前时间常数 = " + _one(_v))
    # Regulator denominator (lag) time constant, T_B 1(s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator denominator (lag) time constant, T_B 1(s)")
    if _v in (None, ''):
        parts.append("第二个超前-滞后环节的调节器滞后时间常数 = 0")
    else:
        parts.append("第二个超前-滞后环节的调节器滞后时间常数 = " + _one(_v))
    # Regulator numerator (lead) time constant, T_C1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator numerator (lead) time constant, T_C1 (s)")
    if _v in (None, ''):
        parts.append("第二个超前-滞后环节的调节器超前时间常数 = 0")
    else:
        parts.append("第二个超前-滞后环节的调节器超前时间常数 = " + _one(_v))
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
    # Maximum regulator output, V_Amax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum regulator output, V_Amax (pu)")
    if _v is None:
        parts.append("调节器输出上限 = 6.43")
    elif _same(_v, "6.43"):
        parts.append("调节器输出上限 = 6.43")
    elif _same(_v, "real number"):
        parts.append("调节器输出上限 = real number")
    else:
        parts.append("调节器输出上限 = " + _one(_v))
    # Minimum regulator output, V_Amin (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum regulator output, V_Amin (pu)")
    if _v is None:
        parts.append("调节器输出下限 = -6")
    elif _same(_v, "-6"):
        parts.append("调节器输出下限 = -6")
    elif _same(_v, "real number"):
        parts.append("调节器输出下限 = real number")
    else:
        parts.append("调节器输出下限 = " + _one(_v))
    # Maximum voltage error (regulator input), V_Imax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum voltage error (regulator input), V_Imax (pu)")
    if _v is None:
        parts.append("电压上限 = 99")
    elif _same(_v, "99"):
        parts.append("电压上限 = 99")
    elif _same(_v, "real number"):
        parts.append("电压上限 = real number")
    else:
        parts.append("电压上限 = " + _one(_v))
    # Minimum voltage error (regulator input), V_Imin (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum voltage error (regulator input), V_Imin (pu)")
    if _v is None:
        parts.append("电压下限 = -99")
    elif _same(_v, "-99"):
        parts.append("电压下限 = -99")
    elif _same(_v, "real number"):
        parts.append("电压下限 = real number")
    else:
        parts.append("电压下限 = " + _one(_v))
    # Alternate PSS input locations (V_S)：选择量，按文档取值分支
    _v = _get(values, "Alternate PSS input locations (V_S)")
    if _v is None:
        parts.append("PSS 输入位置 = Summation point at voltage error")
    elif _same(_v, "Summation point at voltage error"):
        parts.append("PSS 输入位置 = Summation point at voltage error")
    elif _same(_v, "Summation point at voltage regulator output"):
        parts.append("PSS 输入位置 = Summation point at voltage regulator output")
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
    # Rectifier loading factor proportional to commutating reactance, K_C (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C (pu)")
    if _v in (None, ''):
        parts.append("整流器负载系数 = 0.038")
    else:
        parts.append("整流器负载系数 = " + _one(_v))
    # Exciter output current limiter gain, K_LR (pu)：选择量，按文档取值分支
    _v = _get(values, "Exciter output current limiter gain, K_LR (pu)")
    if _v is None:
        parts.append("励磁机输出电流限制器增益 = 4.54")
    elif _same(_v, "4.54"):
        parts.append("励磁机输出电流限制器增益 = 4.54")
    elif _same(_v, "real number"):
        parts.append("励磁机输出电流限制器增益 = real number")
    else:
        parts.append("励磁机输出电流限制器增益 = " + _one(_v))
    # Exciter output current limit reference, I_LR (pu)：选择量，按文档取值分支
    _v = _get(values, "Exciter output current limit reference, I_LR (pu)")
    if _v is None:
        parts.append("励磁机输出电流限制参考值 = 4.4")
    elif _same(_v, "4.4"):
        parts.append("励磁机输出电流限制参考值 = 4.4")
    elif _same(_v, "real number"):
        parts.append("励磁机输出电流限制参考值 = real number")
    else:
        parts.append("励磁机输出电流限制参考值 = " + _one(_v))
    # Maximum exciter output, V_Rmax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum exciter output, V_Rmax (pu)")
    if _v is None:
        parts.append("励磁机上限 = 6.43")
    elif _same(_v, "6.43"):
        parts.append("励磁机上限 = 6.43")
    elif _same(_v, "real number"):
        parts.append("励磁机上限 = real number")
    else:
        parts.append("励磁机上限 = " + _one(_v))
    # Minimum exciter output, V_Rmin (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum exciter output, V_Rmin (pu)")
    if _v is None:
        parts.append("励磁机下限 = -6")
    elif _same(_v, "-6"):
        parts.append("励磁机下限 = -6")
    elif _same(_v, "real number"):
        parts.append("励磁机下限 = real number")
    else:
        parts.append("励磁机下限 = " + _one(_v))

