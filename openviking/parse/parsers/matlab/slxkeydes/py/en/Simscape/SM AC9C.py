# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/SM Control/SM_AC9C.md
"""块描述：SM AC9C（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM AC9C"
TITLE = "SM AC9C"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_AC9C.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Discrete-time or continuous-time synchronous machine AC9C excitation system including an automatic voltage regulator and an exciter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SM AC9C block implements a synchronous machine type AC9C excitation system model in conformance with Std IEEE 421.5-2016 [[1]](smac9c.html#mw_cf4831ed-3dbf-41fd-ab5a-d1b7b9abcd23)."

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
    ("Voltage regulator proportional gain, K_PR (pu)", "Voltage regulator proportional gain, K_PR (pu)", "Proportional gain of the voltage regulator 10", "value", None),
    ("Voltage regulator integral gain, K_IR (pu/s)", "Voltage regulator integral gain, K_IR (pu/s)", "Integral gain of the voltage regulator 10", "value", None),
    ("Voltage regulator derivative gain, K_DR (pu.s)", "Voltage regulator derivative gain, K_DR (pu.s)", "Derivative gain of the voltage regulator 0", "value", None),
    ("Lag time constant for derivative channel of PID controller, T_DR (s)", "Lag time constant for derivative channel of PID controller, T_DR (s)", "Lag time constant for", "value", "PID derivative channel 0.01"),
    ("Maximum voltage regulator output, V_PIDmax (pu)", "Maximum voltage regulator output, V_PIDmax (pu)", "Maximum output of", "value", "PID regulator 1.6"),
    ("Minimum voltage regulator output, V_PIDmin (pu)", "Minimum voltage regulator output, V_PIDmin (pu)", "Minimum output of", "value", "PID regulator 0"),
    ("Field current regulator proportional gain, K_PA (pu)", "Field current regulator proportional gain, K_PA (pu)", "Proportional gain of the field current regulator", "value", "4"),
    ("Field current regulator integral gain, K_IA (pu/s)", "Field current regulator integral gain, K_IA (pu/s)", "Integral gain of the field current regulator", "value", "0"),
    ("Maximum current regulator output, V_Amax (pu)", "Maximum current regulator output, V_Amax (pu)", "Maximum current regulator output", "value", "0.996"),
    ("Minimum current regulator output, V_Amin (pu)", "Minimum current regulator output, V_Amin (pu)", "Minimum current regulator output", "value", "-0.866"),
    ("Controlled rectifier bridge equivalent gain, K_A (pu)", "Controlled rectifier bridge equivalent gain, K_A (pu)", "Rectifier bridge gain", "value", "20"),
    ("Controlled rectifier bridge equivalent time constant, T_A (s)", "Controlled rectifier bridge equivalent time constant, T_A (s)", "Rectifier bridge time constant", "value", "0.0018"),
    ("Maximum rectifier bridge output, V_Rmax (pu)", "Maximum rectifier bridge output, V_Rmax (pu)", "Upper limit of the rectifier bridge output", "value", "19.92"),
    ("Minimum rectifier bridge output, V_Rmin (pu)", "Minimum rectifier bridge output, V_Rmin (pu)", "Lower limit of the rectifier bridge output", "value", "-17.32"),
    ("Exciter field current feedback gain, K_F (pu)", "Exciter field current feedback gain, K_F (pu)", "Exciter field current feedback gain", "value", "0.2"),
    ("Field current feedback time constant, T_F (s)", "Field current feedback time constant, T_F (s)", "Feedback time constant", "value", "0.01"),
    ("Free wheel equivalent feedback gain, K_FW (pu)", "Free wheel equivalent feedback gain, K_FW (pu)", "Free wheel feedback gain", "value", "0"),
    ("Maximum free wheel feedback, V_FWmax (pu)", "Maximum free wheel feedback, V_FWmax (pu)", "Upper limit of the free wheel feedback", "value", "10"),
    ("Minimum free wheel feedback, V_FWmin (pu)", "Minimum free wheel feedback, V_FWmin (pu)", "Lower limit of the free wheel feedback", "value", "0"),
    ("Power stage type selector, S_CT", "Power stage type selector, S_CT", "Option to select power stage type", "choice", "Thyristor bridge"),
    ("Voltage limit, V_lim1 (pu)", "Voltage limit, V_lim1 (pu)", "First automatic voltage regulator limit 0", "value", None),
    ("Voltage limit, V_lim2 (pu)", "Voltage limit, V_lim2 (pu)", "Second automatic voltage regulator limit -0.1", "value", None),
    ("Alternate OEL input locations (V_OEL)", "Alternate OEL input locations (V_OEL)", "OEL input location", "choice", "Unused"),
    ("Alternate UEL input locations (V_UEL)", "Alternate UEL input locations (V_UEL)", "UEL input location", "choice", "Unused"),
    ("Alternate SCL input locations (V_SCL)", "Alternate SCL input locations (V_SCL)", "SCL input location", "choice", "Unused"),
    ("Exciter field proportional constant, K_E (pu)", "Exciter field proportional constant, K_E (pu)", "Exciter field gain", "value", "1"),
    ("Exciter field time constant, T_E (s)", "Exciter field time constant, T_E (s)", "Exciter field time constant", "value", "1"),
    ("Diode bridge loading factor proportional to commutating reactance, K_C (pu)", "Diode bridge loading factor proportional to commutating reactance, K_C (pu)", "Diode bridge loading factor", "value", "0"),
    ("Demagnetizing factor, function of exciter alternator reactances, K_D (pu)", "Demagnetizing factor, function of exciter alternator reactances, K_D (pu)", "Demagnetization factor", "value", "1"),
    ("Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "First saturation output voltage", "value", "4.167"),
    ("Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "First saturation lookup voltage", "value", "0.001"),
    ("Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "Second saturation output voltage", "value", "3.125"),
    ("Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "Second saturation lookup voltage", "value", "0.01"),
    ("Exciter field current limit, V_FEmax (pu)", "Exciter field current limit, V_FEmax (pu)", "Exciter upper limit", "value", "16"),
    ("Minimum exciter output limit, V_Emin (pu)", "Minimum exciter output limit, V_Emin (pu)", "Exciter lower limit", "value", "0"),
    ("Potential circuit gain coefficient, K_P (pu)", "Potential circuit gain coefficient, K_P (pu)", "Potential circuit gain coefficient", "value", "1"),
    ("Potential circuit phase angle (degrees)", "Potential circuit phase angle (degrees)", "Potential circuit phase angle", "value", "0"),
    ("Compound circuit (current) gain coefficient, K_I (pu)", "Compound circuit (current) gain coefficient, K_I (pu)", "Compound circuit current gain coefficient", "value", "0"),
    ("Reactance associated with potential source, X_L (pu)", "Reactance associated with potential source, X_L (pu)", "Reactance associated with potential source", "value", "0"),
    ("Rectifier loading factor proportional to commutating reactance, K_C1 (pu)", "Rectifier loading factor proportional to commutating reactance, K_C1 (pu)", "Rectifier loading factor proportional to commutating reactance", "value", "0"),
    ("Power source selector SW1", "Power source selector SW1", "Power source selector Position", "value", "A: power source derived from terminal voltage"),
    ("Maximum available exciter field voltage, V_B1max (pu)", "Maximum available exciter field voltage, V_B1max (pu)", "Maximum available exciter field voltage", "value", "100"),
    ("Rectifier loading factor proportional to commutating reactance, K_C2 (pu)", "Rectifier loading factor proportional to commutating reactance, K_C2 (pu)", "Rectifier loading factor proportional to commutating reactance", "value", "0"),
    ("Compound circuit (current) gain coefficient, K_I2 (pu)", "Compound circuit (current) gain coefficient, K_I2 (pu)", "Compound circuit current gain coefficient", "value", "0"),
    ("Maximum available exciter field voltage, V_B2max (pu)", "Maximum available exciter field voltage, V_B2max (pu)", "Maximum available exciter field voltage", "value", "0"),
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
    # Voltage regulator proportional gain, K_PR (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator proportional gain, K_PR (pu)")
    if _v not in (None, ''):
        parts.append("Proportional gain of the voltage regulator 10 = " + _one(_v))
    # Voltage regulator integral gain, K_IR (pu/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator integral gain, K_IR (pu/s)")
    if _v not in (None, ''):
        parts.append("Integral gain of the voltage regulator 10 = " + _one(_v))
    # Voltage regulator derivative gain, K_DR (pu.s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator derivative gain, K_DR (pu.s)")
    if _v not in (None, ''):
        parts.append("Derivative gain of the voltage regulator 0 = " + _one(_v))
    # Lag time constant for derivative channel of PID controller, T_DR (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lag time constant for derivative channel of PID controller, T_DR (s)")
    if _v in (None, ''):
        parts.append("Lag time constant for = PID derivative channel 0.01")
    else:
        parts.append("Lag time constant for = " + _one(_v))
    # Maximum voltage regulator output, V_PIDmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum voltage regulator output, V_PIDmax (pu)")
    if _v in (None, ''):
        parts.append("Maximum output of = PID regulator 1.6")
    else:
        parts.append("Maximum output of = " + _one(_v))
    # Minimum voltage regulator output, V_PIDmin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum voltage regulator output, V_PIDmin (pu)")
    if _v in (None, ''):
        parts.append("Minimum output of = PID regulator 0")
    else:
        parts.append("Minimum output of = " + _one(_v))
    # Field current regulator proportional gain, K_PA (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Field current regulator proportional gain, K_PA (pu)")
    if _v in (None, ''):
        parts.append("Proportional gain of the field current regulator = 4")
    else:
        parts.append("Proportional gain of the field current regulator = " + _one(_v))
    # Field current regulator integral gain, K_IA (pu/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Field current regulator integral gain, K_IA (pu/s)")
    if _v in (None, ''):
        parts.append("Integral gain of the field current regulator = 0")
    else:
        parts.append("Integral gain of the field current regulator = " + _one(_v))
    # Maximum current regulator output, V_Amax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum current regulator output, V_Amax (pu)")
    if _v in (None, ''):
        parts.append("Maximum current regulator output = 0.996")
    else:
        parts.append("Maximum current regulator output = " + _one(_v))
    # Minimum current regulator output, V_Amin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum current regulator output, V_Amin (pu)")
    if _v in (None, ''):
        parts.append("Minimum current regulator output = -0.866")
    else:
        parts.append("Minimum current regulator output = " + _one(_v))
    # Controlled rectifier bridge equivalent gain, K_A (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Controlled rectifier bridge equivalent gain, K_A (pu)")
    if _v in (None, ''):
        parts.append("Rectifier bridge gain = 20")
    else:
        parts.append("Rectifier bridge gain = " + _one(_v))
    # Controlled rectifier bridge equivalent time constant, T_A (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Controlled rectifier bridge equivalent time constant, T_A (s)")
    if _v in (None, ''):
        parts.append("Rectifier bridge time constant = 0.0018")
    else:
        parts.append("Rectifier bridge time constant = " + _one(_v))
    # Maximum rectifier bridge output, V_Rmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum rectifier bridge output, V_Rmax (pu)")
    if _v in (None, ''):
        parts.append("Upper limit of the rectifier bridge output = 19.92")
    else:
        parts.append("Upper limit of the rectifier bridge output = " + _one(_v))
    # Minimum rectifier bridge output, V_Rmin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum rectifier bridge output, V_Rmin (pu)")
    if _v in (None, ''):
        parts.append("Lower limit of the rectifier bridge output = -17.32")
    else:
        parts.append("Lower limit of the rectifier bridge output = " + _one(_v))
    # Exciter field current feedback gain, K_F (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current feedback gain, K_F (pu)")
    if _v in (None, ''):
        parts.append("Exciter field current feedback gain = 0.2")
    else:
        parts.append("Exciter field current feedback gain = " + _one(_v))
    # Field current feedback time constant, T_F (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Field current feedback time constant, T_F (s)")
    if _v in (None, ''):
        parts.append("Feedback time constant = 0.01")
    else:
        parts.append("Feedback time constant = " + _one(_v))
    # Free wheel equivalent feedback gain, K_FW (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Free wheel equivalent feedback gain, K_FW (pu)")
    if _v in (None, ''):
        parts.append("Free wheel feedback gain = 0")
    else:
        parts.append("Free wheel feedback gain = " + _one(_v))
    # Maximum free wheel feedback, V_FWmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum free wheel feedback, V_FWmax (pu)")
    if _v in (None, ''):
        parts.append("Upper limit of the free wheel feedback = 10")
    else:
        parts.append("Upper limit of the free wheel feedback = " + _one(_v))
    # Minimum free wheel feedback, V_FWmin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum free wheel feedback, V_FWmin (pu)")
    if _v in (None, ''):
        parts.append("Lower limit of the free wheel feedback = 0")
    else:
        parts.append("Lower limit of the free wheel feedback = " + _one(_v))
    # Power stage type selector, S_CT：选择量，按文档取值分支
    _v = _get(values, "Power stage type selector, S_CT")
    if _v is None:
        parts.append("Option to select power stage type = Thyristor bridge")
    elif _same(_v, "Thyristor bridge"):
        parts.append("Option to select power stage type = Thyristor bridge")
    elif _same(_v, "Chopper converter"):
        parts.append("Option to select power stage type = Chopper converter")
    else:
        parts.append("Option to select power stage type = " + _one(_v))
    # Voltage limit, V_lim1 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage limit, V_lim1 (pu)")
    if _v not in (None, ''):
        parts.append("First automatic voltage regulator limit 0 = " + _one(_v))
    # Voltage limit, V_lim2 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage limit, V_lim2 (pu)")
    if _v not in (None, ''):
        parts.append("Second automatic voltage regulator limit -0.1 = " + _one(_v))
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
    # Exciter field proportional constant, K_E (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field proportional constant, K_E (pu)")
    if _v in (None, ''):
        parts.append("Exciter field gain = 1")
    else:
        parts.append("Exciter field gain = " + _one(_v))
    # Exciter field time constant, T_E (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field time constant, T_E (s)")
    if _v in (None, ''):
        parts.append("Exciter field time constant = 1")
    else:
        parts.append("Exciter field time constant = " + _one(_v))
    # Diode bridge loading factor proportional to commutating reactance, K_C (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Diode bridge loading factor proportional to commutating reactance, K_C (pu)")
    if _v in (None, ''):
        parts.append("Diode bridge loading factor = 0")
    else:
        parts.append("Diode bridge loading factor = " + _one(_v))
    # Demagnetizing factor, function of exciter alternator reactances, K_D (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Demagnetizing factor, function of exciter alternator reactances, K_D (pu)")
    if _v in (None, ''):
        parts.append("Demagnetization factor = 1")
    else:
        parts.append("Demagnetization factor = " + _one(_v))
    # Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)")
    if _v in (None, ''):
        parts.append("First saturation output voltage = 4.167")
    else:
        parts.append("First saturation output voltage = " + _one(_v))
    # Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)")
    if _v in (None, ''):
        parts.append("First saturation lookup voltage = 0.001")
    else:
        parts.append("First saturation lookup voltage = " + _one(_v))
    # Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)")
    if _v in (None, ''):
        parts.append("Second saturation output voltage = 3.125")
    else:
        parts.append("Second saturation output voltage = " + _one(_v))
    # Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)")
    if _v in (None, ''):
        parts.append("Second saturation lookup voltage = 0.01")
    else:
        parts.append("Second saturation lookup voltage = " + _one(_v))
    # Exciter field current limit, V_FEmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current limit, V_FEmax (pu)")
    if _v in (None, ''):
        parts.append("Exciter upper limit = 16")
    else:
        parts.append("Exciter upper limit = " + _one(_v))
    # Minimum exciter output limit, V_Emin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum exciter output limit, V_Emin (pu)")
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
    # Compound circuit (current) gain coefficient, K_I (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Compound circuit (current) gain coefficient, K_I (pu)")
    if _v in (None, ''):
        parts.append("Compound circuit current gain coefficient = 0")
    else:
        parts.append("Compound circuit current gain coefficient = " + _one(_v))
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
        parts.append("Power source selector Position = A: power source derived from terminal voltage")
    else:
        parts.append("Power source selector Position = " + _one(_v))
    # Maximum available exciter field voltage, V_B1max (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum available exciter field voltage, V_B1max (pu)")
    if _v in (None, ''):
        parts.append("Maximum available exciter field voltage = 100")
    else:
        parts.append("Maximum available exciter field voltage = " + _one(_v))
    # Rectifier loading factor proportional to commutating reactance, K_C2 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C2 (pu)")
    if _v in (None, ''):
        parts.append("Rectifier loading factor proportional to commutating reactance = 0")
    else:
        parts.append("Rectifier loading factor proportional to commutating reactance = " + _one(_v))
    # Compound circuit (current) gain coefficient, K_I2 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Compound circuit (current) gain coefficient, K_I2 (pu)")
    if _v in (None, ''):
        parts.append("Compound circuit current gain coefficient = 0")
    else:
        parts.append("Compound circuit current gain coefficient = " + _one(_v))
    # Maximum available exciter field voltage, V_B2max (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum available exciter field voltage, V_B2max (pu)")
    if _v in (None, ''):
        parts.append("Maximum available exciter field voltage = 0")
    else:
        parts.append("Maximum available exciter field voltage = " + _one(_v))

