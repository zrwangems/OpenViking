# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/SM Control/SM_ST7C.md
"""块描述：SM ST7C（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM ST7C"
TITLE = "SM ST7C"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_ST7C.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Discrete-time or continuous-time synchronous machine ST7C static excitation system with automatic voltage regulator"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SM ST7C block implements a synchronous-machine-type ST7C static excitation system model in conformance with IEEE Std 421.5-2016 [[1]](smst7c.html#mw_f7b4245b-d56e-4d12-83c5-274216ec8a4e)."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V_REF", "input", "Voltage reference scalar"),
    ("V_S", "input", "Input from stabilizer scalar"),
    ("V_T", "input", "Terminal voltage scalar"),
    ("I_T", "input", "Terminal current scalar"),
    ("V_OEL", "input", "Overexcitation limit signal scalar"),
    ("V_UEL", "input", "Underexcitation limit signal scalar"),
    ("V_SCLsum", "input", "Summation point stator current limit signal scalar"),
    ("V_SCLoel", "input", "Take-over stator current limit for overexcitation limiter scalar"),
    ("V_SCLuel", "input", "Take-over stator current limit for underexcitation limiter scalar"),
    ("Efd_pu", "output", "Field voltage scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Initial field voltage, Efd0 (pu)", "Initial field voltage, Efd0 (pu)", "Initial output voltage", "value", "1"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Block sample time", "value", "-1"),
    ("Resistive component of load compensation, R_C (pu)", "Resistive component of load compensation, R_C (pu)", "Compensation resistance", "value", "0"),
    ("Reactance component of load compensation, X_C (pu)", "Reactance component of load compensation, X_C (pu)", "Compensation reactance", "value", "0"),
    ("Regulator input filter time constant, T_R (s)", "Regulator input filter time constant, T_R (s)", "Regulator time constant", "value", "0"),
    ("Regulator input filter time constant, T_G (s)", "Regulator input filter time constant, T_G (s)", "Time constant for voltage filtering", "value", "1"),
    ("Voltage regulator denominator (lag) time constant, T_F (s)", "Voltage regulator denominator (lag) time constant, T_F (s)", "Lag time constant of the voltage regulator", "value", "1"),
    ("Maximum voltage reference, V_max (pu)", "Maximum voltage reference, V_max (pu)", "Maximum voltage reference", "value", "1.1"),
    ("Minimum voltage reference, V_min (pu)", "Minimum voltage reference, V_min (pu)", "Minimum voltage referenc", "value", "0.9"),
    ("Voltage regulator gain, K_PA (pu)", "Voltage regulator gain, K_PA (pu)", "Voltage regulator gain", "value", "40"),
    ("Voltage regulator denominator (lag) time constant, T_B (s)", "Voltage regulator denominator (lag) time constant, T_B (s)", "Voltage regulator lag time constant", "value", "1"),
    ("Voltage regulator numerator (lead) time constant, T_C (s)", "Voltage regulator numerator (lead) time constant, T_C (s)", "Voltage regulator lead time constant", "value", "1"),
    ("Thyristor bridge firing control equivalent time constant, T_A (s)", "Thyristor bridge firing control equivalent time constant, T_A (s)", "Regulator lag time constant for first lead-lag block", "value", "0"),
    ("Maximum regulator output, V_Rmax (pu)", "Maximum regulator output, V_Rmax (pu)", "Maximum regulator output", "value", "5"),
    ("Minimum regulator output, V_Rmin (pu)", "Minimum regulator output, V_Rmin (pu)", "Minimum regulator output", "value", "-4.5"),
    ("Alternate OEL input locations (V_OEL)", "Alternate OEL input locations (V_OEL)", "OEL input location", "choice", "Unused"),
    ("Alternate UEL input locations (V_UEL)", "Alternate UEL input locations (V_UEL)", "UEL input location", "choice", "Unused"),
    ("Alternate SCL input locations (V_SCL)", "Alternate SCL input locations (V_SCL)", "SCL input location", "choice", "Unused"),
    ("Minimum excitation limit gain, K_L (pu)", "Minimum excitation limit gain, K_L (pu)", "Minimum excitation limit gain", "value", "1"),
    ("Maximum excitation limit gain, K_H (pu)", "Maximum excitation limit gain, K_H (pu)", "Maximum excitation limit gain", "value", "1"),
    ("PI regulator feedback gain, K_IA (pu)", "PI regulator feedback gain, K_IA (pu)", "PI regulator feedback gain", "value", "1"),
    ("PI regulator feedback time constant, T_IA (s)", "PI regulator feedback time constant, T_IA (s)", "PI regulator feedback time constant", "value", "3"),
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
        parts.append("Initial output voltage = 1")
    else:
        parts.append("Initial output voltage = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Block sample time = -1")
    else:
        parts.append("Block sample time = " + _one(_v))
    # Resistive component of load compensation, R_C (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Resistive component of load compensation, R_C (pu)")
    if _v in (None, ''):
        parts.append("Compensation resistance = 0")
    else:
        parts.append("Compensation resistance = " + _one(_v))
    # Reactance component of load compensation, X_C (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reactance component of load compensation, X_C (pu)")
    if _v in (None, ''):
        parts.append("Compensation reactance = 0")
    else:
        parts.append("Compensation reactance = " + _one(_v))
    # Regulator input filter time constant, T_R (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator input filter time constant, T_R (s)")
    if _v in (None, ''):
        parts.append("Regulator time constant = 0")
    else:
        parts.append("Regulator time constant = " + _one(_v))
    # Regulator input filter time constant, T_G (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator input filter time constant, T_G (s)")
    if _v in (None, ''):
        parts.append("Time constant for voltage filtering = 1")
    else:
        parts.append("Time constant for voltage filtering = " + _one(_v))
    # Voltage regulator denominator (lag) time constant, T_F (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator denominator (lag) time constant, T_F (s)")
    if _v in (None, ''):
        parts.append("Lag time constant of the voltage regulator = 1")
    else:
        parts.append("Lag time constant of the voltage regulator = " + _one(_v))
    # Maximum voltage reference, V_max (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum voltage reference, V_max (pu)")
    if _v in (None, ''):
        parts.append("Maximum voltage reference = 1.1")
    else:
        parts.append("Maximum voltage reference = " + _one(_v))
    # Minimum voltage reference, V_min (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum voltage reference, V_min (pu)")
    if _v in (None, ''):
        parts.append("Minimum voltage referenc = 0.9")
    else:
        parts.append("Minimum voltage referenc = " + _one(_v))
    # Voltage regulator gain, K_PA (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator gain, K_PA (pu)")
    if _v in (None, ''):
        parts.append("Voltage regulator gain = 40")
    else:
        parts.append("Voltage regulator gain = " + _one(_v))
    # Voltage regulator denominator (lag) time constant, T_B (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator denominator (lag) time constant, T_B (s)")
    if _v in (None, ''):
        parts.append("Voltage regulator lag time constant = 1")
    else:
        parts.append("Voltage regulator lag time constant = " + _one(_v))
    # Voltage regulator numerator (lead) time constant, T_C (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator numerator (lead) time constant, T_C (s)")
    if _v in (None, ''):
        parts.append("Voltage regulator lead time constant = 1")
    else:
        parts.append("Voltage regulator lead time constant = " + _one(_v))
    # Thyristor bridge firing control equivalent time constant, T_A (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Thyristor bridge firing control equivalent time constant, T_A (s)")
    if _v in (None, ''):
        parts.append("Regulator lag time constant for first lead-lag block = 0")
    else:
        parts.append("Regulator lag time constant for first lead-lag block = " + _one(_v))
    # Maximum regulator output, V_Rmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum regulator output, V_Rmax (pu)")
    if _v in (None, ''):
        parts.append("Maximum regulator output = 5")
    else:
        parts.append("Maximum regulator output = " + _one(_v))
    # Minimum regulator output, V_Rmin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum regulator output, V_Rmin (pu)")
    if _v in (None, ''):
        parts.append("Minimum regulator output = -4.5")
    else:
        parts.append("Minimum regulator output = " + _one(_v))
    # Alternate OEL input locations (V_OEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate OEL input locations (V_OEL)")
    if _v is None:
        parts.append("OEL input location = Unused")
    elif _same(_v, "Unused"):
        parts.append("OEL input location = Unused")
    elif _same(_v, "Summation point at voltage reference"):
        parts.append("OEL input location = Summation point at voltage reference")
    elif _same(_v, "Take-over at voltage reference"):
        parts.append("OEL input location = Take-over at voltage reference")
    elif _same(_v, "Take-over at voltage regulator output"):
        parts.append("OEL input location = Take-over at voltage regulator output")
    else:
        parts.append("OEL input location = " + _one(_v))
    # Alternate UEL input locations (V_UEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate UEL input locations (V_UEL)")
    if _v is None:
        parts.append("UEL input location = Unused")
    elif _same(_v, "Unused"):
        parts.append("UEL input location = Unused")
    elif _same(_v, "Summation point at voltage reference"):
        parts.append("UEL input location = Summation point at voltage reference")
    elif _same(_v, "Take-over at voltage reference"):
        parts.append("UEL input location = Take-over at voltage reference")
    elif _same(_v, "Take-over at voltage regulator output"):
        parts.append("UEL input location = Take-over at voltage regulator output")
    else:
        parts.append("UEL input location = " + _one(_v))
    # Alternate SCL input locations (V_SCL)：选择量，按文档取值分支
    _v = _get(values, "Alternate SCL input locations (V_SCL)")
    if _v is None:
        parts.append("SCL input location = Unused")
    elif _same(_v, "Unused"):
        parts.append("SCL input location = Unused")
    elif _same(_v, "Summation point at voltage reference"):
        parts.append("SCL input location = Summation point at voltage reference")
    elif _same(_v, "Take-over at voltage reference"):
        parts.append("SCL input location = Take-over at voltage reference")
    elif _same(_v, "Take-over at voltage regulator output"):
        parts.append("SCL input location = Take-over at voltage regulator output")
    else:
        parts.append("SCL input location = " + _one(_v))
    # Minimum excitation limit gain, K_L (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum excitation limit gain, K_L (pu)")
    if _v in (None, ''):
        parts.append("Minimum excitation limit gain = 1")
    else:
        parts.append("Minimum excitation limit gain = " + _one(_v))
    # Maximum excitation limit gain, K_H (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum excitation limit gain, K_H (pu)")
    if _v in (None, ''):
        parts.append("Maximum excitation limit gain = 1")
    else:
        parts.append("Maximum excitation limit gain = " + _one(_v))
    # PI regulator feedback gain, K_IA (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "PI regulator feedback gain, K_IA (pu)")
    if _v in (None, ''):
        parts.append("PI regulator feedback gain = 1")
    else:
        parts.append("PI regulator feedback gain = " + _one(_v))
    # PI regulator feedback time constant, T_IA (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PI regulator feedback time constant, T_IA (s)")
    if _v in (None, ''):
        parts.append("PI regulator feedback time constant = 3")
    else:
        parts.append("PI regulator feedback time constant = " + _one(_v))

