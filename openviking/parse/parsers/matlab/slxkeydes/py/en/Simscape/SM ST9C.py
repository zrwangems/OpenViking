# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/SM Control/SM_ST9C.md
"""块描述：SM ST9C（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM ST9C"
TITLE = "SM ST9C"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_ST9C.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Discrete-time or continuous-time synchronous machine ST9C static excitation system with automatic voltage regulator"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SM ST9C block implements a synchronous-machine-type ST9C static excitation system model in conformance with IEEE 421.5-2016 [[1]](smst9c.html#mw_a8538665-3958-42e0-a702-e9c9cdae9f6e)."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V_REF", "input", "Voltage reference scalar"),
    ("V_S", "input", "Input from stabilizer scalar"),
    ("V_T", "input", "Terminal voltage scalar"),
    ("I_T", "input", "Terminal current scalar"),
    ("V_OEL", "input", "Overexcitation limit signal scalar"),
    ("V_UEL", "input", "Underexcitation limit signal scalar"),
    ("V_SCLsum", "input", "Summation point stator current limit signal scalar"),
    ("V_SCLoel", "input", "Take-over stator current limit (OEL) scalar"),
    ("V_SCLuel", "input", "Take-over stator current limit (UEL) scalar"),
    ("Ifd_pu", "input", "Measured field current scalar"),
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
    ("Initial terminal voltage, Vt0 (pu)", "Initial terminal voltage, Vt0 (pu)", "Initial terminal voltage", "value", "1"),
    ("Initial terminal current, It0 (pu)", "Initial terminal current, It0 (pu)", "Initial terminal current", "value", "1"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Block sample time", "value", "-1"),
    ("Resistive component of load compensation, R_C (pu)", "Resistive component of load compensation, R_C (pu)", "Compensation resistance", "value", "0"),
    ("Reactance component of load compensation, X_C (pu)", "Reactance component of load compensation, X_C (pu)", "Compensation reactance", "value", "0"),
    ("Regulator input filter time constant, T_R (s)", "Regulator input filter time constant, T_R (s)", "Regulator time constant", "value", "0"),
    ("Time constant of differential part of AVR, T_CD (s)", "Time constant of differential part of AVR, T_CD (s)", "Time constant of differential part of", "value", "AVR 0.06"),
    ("RegFilter time constant of differential part of AVR, T_BD (s)", "RegFilter time constant of differential part of AVR, T_BD (s)", "Filter time constant of differential part of", "value", "AVR 0.03"),
    ("Dead-band for differential part influence on AVR, Z_A (1)", "Dead-band for differential part influence on AVR, Z_A (1)", "Dead-band for differential part influence on", "value", "AVR 0.036"),
    ("AVR gain, K_A (1)", "AVR gain, K_A (1)", "AVR gain", "value", "12"),
    ("Gain associated with activation of takeover UEL, K_U (1)", "Gain associated with activation of takeover UEL, K_U (1)", "Gain associated with activation of takeover", "value", "UEL 10000"),
    ("Time constant of AVR, T_A (s)", "Time constant of AVR, T_A (s)", "Time constant of", "value", "AVR 2"),
    ("Time constant of underexcitation limiter, T_AUEL (s)", "Time constant of underexcitation limiter, T_AUEL (s)", "Time constant of underexcitation limiter", "value", "2"),
    ("Maximum regulator output, V_Rmax (pu)", "Maximum regulator output, V_Rmax (pu)", "Maximum regulator output", "value", "1"),
    ("Minimum regulator output, V_Rmin (pu)", "Minimum regulator output, V_Rmin (pu)", "Minimum regulator output", "value", "-0.866"),
    ("Power converter gain (proportional to supply voltage), K_AS (pu)", "Power converter gain (proportional to supply voltage), K_AS (pu)", "Power converter gain", "value", "6.1"),
    ("Equivalent time constant of power converter firing control, T_AS (s)", "Equivalent time constant of power converter firing control, T_AS (s)", "Time constant of power converter firing control", "value", "0.0018"),
    ("Alternate OEL input locations (V_OEL)", "Alternate OEL input locations (V_OEL)", "OEL input location", "choice", "Unused"),
    ("Alternate UEL input locations (V_UEL)", "Alternate UEL input locations (V_UEL)", "UEL input location", "choice", "Unused"),
    ("Alternate SCL input locations (V_SCL)", "Alternate SCL input locations (V_SCL)", "SCL input location", "choice", "Unused"),
    ("Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor", "value", "0"),
    ("Potential circuit (voltage) gain coefficient, K_P (pu)", "Potential circuit (voltage) gain coefficient, K_P (pu)", "Potential circuit voltage gain coefficient", "value", "1"),
    ("Potential circuit (current) gain coefficient, K_I (pu)", "Potential circuit (current) gain coefficient, K_I (pu)", "Potential circuit current gain coefficient", "value", "0"),
    ("Reactance associated with the compound source, X_L (pu)", "Reactance associated with the compound source, X_L (pu)", "Compound source reactance", "value", "0"),
    ("Potential circuit phase angle (degrees)", "Potential circuit phase angle (degrees)", "Potential circuit phase angle", "value", "0"),
    ("Maximum limit on exciter voltage based on supply condition, V_Bmax (pu)", "Maximum limit on exciter voltage based on supply condition, V_Bmax (pu)", "Exciter voltage upper limit", "value", "11.63"),
    ("Switch to select exciter supply configuration", "Switch to select exciter supply configuration", "Power source selector Position", "value", "A: power source derived from generator terminal voltage"),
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
    # Initial terminal voltage, Vt0 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial terminal voltage, Vt0 (pu)")
    if _v in (None, ''):
        parts.append("Initial terminal voltage = 1")
    else:
        parts.append("Initial terminal voltage = " + _one(_v))
    # Initial terminal current, It0 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial terminal current, It0 (pu)")
    if _v in (None, ''):
        parts.append("Initial terminal current = 1")
    else:
        parts.append("Initial terminal current = " + _one(_v))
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
    # Time constant of differential part of AVR, T_CD (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time constant of differential part of AVR, T_CD (s)")
    if _v in (None, ''):
        parts.append("Time constant of differential part of = AVR 0.06")
    else:
        parts.append("Time constant of differential part of = " + _one(_v))
    # RegFilter time constant of differential part of AVR, T_BD (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "RegFilter time constant of differential part of AVR, T_BD (s)")
    if _v in (None, ''):
        parts.append("Filter time constant of differential part of = AVR 0.03")
    else:
        parts.append("Filter time constant of differential part of = " + _one(_v))
    # Dead-band for differential part influence on AVR, Z_A (1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Dead-band for differential part influence on AVR, Z_A (1)")
    if _v in (None, ''):
        parts.append("Dead-band for differential part influence on = AVR 0.036")
    else:
        parts.append("Dead-band for differential part influence on = " + _one(_v))
    # AVR gain, K_A (1)：要填值或数据，取实例值或占位符
    _v = _get(values, "AVR gain, K_A (1)")
    if _v in (None, ''):
        parts.append("AVR gain = 12")
    else:
        parts.append("AVR gain = " + _one(_v))
    # Gain associated with activation of takeover UEL, K_U (1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain associated with activation of takeover UEL, K_U (1)")
    if _v in (None, ''):
        parts.append("Gain associated with activation of takeover = UEL 10000")
    else:
        parts.append("Gain associated with activation of takeover = " + _one(_v))
    # Time constant of AVR, T_A (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time constant of AVR, T_A (s)")
    if _v in (None, ''):
        parts.append("Time constant of = AVR 2")
    else:
        parts.append("Time constant of = " + _one(_v))
    # Time constant of underexcitation limiter, T_AUEL (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time constant of underexcitation limiter, T_AUEL (s)")
    if _v in (None, ''):
        parts.append("Time constant of underexcitation limiter = 2")
    else:
        parts.append("Time constant of underexcitation limiter = " + _one(_v))
    # Maximum regulator output, V_Rmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum regulator output, V_Rmax (pu)")
    if _v in (None, ''):
        parts.append("Maximum regulator output = 1")
    else:
        parts.append("Maximum regulator output = " + _one(_v))
    # Minimum regulator output, V_Rmin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum regulator output, V_Rmin (pu)")
    if _v in (None, ''):
        parts.append("Minimum regulator output = -0.866")
    else:
        parts.append("Minimum regulator output = " + _one(_v))
    # Power converter gain (proportional to supply voltage), K_AS (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Power converter gain (proportional to supply voltage), K_AS (pu)")
    if _v in (None, ''):
        parts.append("Power converter gain = 6.1")
    else:
        parts.append("Power converter gain = " + _one(_v))
    # Equivalent time constant of power converter firing control, T_AS (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Equivalent time constant of power converter firing control, T_AS (s)")
    if _v in (None, ''):
        parts.append("Time constant of power converter firing control = 0.0018")
    else:
        parts.append("Time constant of power converter firing control = " + _one(_v))
    # Alternate OEL input locations (V_OEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate OEL input locations (V_OEL)")
    if _v is None:
        parts.append("OEL input location = Unused")
    elif _same(_v, "Unused"):
        parts.append("OEL input location = Unused")
    elif _same(_v, "Summation point"):
        parts.append("OEL input location = Summation point")
    elif _same(_v, "Take-over"):
        parts.append("OEL input location = Take-over")
    else:
        parts.append("OEL input location = " + _one(_v))
    # Alternate UEL input locations (V_UEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate UEL input locations (V_UEL)")
    if _v is None:
        parts.append("UEL input location = Unused")
    elif _same(_v, "Unused"):
        parts.append("UEL input location = Unused")
    elif _same(_v, "Summation point"):
        parts.append("UEL input location = Summation point")
    elif _same(_v, "Take-over"):
        parts.append("UEL input location = Take-over")
    else:
        parts.append("UEL input location = " + _one(_v))
    # Alternate SCL input locations (V_SCL)：选择量，按文档取值分支
    _v = _get(values, "Alternate SCL input locations (V_SCL)")
    if _v is None:
        parts.append("SCL input location = Unused")
    elif _same(_v, "Unused"):
        parts.append("SCL input location = Unused")
    elif _same(_v, "Summation point"):
        parts.append("SCL input location = Summation point")
    elif _same(_v, "Take-over"):
        parts.append("SCL input location = Take-over")
    else:
        parts.append("SCL input location = " + _one(_v))
    # Rectifier loading factor proportional to commutating reactance, K_C (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C (pu)")
    if _v in (None, ''):
        parts.append("Rectifier loading factor = 0")
    else:
        parts.append("Rectifier loading factor = " + _one(_v))
    # Potential circuit (voltage) gain coefficient, K_P (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Potential circuit (voltage) gain coefficient, K_P (pu)")
    if _v in (None, ''):
        parts.append("Potential circuit voltage gain coefficient = 1")
    else:
        parts.append("Potential circuit voltage gain coefficient = " + _one(_v))
    # Potential circuit (current) gain coefficient, K_I (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Potential circuit (current) gain coefficient, K_I (pu)")
    if _v in (None, ''):
        parts.append("Potential circuit current gain coefficient = 0")
    else:
        parts.append("Potential circuit current gain coefficient = " + _one(_v))
    # Reactance associated with the compound source, X_L (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reactance associated with the compound source, X_L (pu)")
    if _v in (None, ''):
        parts.append("Compound source reactance = 0")
    else:
        parts.append("Compound source reactance = " + _one(_v))
    # Potential circuit phase angle (degrees)：要填值或数据，取实例值或占位符
    _v = _get(values, "Potential circuit phase angle (degrees)")
    if _v in (None, ''):
        parts.append("Potential circuit phase angle = 0")
    else:
        parts.append("Potential circuit phase angle = " + _one(_v))
    # Maximum limit on exciter voltage based on supply condition, V_Bmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum limit on exciter voltage based on supply condition, V_Bmax (pu)")
    if _v in (None, ''):
        parts.append("Exciter voltage upper limit = 11.63")
    else:
        parts.append("Exciter voltage upper limit = " + _one(_v))
    # Switch to select exciter supply configuration：要填值或数据，取实例值或占位符
    _v = _get(values, "Switch to select exciter supply configuration")
    if _v in (None, ''):
        parts.append("Power source selector Position = A: power source derived from generator terminal voltage")
    else:
        parts.append("Power source selector Position = " + _one(_v))

