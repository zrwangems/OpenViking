# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/SM Control/SM_ST3C.md
"""块描述：SM ST3C（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM ST3C"
TITLE = "SM ST3C"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_ST3C.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Discrete-time or continuous-time synchronous machine ST3C static excitation system with an automatic voltage regulator"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SM ST3C block implements a synchronous-machine-type ST3C static excitation system model in conformance with IEEE 421.5-2016[[1]](smst3c.html#mw_25026292-2bca-482f-900d-12835d9b31be)."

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
    ("Initial field voltage, Efd0 (pu)", "Initial field voltage, Efd0 (pu)", "Initial output voltage", "choice", "1"),
    ("Initial terminal voltage, Vt0 (pu)", "Initial terminal voltage, Vt0 (pu)", "Initial terminal voltage", "choice", "1"),
    ("Initial terminal current, It0 (pu)", "Initial terminal current, It0 (pu)", "Initial terminal current", "choice", "1"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Block sample time", "value", "-1"),
    ("Resistive component of load compensation, R_C (pu)", "Resistive component of load compensation, R_C (pu)", "Compensation resistance", "value", "0"),
    ("Reactance component of load compensation, X_C (pu)", "Reactance component of load compensation, X_C (pu)", "Compensation reactance", "value", "0"),
    ("Regulator input filter time constant, T_R (s)", "Regulator input filter time constant, T_R (s)", "Regulator time constant", "value", "0"),
    ("Voltage regulator gain, K_A (pu)", "Voltage regulator gain, K_A (pu)", "Regulator gain", "value", "200"),
    ("Regulator denominator (lag) time constant, T_B (s)", "Regulator denominator (lag) time constant, T_B (s)", "Regulator lag time constant for first lead-lag block", "value", "10"),
    ("Regulator numerator (lead) time constant, T_C (s)", "Regulator numerator (lead) time constant, T_C (s)", "Regulator lead time constant for first lead-lag block", "value", "1"),
    ("Voltage regulator proportional gain, K_PR (pu)", "Voltage regulator proportional gain, K_PR (pu)", "Regulator proportional gain", "value", "1"),
    ("Voltage regulator integral gain, K_IR (pu/s)", "Voltage regulator integral gain, K_IR (pu/s)", "Regulator integral gain", "value", "0"),
    ("Maximum voltage regulator output, V_PImax (pu)", "Maximum voltage regulator output, V_PImax (pu)", "Upper limit of regulator output for", "choice", "PI control 99"),
    ("Minimum voltage regulator output, V_PImin (pu)", "Minimum voltage regulator output, V_PImin (pu)", "Lower limit of regulator output for", "choice", "PI control -99"),
    ("Maximum regulator output, V_Rmax (pu)", "Maximum regulator output, V_Rmax (pu)", "Upper limit of regulator output", "choice", "10"),
    ("Minimum regulator output, V_Rmin (pu)", "Minimum regulator output, V_Rmin (pu)", "Lower limit of regulator output", "choice", "-10"),
    ("Maximum voltage error (regulator input), V_Imax (pu)", "Maximum voltage error (regulator input), V_Imax (pu)", "Voltage upper limit", "choice", "0.2"),
    ("Minimum voltage error (regulator input), V_Imax (pu)", "Minimum voltage error (regulator input), V_Imax (pu)", "Voltage lower limit", "choice", "-0.2"),
    ("Forward gain of inner loop field regulator, K_M (pu)", "Forward gain of inner loop field regulator, K_M (pu)", "Inner loop forward gain", "value", "7.93"),
    ("Forward time constant of inner loop field regulator, T_M (s)", "Forward time constant of inner loop field regulator, T_M (s)", "Inner loop forward time constant", "value", "0.4"),
    ("Maximum output of field current regulator, V_Mmax (pu)", "Maximum output of field current regulator, V_Mmax (pu)", "Upper limit of field current regulator output", "choice", "1"),
    ("Minimum regulator output, V_Mmin (pu)", "Minimum regulator output, V_Mmin (pu)", "Lower limit of field current regulator output", "choice", "0"),
    ("Feedback gain of field current regulator, K_G (pu)", "Feedback gain of field current regulator, K_G (pu)", "Feedback gain of field current regulator", "value", "1"),
    ("Maximum feedback voltage for field current regulator, V_Gmax (pu)", "Maximum feedback voltage for field current regulator, V_Gmax (pu)", "Maximum feedback voltage for field current regulator", "value", "5.8"),
    ("Alternate OEL input locations (V_OEL)", "Alternate OEL input locations (V_OEL)", "OEL input location", "choice", "Unused"),
    ("Alternate UEL input locations (V_UEL)", "Alternate UEL input locations (V_UEL)", "UEL input location", "choice", "Unused"),
    ("Alternate SCL input locations (V_SCL)", "Alternate SCL input locations (V_SCL)", "SCL input location", "choice", "Unused"),
    ("Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor", "value", "0.2"),
    ("Potential circuit (voltage) gain coefficient, K_P (pu)", "Potential circuit (voltage) gain coefficient, K_P (pu)", "Potential circuit voltage gain coefficient", "value", "6.15"),
    ("Compound circuit (current) gain coefficient, K_I (pu)", "Compound circuit (current) gain coefficient, K_I (pu)", "Potential circuit current gain coefficient", "value", "0"),
    ("Reactance associated with potential source, X_L (pu)", "Reactance associated with potential source, X_L (pu)", "Potential source reactance", "value", "0.081"),
    ("Potential circuit phase angle (degrees)", "Potential circuit phase angle (degrees)", "Potential circuit phase angle", "value", "0"),
    ("Maximum available exciter voltage, V_Bmax (pu)", "Maximum available exciter voltage, V_Bmax (pu)", "Upper limit of exciter voltage", "value", "6.9"),
    ("Power source selector", "Power source selector", "Power source selector Position", "value", "A: power source derived from generator terminal voltage"),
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
        parts.append("Initial output voltage = 1")
    elif _same(_v, "1"):
        parts.append("Initial output voltage = 1")
    elif _same(_v, "real number"):
        parts.append("Initial output voltage = real number")
    else:
        parts.append("Initial output voltage = " + _one(_v))
    # Initial terminal voltage, Vt0 (pu)：选择量，按文档取值分支
    _v = _get(values, "Initial terminal voltage, Vt0 (pu)")
    if _v is None:
        parts.append("Initial terminal voltage = 1")
    elif _same(_v, "1"):
        parts.append("Initial terminal voltage = 1")
    elif _same(_v, "real number"):
        parts.append("Initial terminal voltage = real number")
    else:
        parts.append("Initial terminal voltage = " + _one(_v))
    # Initial terminal current, It0 (pu)：选择量，按文档取值分支
    _v = _get(values, "Initial terminal current, It0 (pu)")
    if _v is None:
        parts.append("Initial terminal current = 1")
    elif _same(_v, "1"):
        parts.append("Initial terminal current = 1")
    elif _same(_v, "real number"):
        parts.append("Initial terminal current = real number")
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
    # Voltage regulator gain, K_A (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator gain, K_A (pu)")
    if _v in (None, ''):
        parts.append("Regulator gain = 200")
    else:
        parts.append("Regulator gain = " + _one(_v))
    # Regulator denominator (lag) time constant, T_B (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator denominator (lag) time constant, T_B (s)")
    if _v in (None, ''):
        parts.append("Regulator lag time constant for first lead-lag block = 10")
    else:
        parts.append("Regulator lag time constant for first lead-lag block = " + _one(_v))
    # Regulator numerator (lead) time constant, T_C (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator numerator (lead) time constant, T_C (s)")
    if _v in (None, ''):
        parts.append("Regulator lead time constant for first lead-lag block = 1")
    else:
        parts.append("Regulator lead time constant for first lead-lag block = " + _one(_v))
    # Voltage regulator proportional gain, K_PR (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator proportional gain, K_PR (pu)")
    if _v in (None, ''):
        parts.append("Regulator proportional gain = 1")
    else:
        parts.append("Regulator proportional gain = " + _one(_v))
    # Voltage regulator integral gain, K_IR (pu/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator integral gain, K_IR (pu/s)")
    if _v in (None, ''):
        parts.append("Regulator integral gain = 0")
    else:
        parts.append("Regulator integral gain = " + _one(_v))
    # Maximum voltage regulator output, V_PImax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum voltage regulator output, V_PImax (pu)")
    if _v is None:
        parts.append("Upper limit of regulator output for = PI control 99")
    elif _same(_v, "PI control 99"):
        parts.append("Upper limit of regulator output for = PI control 99")
    elif _same(_v, "real number"):
        parts.append("Upper limit of regulator output for = real number")
    else:
        parts.append("Upper limit of regulator output for = " + _one(_v))
    # Minimum voltage regulator output, V_PImin (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum voltage regulator output, V_PImin (pu)")
    if _v is None:
        parts.append("Lower limit of regulator output for = PI control -99")
    elif _same(_v, "PI control -99"):
        parts.append("Lower limit of regulator output for = PI control -99")
    elif _same(_v, "real number"):
        parts.append("Lower limit of regulator output for = real number")
    else:
        parts.append("Lower limit of regulator output for = " + _one(_v))
    # Maximum regulator output, V_Rmax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum regulator output, V_Rmax (pu)")
    if _v is None:
        parts.append("Upper limit of regulator output = 10")
    elif _same(_v, "10"):
        parts.append("Upper limit of regulator output = 10")
    elif _same(_v, "real number"):
        parts.append("Upper limit of regulator output = real number")
    else:
        parts.append("Upper limit of regulator output = " + _one(_v))
    # Minimum regulator output, V_Rmin (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum regulator output, V_Rmin (pu)")
    if _v is None:
        parts.append("Lower limit of regulator output = -10")
    elif _same(_v, "-10"):
        parts.append("Lower limit of regulator output = -10")
    elif _same(_v, "real number"):
        parts.append("Lower limit of regulator output = real number")
    else:
        parts.append("Lower limit of regulator output = " + _one(_v))
    # Maximum voltage error (regulator input), V_Imax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum voltage error (regulator input), V_Imax (pu)")
    if _v is None:
        parts.append("Voltage upper limit = 0.2")
    elif _same(_v, "0.2"):
        parts.append("Voltage upper limit = 0.2")
    elif _same(_v, "real number"):
        parts.append("Voltage upper limit = real number")
    else:
        parts.append("Voltage upper limit = " + _one(_v))
    # Minimum voltage error (regulator input), V_Imax (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum voltage error (regulator input), V_Imax (pu)")
    if _v is None:
        parts.append("Voltage lower limit = -0.2")
    elif _same(_v, "-0.2"):
        parts.append("Voltage lower limit = -0.2")
    elif _same(_v, "real number"):
        parts.append("Voltage lower limit = real number")
    else:
        parts.append("Voltage lower limit = " + _one(_v))
    # Forward gain of inner loop field regulator, K_M (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Forward gain of inner loop field regulator, K_M (pu)")
    if _v in (None, ''):
        parts.append("Inner loop forward gain = 7.93")
    else:
        parts.append("Inner loop forward gain = " + _one(_v))
    # Forward time constant of inner loop field regulator, T_M (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Forward time constant of inner loop field regulator, T_M (s)")
    if _v in (None, ''):
        parts.append("Inner loop forward time constant = 0.4")
    else:
        parts.append("Inner loop forward time constant = " + _one(_v))
    # Maximum output of field current regulator, V_Mmax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum output of field current regulator, V_Mmax (pu)")
    if _v is None:
        parts.append("Upper limit of field current regulator output = 1")
    elif _same(_v, "1"):
        parts.append("Upper limit of field current regulator output = 1")
    elif _same(_v, "real number"):
        parts.append("Upper limit of field current regulator output = real number")
    else:
        parts.append("Upper limit of field current regulator output = " + _one(_v))
    # Minimum regulator output, V_Mmin (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum regulator output, V_Mmin (pu)")
    if _v is None:
        parts.append("Lower limit of field current regulator output = 0")
    elif _same(_v, "0"):
        parts.append("Lower limit of field current regulator output = 0")
    elif _same(_v, "real number"):
        parts.append("Lower limit of field current regulator output = real number")
    else:
        parts.append("Lower limit of field current regulator output = " + _one(_v))
    # Feedback gain of field current regulator, K_G (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Feedback gain of field current regulator, K_G (pu)")
    if _v in (None, ''):
        parts.append("Feedback gain of field current regulator = 1")
    else:
        parts.append("Feedback gain of field current regulator = " + _one(_v))
    # Maximum feedback voltage for field current regulator, V_Gmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum feedback voltage for field current regulator, V_Gmax (pu)")
    if _v in (None, ''):
        parts.append("Maximum feedback voltage for field current regulator = 5.8")
    else:
        parts.append("Maximum feedback voltage for field current regulator = " + _one(_v))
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
        parts.append("Rectifier loading factor = 0.2")
    else:
        parts.append("Rectifier loading factor = " + _one(_v))
    # Potential circuit (voltage) gain coefficient, K_P (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Potential circuit (voltage) gain coefficient, K_P (pu)")
    if _v in (None, ''):
        parts.append("Potential circuit voltage gain coefficient = 6.15")
    else:
        parts.append("Potential circuit voltage gain coefficient = " + _one(_v))
    # Compound circuit (current) gain coefficient, K_I (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Compound circuit (current) gain coefficient, K_I (pu)")
    if _v in (None, ''):
        parts.append("Potential circuit current gain coefficient = 0")
    else:
        parts.append("Potential circuit current gain coefficient = " + _one(_v))
    # Reactance associated with potential source, X_L (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reactance associated with potential source, X_L (pu)")
    if _v in (None, ''):
        parts.append("Potential source reactance = 0.081")
    else:
        parts.append("Potential source reactance = " + _one(_v))
    # Potential circuit phase angle (degrees)：要填值或数据，取实例值或占位符
    _v = _get(values, "Potential circuit phase angle (degrees)")
    if _v in (None, ''):
        parts.append("Potential circuit phase angle = 0")
    else:
        parts.append("Potential circuit phase angle = " + _one(_v))
    # Maximum available exciter voltage, V_Bmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum available exciter voltage, V_Bmax (pu)")
    if _v in (None, ''):
        parts.append("Upper limit of exciter voltage = 6.9")
    else:
        parts.append("Upper limit of exciter voltage = " + _one(_v))
    # Power source selector：要填值或数据，取实例值或占位符
    _v = _get(values, "Power source selector")
    if _v in (None, ''):
        parts.append("Power source selector Position = A: power source derived from generator terminal voltage")
    else:
        parts.append("Power source selector Position = " + _one(_v))

