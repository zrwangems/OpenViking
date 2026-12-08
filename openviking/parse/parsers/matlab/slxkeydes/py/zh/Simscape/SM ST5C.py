# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Electrical/Control/SM Control/SM_ST5C.md
"""块描述：SM ST5C（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM ST5C"
TITLE = "SM ST5C"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_ST5C.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "带自动电压调节器的离散时间或连续时间同步电机 ST5C 静态励磁系统"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "SM ST5C 模块实现符合 IEEE Std 421.5-2016 [[1]](smst5c.html#mw_2fb9d048-c2c5-413c-9c50-518398334e8d) 的同步电机型 ST5C 静态励磁系统模型。 使用此模块对同步电机的励磁电压进行控制和调节建模。 使用 采样时间（-1 表示继承） 参数在模块的连续实现和离散实现之间切换。要将积分器配置为连续时间，请将 采样时间（-1 表示继承） 参数设置为 0。"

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
    ("Initial field voltage, Efd0 (pu)", "Initial field voltage, Efd0 (pu)", "初始输出电压", "value", "1"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "模块采样时间", "value", "-1"),
    ("Resistive component of load compensation, R_C (pu)", "Resistive component of load compensation, R_C (pu)", "补偿电阻", "value", "0"),
    ("Reactance component of load compensation, X_C (pu)", "Reactance component of load compensation, X_C (pu)", "补偿电抗", "value", "0"),
    ("Regulator input filter time constant, T_R (s)", "Regulator input filter time constant, T_R (s)", "调节器时间常数", "value", "0.02"),
    ("Regulator gain, K_R (pu)", "Regulator gain, K_R (pu)", "调节器增益", "value", "200"),
    ("Voltage regulator denominator (lag) time constant (first block), T_B1 (s)", "Voltage regulator denominator (lag) time constant (first block), T_B1 (s)", "调节器滞后时间常数 1", "value", "6"),
    ("Voltage regulator numerator (lead) time constant (first block), T_C1 (s)", "Voltage regulator numerator (lead) time constant (first block), T_C1 (s)", "调节器超前时间常数 1", "value", "0.8"),
    ("Voltage regulator denominator (lag) time constant (second block), T_B2 (s)", "Voltage regulator denominator (lag) time constant (second block), T_B2 (s)", "调节器滞后时间常数 2", "value", "0.01"),
    ("Voltage regulator numerator (lead) time constant (second block), T_C2 (s)", "Voltage regulator numerator (lead) time constant (second block), T_C2 (s)", "调节器超前时间常数 2", "value", "0.08"),
    ("UEL regulator denominator (lag) time constant (first block), T_UB1 (s)", "UEL regulator denominator (lag) time constant (first block), T_UB1 (s)", "UEL 调节器滞后时间常数 1 10", "value", None),
    ("UEL regulator numerator (lead) time constant (first block), T_UC1 (s)", "UEL regulator numerator (lead) time constant (first block), T_UC1 (s)", "UEL 调节器超前时间常数 1 2", "value", None),
    ("UEL regulator denominator (lag) time constant (second block), T_UB2 (s)", "UEL regulator denominator (lag) time constant (second block), T_UB2 (s)", "UEL 调节器滞后时间常数 2 0.05", "value", None),
    ("UEL regulator numerator (lead) time constant (second block), T_UC2 (s)", "UEL regulator numerator (lead) time constant (second block), T_UC2 (s)", "UEL 调节器超前时间常数 2 0.1", "value", None),
    ("OEL regulator denominator (lag) time constant (first block), T_OB1 (s)", "OEL regulator denominator (lag) time constant (first block), T_OB1 (s)", "OEL 调节器滞后时间常数 1 2", "value", None),
    ("OEL regulator numerator (lead) time constant (first block), T_OC1 (s)", "OEL regulator numerator (lead) time constant (first block), T_OC1 (s)", "OEL 调节器超前时间常数 1 0.1", "value", None),
    ("OEL regulator denominator (lag) time constant (second block), T_OB2 (s)", "OEL regulator denominator (lag) time constant (second block), T_OB2 (s)", "OEL 调节器滞后时间常数 2 0.08", "value", None),
    ("OEL regulator numerator (lead) time constant (second block), T_OC2 (s)", "OEL regulator numerator (lead) time constant (second block), T_OC2 (s)", "OEL 调节器超前时间常数 2 0.08", "value", None),
    ("Maximum regulator output, V_Rmax (pu)", "Maximum regulator output, V_Rmax (pu)", "调节器最大输出", "value", "5"),
    ("Minimum regulator output, V_Rmin (pu)", "Minimum regulator output, V_Rmin (pu)", "调节器最小输出", "value", "-4"),
    ("Alternate OEL input locations (V_OEL)", "Alternate OEL input locations (V_OEL)", "OEL 输入位置", "choice", "Unused"),
    ("Alternate UEL input locations (V_UEL)", "Alternate UEL input locations (V_UEL)", "UEL 输入位置", "choice", "Unused"),
    ("Alternate SCL input locations (V_SCL)", "Alternate SCL input locations (V_SCL)", "SCL 输入位置", "choice", "Unused"),
    ("Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor proportional to commutating reactance, K_C (pu)", "整流器负载系数", "value", "0.004"),
    ("Thyristor bridge firing control equivalent time constant, T_1 (s)", "Thyristor bridge firing control equivalent time constant, T_1 (s)", "晶闸管桥触发控制的时间常数", "value", "0.004"),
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
    # Regulator gain, K_R (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator gain, K_R (pu)")
    if _v in (None, ''):
        parts.append("调节器增益 = 200")
    else:
        parts.append("调节器增益 = " + _one(_v))
    # Voltage regulator denominator (lag) time constant (first block), T_B1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator denominator (lag) time constant (first block), T_B1 (s)")
    if _v in (None, ''):
        parts.append("调节器滞后时间常数 1 = 6")
    else:
        parts.append("调节器滞后时间常数 1 = " + _one(_v))
    # Voltage regulator numerator (lead) time constant (first block), T_C1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator numerator (lead) time constant (first block), T_C1 (s)")
    if _v in (None, ''):
        parts.append("调节器超前时间常数 1 = 0.8")
    else:
        parts.append("调节器超前时间常数 1 = " + _one(_v))
    # Voltage regulator denominator (lag) time constant (second block), T_B2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator denominator (lag) time constant (second block), T_B2 (s)")
    if _v in (None, ''):
        parts.append("调节器滞后时间常数 2 = 0.01")
    else:
        parts.append("调节器滞后时间常数 2 = " + _one(_v))
    # Voltage regulator numerator (lead) time constant (second block), T_C2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator numerator (lead) time constant (second block), T_C2 (s)")
    if _v in (None, ''):
        parts.append("调节器超前时间常数 2 = 0.08")
    else:
        parts.append("调节器超前时间常数 2 = " + _one(_v))
    # UEL regulator denominator (lag) time constant (first block), T_UB1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "UEL regulator denominator (lag) time constant (first block), T_UB1 (s)")
    if _v not in (None, ''):
        parts.append("UEL 调节器滞后时间常数 1 10 = " + _one(_v))
    # UEL regulator numerator (lead) time constant (first block), T_UC1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "UEL regulator numerator (lead) time constant (first block), T_UC1 (s)")
    if _v not in (None, ''):
        parts.append("UEL 调节器超前时间常数 1 2 = " + _one(_v))
    # UEL regulator denominator (lag) time constant (second block), T_UB2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "UEL regulator denominator (lag) time constant (second block), T_UB2 (s)")
    if _v not in (None, ''):
        parts.append("UEL 调节器滞后时间常数 2 0.05 = " + _one(_v))
    # UEL regulator numerator (lead) time constant (second block), T_UC2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "UEL regulator numerator (lead) time constant (second block), T_UC2 (s)")
    if _v not in (None, ''):
        parts.append("UEL 调节器超前时间常数 2 0.1 = " + _one(_v))
    # OEL regulator denominator (lag) time constant (first block), T_OB1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "OEL regulator denominator (lag) time constant (first block), T_OB1 (s)")
    if _v not in (None, ''):
        parts.append("OEL 调节器滞后时间常数 1 2 = " + _one(_v))
    # OEL regulator numerator (lead) time constant (first block), T_OC1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "OEL regulator numerator (lead) time constant (first block), T_OC1 (s)")
    if _v not in (None, ''):
        parts.append("OEL 调节器超前时间常数 1 0.1 = " + _one(_v))
    # OEL regulator denominator (lag) time constant (second block), T_OB2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "OEL regulator denominator (lag) time constant (second block), T_OB2 (s)")
    if _v not in (None, ''):
        parts.append("OEL 调节器滞后时间常数 2 0.08 = " + _one(_v))
    # OEL regulator numerator (lead) time constant (second block), T_OC2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "OEL regulator numerator (lead) time constant (second block), T_OC2 (s)")
    if _v not in (None, ''):
        parts.append("OEL 调节器超前时间常数 2 0.08 = " + _one(_v))
    # Maximum regulator output, V_Rmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum regulator output, V_Rmax (pu)")
    if _v in (None, ''):
        parts.append("调节器最大输出 = 5")
    else:
        parts.append("调节器最大输出 = " + _one(_v))
    # Minimum regulator output, V_Rmin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum regulator output, V_Rmin (pu)")
    if _v in (None, ''):
        parts.append("调节器最小输出 = -4")
    else:
        parts.append("调节器最小输出 = " + _one(_v))
    # Alternate OEL input locations (V_OEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate OEL input locations (V_OEL)")
    if _v is None:
        parts.append("OEL 输入位置 = Unused")
    elif _same(_v, "Unused"):
        parts.append("OEL 输入位置 = Unused")
    elif _same(_v, "Summation point"):
        parts.append("OEL 输入位置 = Summation point")
    elif _same(_v, "Take-over"):
        parts.append("OEL 输入位置 = Take-over")
    else:
        parts.append("OEL 输入位置 = " + _one(_v))
    # Alternate UEL input locations (V_UEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate UEL input locations (V_UEL)")
    if _v is None:
        parts.append("UEL 输入位置 = Unused")
    elif _same(_v, "Unused"):
        parts.append("UEL 输入位置 = Unused")
    elif _same(_v, "Summation point"):
        parts.append("UEL 输入位置 = Summation point")
    elif _same(_v, "Take-over"):
        parts.append("UEL 输入位置 = Take-over")
    else:
        parts.append("UEL 输入位置 = " + _one(_v))
    # Alternate SCL input locations (V_SCL)：选择量，按文档取值分支
    _v = _get(values, "Alternate SCL input locations (V_SCL)")
    if _v is None:
        parts.append("SCL 输入位置 = Unused")
    elif _same(_v, "Unused"):
        parts.append("SCL 输入位置 = Unused")
    elif _same(_v, "Summation point"):
        parts.append("SCL 输入位置 = Summation point")
    elif _same(_v, "Take-over"):
        parts.append("SCL 输入位置 = Take-over")
    else:
        parts.append("SCL 输入位置 = " + _one(_v))
    # Rectifier loading factor proportional to commutating reactance, K_C (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C (pu)")
    if _v in (None, ''):
        parts.append("整流器负载系数 = 0.004")
    else:
        parts.append("整流器负载系数 = " + _one(_v))
    # Thyristor bridge firing control equivalent time constant, T_1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Thyristor bridge firing control equivalent time constant, T_1 (s)")
    if _v in (None, ''):
        parts.append("晶闸管桥触发控制的时间常数 = 0.004")
    else:
        parts.append("晶闸管桥触发控制的时间常数 = " + _one(_v))

