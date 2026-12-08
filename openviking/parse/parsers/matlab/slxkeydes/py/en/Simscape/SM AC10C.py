# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/SM Control/SM_AC10C.md
"""块描述：SM AC10C（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM AC10C"
TITLE = "SM AC10C"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_AC10C.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Discrete-time or continuous-time synchronous machine AC10C excitation system including an automatic voltage regulator and an exciter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SM AC10C block implements a synchronous machine type AC10C excitation system model in conformance with IEEE Std 421.5-2016 [[1]](smac10c.html#mw_00b3d07e-a9d3-4779-905a-7ecae276dd19)."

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
    ("Regulator input filter time constant, T_R (s)", "Regulator input filter time constant, T_R (s)", "Regulator time constant", "value", "0.01"),
    ("Regulator gain, K_R (pu)", "Regulator gain, K_R (pu)", "Regulator gain", "value", "600"),
    ("Voltage regulator denominator (lag) time constant 1, T_B1 (s)", "Voltage regulator denominator (lag) time constant 1, T_B1 (s)", "Regulator lag time constant 1", "value", "22.5"),
    ("Voltage regulator numerator (lead) time constant 1, T_C1 (s)", "Voltage regulator numerator (lead) time constant 1, T_C1 (s)", "Regulator lead time constant 1", "value", "3"),
    ("Voltage regulator denominator (lag) time constant 2, T_B2 (s)", "Voltage regulator denominator (lag) time constant 2, T_B2 (s)", "Regulator lag time constant 2", "value", "0.13"),
    ("Voltage regulator numerator (lead) time constant 2, T_C2 (s)", "Voltage regulator numerator (lead) time constant 2, T_C2 (s)", "Regulator lead time constant 2", "value", "0.9"),
    ("UEL regulator denominator (lag) time constant 1, T_UB1 (s)", "UEL regulator denominator (lag) time constant 1, T_UB1 (s)", "UEL regulator lag time constant 1 22.5", "value", None),
    ("UEL regulator numerator (lead) time constant 1, T_UC1 (s)", "UEL regulator numerator (lead) time constant 1, T_UC1 (s)", "UEL regulator lead time constant 1 3", "value", None),
    ("UEL regulator denominator (lag) time constant 2, T_UB2 (s)", "UEL regulator denominator (lag) time constant 2, T_UB2 (s)", "UEL regulator lag time constant 2 0.13", "value", None),
    ("UEL regulator numerator (lead) time constant 2, T_UC2 (s)", "UEL regulator numerator (lead) time constant 2, T_UC2 (s)", "UEL regulator lead time constant 2 0.9", "value", None),
    ("OEL regulator denominator (lag) time constant 1, T_OB1 (s)", "OEL regulator denominator (lag) time constant 1, T_OB1 (s)", "OEL regulator lag time constant 1 18", "value", None),
    ("OEL regulator numerator (lead) time constant 1, T_OC1 (s)", "OEL regulator numerator (lead) time constant 1, T_OC1 (s)", "OEL regulator lead time constant 1 0.9", "value", None),
    ("OEL regulator denominator (lag) time constant 2, T_OB2 (s)", "OEL regulator denominator (lag) time constant 2, T_OB2 (s)", "OEL regulator lag time constant 2 0.1", "value", None),
    ("OEL regulator numerator (lead) time constant 2, T_OC2 (s)", "OEL regulator numerator (lead) time constant 2, T_OC2 (s)", "OEL regulator lead time constant 2 0.1", "value", None),
    ("Maximum regulator output, V_Rmax (pu)", "Maximum regulator output, V_Rmax (pu)", "Maximum regulator output", "value", "40"),
    ("Minimum regulator output, V_Rmin (pu)", "Minimum regulator output, V_Rmin (pu)", "Minimum regulator output", "value", "-35"),
    ("Maximum PSS regulator output, V_RSmax (pu)", "Maximum PSS regulator output, V_RSmax (pu)", "Maximum", "value", "PSS regulator output 20"),
    ("Minimum PSS regulator output, V_RSmin (pu)", "Minimum PSS regulator output, V_RSmin (pu)", "Minimum", "value", "PSS regulator output -20"),
    ("Exciter field current regulator measurement time constant, T_EXC (s)", "Exciter field current regulator measurement time constant, T_EXC (s)", "Measurement time constant of exciter field current regulator", "value", "0"),
    ("Exciter field current regulator feedback gain, K_EXC (pu)", "Exciter field current regulator feedback gain, K_EXC (pu)", "Feedback gain of exciter field current regulator", "value", "1"),
    ("Exciter field current regulator proportional gain, K_CR (pu)", "Exciter field current regulator proportional gain, K_CR (pu)", "Proportional gain of exciter field current regulator", "value", "0"),
    ("Exciter field current regulator feedback selector SW_EXC", "Exciter field current regulator feedback selector SW_EXC", "Exciter field current regulator feedback selector Position A: feedback from generator field voltage", "value", "(E_FD)"),
    ("Exciter field current regulator numerator (lead) time constant, T_F1 (s)", "Exciter field current regulator numerator (lead) time constant, T_F1 (s)", "Lead time constant in exciter field current regulator", "value", "0.1"),
    ("Exciter field current regulator denominator (lag) time constant, T_F2 (s)", "Exciter field current regulator denominator (lag) time constant, T_F2 (s)", "Lag time constant in exciter field current regulator", "value", "0.1"),
    ("Exciter field current limiter feedback gain, K_VFE (pu)", "Exciter field current limiter feedback gain, K_VFE (pu)", "Exciter field current limiter gain", "value", "1"),
    ("Exciter field current limiter proportional gain, K_LIM (pu)", "Exciter field current limiter proportional gain, K_LIM (pu)", "Exciter field current proportional gain", "value", "0"),
    ("Exciter field current limiter reference, V_FELIM (pu)", "Exciter field current limiter reference, V_FELIM (pu)", "Reference of field current limiter of excitation system", "value", "20"),
    ("Alternate PSS input locations (V_S)", "Alternate PSS input locations (V_S)", "PSS input location", "choice", "Voltage error or after take-over limits"),
    ("Alternate OEL input locations (V_OEL)", "Alternate OEL input locations (V_OEL)", "OEL input location", "choice", "Take-over at voltage error"),
    ("Alternate UEL input locations (V_UEL)", "Alternate UEL input locations (V_UEL)", "UEL input location", "choice", "Take-over at voltage error"),
    ("Alternate SCL input locations (V_SCL)", "Alternate SCL input locations (V_SCL)", "SCL input location", "choice", "Take-over at voltage error"),
    ("Exciter field proportional constant, K_E (pu)", "Exciter field proportional constant, K_E (pu)", "Exciter field gain", "value", "1"),
    ("Exciter field time constant, T_E (s)", "Exciter field time constant, T_E (s)", "Exciter field time constant", "value", "1.3"),
    ("Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor", "value", "0.13"),
    ("Demagnetizing factor, function of exciter alternator reactances, K_D (pu)", "Demagnetizing factor, function of exciter alternator reactances, K_D (pu)", "Demagnetization factor", "value", "1.15"),
    ("Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "First saturation output voltage", "value", "10"),
    ("Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "First saturation lookup voltage", "value", "0.214"),
    ("Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "Second saturation output voltage", "value", "7.5"),
    ("Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "Second saturation lookup voltage", "value", "0.044"),
    ("Maximum exciter field current, V_FEmax (pu)", "Maximum exciter field current, V_FEmax (pu)", "Exciter upper limit", "value", "44"),
    ("Minimum exciter voltage output limit, V_Emin (pu)", "Minimum exciter voltage output limit, V_Emin (pu)", "Exciter lower limit", "value", "0"),
    ("Potential circuit gain coefficient, K_P (pu)", "Potential circuit gain coefficient, K_P (pu)", "Potential circuit gain coefficient", "value", "1"),
    ("Potential circuit phase angle (degrees)", "Potential circuit phase angle (degrees)", "Potential circuit phase angle", "value", "0"),
    ("Potential circuit (current) gain coefficient, K_I (pu)", "Potential circuit (current) gain coefficient, K_I (pu)", "Potential circuit current gain coefficient", "value", "0"),
    ("Reactance associated with potential source, X_L (pu)", "Reactance associated with potential source, X_L (pu)", "Reactance associated with potential source", "value", "0"),
    ("Rectifier loading factor proportional to commutating reactance, K_C1 (pu)", "Rectifier loading factor proportional to commutating reactance, K_C1 (pu)", "Rectifier loading factor proportional to commutating reactance", "value", "0"),
    ("Power source selector SW1", "Power source selector SW1", "Power source selector Position", "value", "B: power source independent of the terminal conditions"),
    ("Maximum available exciter voltage, V_B1max (pu)", "Maximum available exciter voltage, V_B1max (pu)", "Maximum available exciter field voltage", "value", "1.5"),
    ("Rectifier loading factor proportional to commutating reactance, K_C2 (pu)", "Rectifier loading factor proportional to commutating reactance, K_C2 (pu)", "Rectifier loading factor proportional to commutating reactance", "value", "0"),
    ("Additive potential circuit (current) gain coefficient, K_I2 (pu)", "Additive potential circuit (current) gain coefficient, K_I2 (pu)", "Additive circuit current gain coefficient", "value", "0"),
    ("Maximum available exciter voltage, V_B2max (pu)", "Maximum available exciter voltage, V_B2max (pu)", "Maximum available exciter voltage", "value", "0"),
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
        parts.append("Regulator time constant = 0.01")
    else:
        parts.append("Regulator time constant = " + _one(_v))
    # Regulator gain, K_R (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator gain, K_R (pu)")
    if _v in (None, ''):
        parts.append("Regulator gain = 600")
    else:
        parts.append("Regulator gain = " + _one(_v))
    # Voltage regulator denominator (lag) time constant 1, T_B1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator denominator (lag) time constant 1, T_B1 (s)")
    if _v in (None, ''):
        parts.append("Regulator lag time constant 1 = 22.5")
    else:
        parts.append("Regulator lag time constant 1 = " + _one(_v))
    # Voltage regulator numerator (lead) time constant 1, T_C1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator numerator (lead) time constant 1, T_C1 (s)")
    if _v in (None, ''):
        parts.append("Regulator lead time constant 1 = 3")
    else:
        parts.append("Regulator lead time constant 1 = " + _one(_v))
    # Voltage regulator denominator (lag) time constant 2, T_B2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator denominator (lag) time constant 2, T_B2 (s)")
    if _v in (None, ''):
        parts.append("Regulator lag time constant 2 = 0.13")
    else:
        parts.append("Regulator lag time constant 2 = " + _one(_v))
    # Voltage regulator numerator (lead) time constant 2, T_C2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator numerator (lead) time constant 2, T_C2 (s)")
    if _v in (None, ''):
        parts.append("Regulator lead time constant 2 = 0.9")
    else:
        parts.append("Regulator lead time constant 2 = " + _one(_v))
    # UEL regulator denominator (lag) time constant 1, T_UB1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "UEL regulator denominator (lag) time constant 1, T_UB1 (s)")
    if _v not in (None, ''):
        parts.append("UEL regulator lag time constant 1 22.5 = " + _one(_v))
    # UEL regulator numerator (lead) time constant 1, T_UC1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "UEL regulator numerator (lead) time constant 1, T_UC1 (s)")
    if _v not in (None, ''):
        parts.append("UEL regulator lead time constant 1 3 = " + _one(_v))
    # UEL regulator denominator (lag) time constant 2, T_UB2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "UEL regulator denominator (lag) time constant 2, T_UB2 (s)")
    if _v not in (None, ''):
        parts.append("UEL regulator lag time constant 2 0.13 = " + _one(_v))
    # UEL regulator numerator (lead) time constant 2, T_UC2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "UEL regulator numerator (lead) time constant 2, T_UC2 (s)")
    if _v not in (None, ''):
        parts.append("UEL regulator lead time constant 2 0.9 = " + _one(_v))
    # OEL regulator denominator (lag) time constant 1, T_OB1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "OEL regulator denominator (lag) time constant 1, T_OB1 (s)")
    if _v not in (None, ''):
        parts.append("OEL regulator lag time constant 1 18 = " + _one(_v))
    # OEL regulator numerator (lead) time constant 1, T_OC1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "OEL regulator numerator (lead) time constant 1, T_OC1 (s)")
    if _v not in (None, ''):
        parts.append("OEL regulator lead time constant 1 0.9 = " + _one(_v))
    # OEL regulator denominator (lag) time constant 2, T_OB2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "OEL regulator denominator (lag) time constant 2, T_OB2 (s)")
    if _v not in (None, ''):
        parts.append("OEL regulator lag time constant 2 0.1 = " + _one(_v))
    # OEL regulator numerator (lead) time constant 2, T_OC2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "OEL regulator numerator (lead) time constant 2, T_OC2 (s)")
    if _v not in (None, ''):
        parts.append("OEL regulator lead time constant 2 0.1 = " + _one(_v))
    # Maximum regulator output, V_Rmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum regulator output, V_Rmax (pu)")
    if _v in (None, ''):
        parts.append("Maximum regulator output = 40")
    else:
        parts.append("Maximum regulator output = " + _one(_v))
    # Minimum regulator output, V_Rmin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum regulator output, V_Rmin (pu)")
    if _v in (None, ''):
        parts.append("Minimum regulator output = -35")
    else:
        parts.append("Minimum regulator output = " + _one(_v))
    # Maximum PSS regulator output, V_RSmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum PSS regulator output, V_RSmax (pu)")
    if _v in (None, ''):
        parts.append("Maximum = PSS regulator output 20")
    else:
        parts.append("Maximum = " + _one(_v))
    # Minimum PSS regulator output, V_RSmin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum PSS regulator output, V_RSmin (pu)")
    if _v in (None, ''):
        parts.append("Minimum = PSS regulator output -20")
    else:
        parts.append("Minimum = " + _one(_v))
    # Exciter field current regulator measurement time constant, T_EXC (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current regulator measurement time constant, T_EXC (s)")
    if _v in (None, ''):
        parts.append("Measurement time constant of exciter field current regulator = 0")
    else:
        parts.append("Measurement time constant of exciter field current regulator = " + _one(_v))
    # Exciter field current regulator feedback gain, K_EXC (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current regulator feedback gain, K_EXC (pu)")
    if _v in (None, ''):
        parts.append("Feedback gain of exciter field current regulator = 1")
    else:
        parts.append("Feedback gain of exciter field current regulator = " + _one(_v))
    # Exciter field current regulator proportional gain, K_CR (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current regulator proportional gain, K_CR (pu)")
    if _v in (None, ''):
        parts.append("Proportional gain of exciter field current regulator = 0")
    else:
        parts.append("Proportional gain of exciter field current regulator = " + _one(_v))
    # Exciter field current regulator feedback selector SW_EXC：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current regulator feedback selector SW_EXC")
    if _v in (None, ''):
        parts.append("Exciter field current regulator feedback selector Position A: feedback from generator field voltage = (E_FD)")
    else:
        parts.append("Exciter field current regulator feedback selector Position A: feedback from generator field voltage = " + _one(_v))
    # Exciter field current regulator numerator (lead) time constant, T_F1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current regulator numerator (lead) time constant, T_F1 (s)")
    if _v in (None, ''):
        parts.append("Lead time constant in exciter field current regulator = 0.1")
    else:
        parts.append("Lead time constant in exciter field current regulator = " + _one(_v))
    # Exciter field current regulator denominator (lag) time constant, T_F2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current regulator denominator (lag) time constant, T_F2 (s)")
    if _v in (None, ''):
        parts.append("Lag time constant in exciter field current regulator = 0.1")
    else:
        parts.append("Lag time constant in exciter field current regulator = " + _one(_v))
    # Exciter field current limiter feedback gain, K_VFE (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current limiter feedback gain, K_VFE (pu)")
    if _v in (None, ''):
        parts.append("Exciter field current limiter gain = 1")
    else:
        parts.append("Exciter field current limiter gain = " + _one(_v))
    # Exciter field current limiter proportional gain, K_LIM (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current limiter proportional gain, K_LIM (pu)")
    if _v in (None, ''):
        parts.append("Exciter field current proportional gain = 0")
    else:
        parts.append("Exciter field current proportional gain = " + _one(_v))
    # Exciter field current limiter reference, V_FELIM (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current limiter reference, V_FELIM (pu)")
    if _v in (None, ''):
        parts.append("Reference of field current limiter of excitation system = 20")
    else:
        parts.append("Reference of field current limiter of excitation system = " + _one(_v))
    # Alternate PSS input locations (V_S)：选择量，按文档取值分支
    _v = _get(values, "Alternate PSS input locations (V_S)")
    if _v is None:
        parts.append("PSS input location = Voltage error or after take-over limits")
    elif _same(_v, "Voltage error or after take-over limits"):
        parts.append("PSS input location = Voltage error or after take-over limits")
    elif _same(_v, "Voltage error calculation"):
        parts.append("PSS input location = Voltage error calculation")
    elif _same(_v, "Output of AVR (after take-over limits)"):
        parts.append("PSS input location = Output of AVR (after take-over limits)")
    else:
        parts.append("PSS input location = " + _one(_v))
    # Alternate OEL input locations (V_OEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate OEL input locations (V_OEL)")
    if _v is None:
        parts.append("OEL input location = Take-over at voltage error")
    elif _same(_v, "Take-over at voltage error"):
        parts.append("OEL input location = Take-over at voltage error")
    elif _same(_v, "Summation point at voltage error"):
        parts.append("OEL input location = Summation point at voltage error")
    elif _same(_v, "Unused"):
        parts.append("OEL input location = Unused")
    elif _same(_v, "Take-over at voltage regulator output"):
        parts.append("OEL input location = Take-over at voltage regulator output")
    else:
        parts.append("OEL input location = " + _one(_v))
    # Alternate UEL input locations (V_UEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate UEL input locations (V_UEL)")
    if _v is None:
        parts.append("UEL input location = Take-over at voltage error")
    elif _same(_v, "Take-over at voltage error"):
        parts.append("UEL input location = Take-over at voltage error")
    elif _same(_v, "Summation point at voltage error"):
        parts.append("UEL input location = Summation point at voltage error")
    elif _same(_v, "Unused"):
        parts.append("UEL input location = Unused")
    elif _same(_v, "Take-over at voltage regulator output"):
        parts.append("UEL input location = Take-over at voltage regulator output")
    else:
        parts.append("UEL input location = " + _one(_v))
    # Alternate SCL input locations (V_SCL)：选择量，按文档取值分支
    _v = _get(values, "Alternate SCL input locations (V_SCL)")
    if _v is None:
        parts.append("SCL input location = Take-over at voltage error")
    elif _same(_v, "Take-over at voltage error"):
        parts.append("SCL input location = Take-over at voltage error")
    elif _same(_v, "Summation point at voltage error"):
        parts.append("SCL input location = Summation point at voltage error")
    elif _same(_v, "Unused"):
        parts.append("SCL input location = Unused")
    elif _same(_v, "Take-over at voltage regulator output"):
        parts.append("SCL input location = Take-over at voltage regulator output")
    else:
        parts.append("SCL input location = " + _one(_v))
    # Exciter field proportional constant, K_E (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field proportional constant, K_E (pu)")
    if _v in (None, ''):
        parts.append("Exciter field gain = 1")
    else:
        parts.append("Exciter field gain = " + _one(_v))
    # Exciter field time constant, T_E (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field time constant, T_E (s)")
    if _v in (None, ''):
        parts.append("Exciter field time constant = 1.3")
    else:
        parts.append("Exciter field time constant = " + _one(_v))
    # Rectifier loading factor proportional to commutating reactance, K_C (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C (pu)")
    if _v in (None, ''):
        parts.append("Rectifier loading factor = 0.13")
    else:
        parts.append("Rectifier loading factor = " + _one(_v))
    # Demagnetizing factor, function of exciter alternator reactances, K_D (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Demagnetizing factor, function of exciter alternator reactances, K_D (pu)")
    if _v in (None, ''):
        parts.append("Demagnetization factor = 1.15")
    else:
        parts.append("Demagnetization factor = " + _one(_v))
    # Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)")
    if _v in (None, ''):
        parts.append("First saturation output voltage = 10")
    else:
        parts.append("First saturation output voltage = " + _one(_v))
    # Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)")
    if _v in (None, ''):
        parts.append("First saturation lookup voltage = 0.214")
    else:
        parts.append("First saturation lookup voltage = " + _one(_v))
    # Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)")
    if _v in (None, ''):
        parts.append("Second saturation output voltage = 7.5")
    else:
        parts.append("Second saturation output voltage = " + _one(_v))
    # Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)")
    if _v in (None, ''):
        parts.append("Second saturation lookup voltage = 0.044")
    else:
        parts.append("Second saturation lookup voltage = " + _one(_v))
    # Maximum exciter field current, V_FEmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum exciter field current, V_FEmax (pu)")
    if _v in (None, ''):
        parts.append("Exciter upper limit = 44")
    else:
        parts.append("Exciter upper limit = " + _one(_v))
    # Minimum exciter voltage output limit, V_Emin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum exciter voltage output limit, V_Emin (pu)")
    if _v in (None, ''):
        parts.append("Exciter lower limit = 0")
    else:
        parts.append("Exciter lower limit = " + _one(_v))
    # Potential circuit gain coefficient, K_P (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Potential circuit gain coefficient, K_P (pu)")
    if _v in (None, ''):
        parts.append("Potential circuit gain coefficient = 1")
    else:
        parts.append("Potential circuit gain coefficient = " + _one(_v))
    # Potential circuit phase angle (degrees)：要填值或数据，取实例值或占位符
    _v = _get(values, "Potential circuit phase angle (degrees)")
    if _v in (None, ''):
        parts.append("Potential circuit phase angle = 0")
    else:
        parts.append("Potential circuit phase angle = " + _one(_v))
    # Potential circuit (current) gain coefficient, K_I (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Potential circuit (current) gain coefficient, K_I (pu)")
    if _v in (None, ''):
        parts.append("Potential circuit current gain coefficient = 0")
    else:
        parts.append("Potential circuit current gain coefficient = " + _one(_v))
    # Reactance associated with potential source, X_L (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reactance associated with potential source, X_L (pu)")
    if _v in (None, ''):
        parts.append("Reactance associated with potential source = 0")
    else:
        parts.append("Reactance associated with potential source = " + _one(_v))
    # Rectifier loading factor proportional to commutating reactance, K_C1 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C1 (pu)")
    if _v in (None, ''):
        parts.append("Rectifier loading factor proportional to commutating reactance = 0")
    else:
        parts.append("Rectifier loading factor proportional to commutating reactance = " + _one(_v))
    # Power source selector SW1：要填值或数据，取实例值或占位符
    _v = _get(values, "Power source selector SW1")
    if _v in (None, ''):
        parts.append("Power source selector Position = B: power source independent of the terminal conditions")
    else:
        parts.append("Power source selector Position = " + _one(_v))
    # Maximum available exciter voltage, V_B1max (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum available exciter voltage, V_B1max (pu)")
    if _v in (None, ''):
        parts.append("Maximum available exciter field voltage = 1.5")
    else:
        parts.append("Maximum available exciter field voltage = " + _one(_v))
    # Rectifier loading factor proportional to commutating reactance, K_C2 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C2 (pu)")
    if _v in (None, ''):
        parts.append("Rectifier loading factor proportional to commutating reactance = 0")
    else:
        parts.append("Rectifier loading factor proportional to commutating reactance = " + _one(_v))
    # Additive potential circuit (current) gain coefficient, K_I2 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Additive potential circuit (current) gain coefficient, K_I2 (pu)")
    if _v in (None, ''):
        parts.append("Additive circuit current gain coefficient = 0")
    else:
        parts.append("Additive circuit current gain coefficient = " + _one(_v))
    # Maximum available exciter voltage, V_B2max (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum available exciter voltage, V_B2max (pu)")
    if _v in (None, ''):
        parts.append("Maximum available exciter voltage = 0")
    else:
        parts.append("Maximum available exciter voltage = " + _one(_v))

