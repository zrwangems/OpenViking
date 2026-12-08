# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/SM Control/SM_AC11C.md
"""块描述：SM AC11C（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM AC11C"
TITLE = "SM AC11C"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_AC11C.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Discrete-time or continuous-time synchronous machine AC11C excitation system including an automatic voltage regulator and an exciter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SM AC11C block implements a synchronous machine type AC11C excitation system model in conformance with IEEE Std 421.5-2016 [[1]](smac11c.html#mw_d5526e8a-938d-4a48-8410-3f5e3d6ab031)."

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
    ("Voltage regulator proportional gain, K_PA (pu)", "Voltage regulator proportional gain, K_PA (pu)", "Proportional gain of voltage regulator 30", "value", None),
    ("Voltage regulator integral time constant, T_IA (s)", "Voltage regulator integral time constant, T_IA (s)", "Integral time constant of voltage regulator 2", "value", None),
    ("UEL regulator proportional gain, K_PU (pu)", "UEL regulator proportional gain, K_PU (pu)", "Proportional gain of UEL regulator 30", "value", None),
    ("UEL regulator integral time constant, T_IU (s)", "UEL regulator integral time constant, T_IU (s)", "Integral time constant of UEL regulator 2", "value", None),
    ("Voltage and UEL regulator derivative gain, K_B (pu)", "Voltage and UEL regulator derivative gain, K_B (pu)", "Derivative gain of voltage and UEL regulator 3", "value", None),
    ("Time constant for derivative element, T_B (s)", "Time constant for derivative element, T_B (s)", "Time constant for derivative element 0.4", "value", None),
    ("OEL regulator proportional gain, K_PO (pu)", "OEL regulator proportional gain, K_PO (pu)", "Proportional gain of OEL regulator 30", "value", None),
    ("OEL regulator integral time constant, T_IO (s)", "OEL regulator integral time constant, T_IO (s)", "Integral time constant of OEL regulator 2", "value", None),
    ("Maximum regulator output, V_Rmax (pu)", "Maximum regulator output, V_Rmax (pu)", "Maximum regulator output", "value", "20"),
    ("Minimum regulator output, V_Rmin (pu)", "Minimum regulator output, V_Rmin (pu)", "Minimum regulator output", "value", "-20"),
    ("Maximum PSS regulator output, V_RSmax (pu)", "Maximum PSS regulator output, V_RSmax (pu)", "Maximum", "value", "PSS regulator output 3"),
    ("Minimum PSS regulator output, V_RSmin (pu)", "Minimum PSS regulator output, V_RSmin (pu)", "Minimum", "value", "PSS regulator output -3"),
    ("Maximum exciter output, V_Amax (pu)", "Maximum exciter output, V_Amax (pu)", "Maximum exciter output", "value", "20"),
    ("Minimum exciter output, V_Amin (pu)", "Minimum exciter output, V_Amin (pu)", "Minimum exciter output", "value", "0"),
    ("Alternate PSS input locations (V_S)", "Alternate PSS input locations (V_S)", "PSS input location Output of AVR", "choice", "(after take-over limits)"),
    ("Alternate OEL input locations (V_OEL)", "Alternate OEL input locations (V_OEL)", "OEL input location", "choice", "Take-over at voltage error"),
    ("Alternate UEL input locations (V_UEL)", "Alternate UEL input locations (V_UEL)", "UEL input location", "choice", "Take-over at voltage error"),
    ("Alternate SCL input locations (V_SCL)", "Alternate SCL input locations (V_SCL)", "SCL input location", "choice", "Take-over at voltage error"),
    ("Exciter field proportional constant, K_E (pu)", "Exciter field proportional constant, K_E (pu)", "Exciter field gain", "value", "1"),
    ("Exciter field time constant, T_E (s)", "Exciter field time constant, T_E (s)", "Exciter field time constant", "value", "0.4"),
    ("Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor", "value", "0.173"),
    ("Demagnetizing factor, function of exciter alternator reactances, K_D (pu)", "Demagnetizing factor, function of exciter alternator reactances, K_D (pu)", "Demagnetization factor", "value", "1"),
    ("Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "First saturation output voltage", "value", "7.4"),
    ("Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "First saturation lookup voltage", "value", "0.214"),
    ("Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "Second saturation output voltage", "value", "5.55"),
    ("Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "Second saturation lookup voltage", "value", "0.044"),
    ("Maximum exciter field current, V_FEmax (pu)", "Maximum exciter field current, V_FEmax (pu)", "Exciter upper limit", "value", "20"),
    ("Minimum exciter output limit, V_Emin (pu)", "Minimum exciter output limit, V_Emin (pu)", "Exciter lower limit", "value", "0"),
    ("Potential circuit (voltage) gain coefficient, K_P (pu)", "Potential circuit (voltage) gain coefficient, K_P (pu)", "Potential circuit gain coefficient", "value", "1"),
    ("Potential circuit phase angle (degrees)", "Potential circuit phase angle (degrees)", "Potential circuit phase angle", "value", "0"),
    ("Potential circuit (current) gain coefficient, K_I (pu)", "Potential circuit (current) gain coefficient, K_I (pu)", "Potential circuit current gain coefficient", "value", "0"),
    ("Reactance associated with potential source, X_L (pu)", "Reactance associated with potential source, X_L (pu)", "Reactance associated with potential source", "value", "0"),
    ("Rectifier loading factor proportional to commutating reactance, K_C1 (pu)", "Rectifier loading factor proportional to commutating reactance, K_C1 (pu)", "Rectifier loading factor proportional to commutating reactance", "value", "0"),
    ("Power source selector SW1", "Power source selector SW1", "Power source selector Position", "value", "B: power source independent of the terminal conditions"),
    ("Maximum available exciter voltage, V_B1max (pu)", "Maximum available exciter voltage, V_B1max (pu)", "Maximum available exciter field voltage", "value", "1.5"),
    ("Rectifier loading factor proportional to commutating reactance, K_C2 (pu)", "Rectifier loading factor proportional to commutating reactance, K_C2 (pu)", "Rectifier loading factor proportional to commutating reactance", "value", "0"),
    ("Additive potential circuit (current) gain coefficient, K_I2 (pu)", "Additive potential circuit (current) gain coefficient, K_I2 (pu)", "Additive circuit current gain coefficient", "value", "0"),
    ("Maximum available exciter voltage, V_B2max (pu)", "Maximum available exciter voltage, V_B2max (pu)", "Maximum available exciter voltage", "value", "0"),
    ("Additive independent source, K_BOOST (pu)", "Additive independent source, K_BOOST (pu)", "Additive independent source 0", "value", None),
    ("Reference value for applying additive (boost) circuit, V_BOOST (pu)", "Reference value for applying additive (boost) circuit, V_BOOST (pu)", "Reference value for applying boost circuit 0", "value", None),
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
    # Voltage regulator proportional gain, K_PA (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator proportional gain, K_PA (pu)")
    if _v not in (None, ''):
        parts.append("Proportional gain of voltage regulator 30 = " + _one(_v))
    # Voltage regulator integral time constant, T_IA (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator integral time constant, T_IA (s)")
    if _v not in (None, ''):
        parts.append("Integral time constant of voltage regulator 2 = " + _one(_v))
    # UEL regulator proportional gain, K_PU (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "UEL regulator proportional gain, K_PU (pu)")
    if _v not in (None, ''):
        parts.append("Proportional gain of UEL regulator 30 = " + _one(_v))
    # UEL regulator integral time constant, T_IU (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "UEL regulator integral time constant, T_IU (s)")
    if _v not in (None, ''):
        parts.append("Integral time constant of UEL regulator 2 = " + _one(_v))
    # Voltage and UEL regulator derivative gain, K_B (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage and UEL regulator derivative gain, K_B (pu)")
    if _v not in (None, ''):
        parts.append("Derivative gain of voltage and UEL regulator 3 = " + _one(_v))
    # Time constant for derivative element, T_B (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time constant for derivative element, T_B (s)")
    if _v not in (None, ''):
        parts.append("Time constant for derivative element 0.4 = " + _one(_v))
    # OEL regulator proportional gain, K_PO (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "OEL regulator proportional gain, K_PO (pu)")
    if _v not in (None, ''):
        parts.append("Proportional gain of OEL regulator 30 = " + _one(_v))
    # OEL regulator integral time constant, T_IO (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "OEL regulator integral time constant, T_IO (s)")
    if _v not in (None, ''):
        parts.append("Integral time constant of OEL regulator 2 = " + _one(_v))
    # Maximum regulator output, V_Rmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum regulator output, V_Rmax (pu)")
    if _v in (None, ''):
        parts.append("Maximum regulator output = 20")
    else:
        parts.append("Maximum regulator output = " + _one(_v))
    # Minimum regulator output, V_Rmin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum regulator output, V_Rmin (pu)")
    if _v in (None, ''):
        parts.append("Minimum regulator output = -20")
    else:
        parts.append("Minimum regulator output = " + _one(_v))
    # Maximum PSS regulator output, V_RSmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum PSS regulator output, V_RSmax (pu)")
    if _v in (None, ''):
        parts.append("Maximum = PSS regulator output 3")
    else:
        parts.append("Maximum = " + _one(_v))
    # Minimum PSS regulator output, V_RSmin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum PSS regulator output, V_RSmin (pu)")
    if _v in (None, ''):
        parts.append("Minimum = PSS regulator output -3")
    else:
        parts.append("Minimum = " + _one(_v))
    # Maximum exciter output, V_Amax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum exciter output, V_Amax (pu)")
    if _v in (None, ''):
        parts.append("Maximum exciter output = 20")
    else:
        parts.append("Maximum exciter output = " + _one(_v))
    # Minimum exciter output, V_Amin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum exciter output, V_Amin (pu)")
    if _v in (None, ''):
        parts.append("Minimum exciter output = 0")
    else:
        parts.append("Minimum exciter output = " + _one(_v))
    # Alternate PSS input locations (V_S)：选择量，按文档取值分支
    _v = _get(values, "Alternate PSS input locations (V_S)")
    if _v is None:
        parts.append("PSS input location Output of AVR = (after take-over limits)")
    elif _same(_v, "(after take-over limits)"):
        parts.append("PSS input location Output of AVR = (after take-over limits)")
    elif _same(_v, "Voltage error calculation"):
        parts.append("PSS input location Output of AVR = Voltage error calculation")
    elif _same(_v, "Voltage error or after take-over limits"):
        parts.append("PSS input location Output of AVR = Voltage error or after take-over limits")
    else:
        parts.append("PSS input location Output of AVR = " + _one(_v))
    # Alternate OEL input locations (V_OEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate OEL input locations (V_OEL)")
    if _v is None:
        parts.append("OEL input location = Take-over at voltage error")
    elif _same(_v, "Take-over at voltage error"):
        parts.append("OEL input location = Take-over at voltage error")
    elif _same(_v, "Unused"):
        parts.append("OEL input location = Unused")
    elif _same(_v, "Summation point at voltage error"):
        parts.append("OEL input location = Summation point at voltage error")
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
    elif _same(_v, "Unused"):
        parts.append("UEL input location = Unused")
    elif _same(_v, "Summation point at voltage error"):
        parts.append("UEL input location = Summation point at voltage error")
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
    elif _same(_v, "Unused"):
        parts.append("SCL input location = Unused")
    elif _same(_v, "Summation point at voltage error"):
        parts.append("SCL input location = Summation point at voltage error")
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
        parts.append("Exciter field time constant = 0.4")
    else:
        parts.append("Exciter field time constant = " + _one(_v))
    # Rectifier loading factor proportional to commutating reactance, K_C (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C (pu)")
    if _v in (None, ''):
        parts.append("Rectifier loading factor = 0.173")
    else:
        parts.append("Rectifier loading factor = " + _one(_v))
    # Demagnetizing factor, function of exciter alternator reactances, K_D (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Demagnetizing factor, function of exciter alternator reactances, K_D (pu)")
    if _v in (None, ''):
        parts.append("Demagnetization factor = 1")
    else:
        parts.append("Demagnetization factor = " + _one(_v))
    # Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)")
    if _v in (None, ''):
        parts.append("First saturation output voltage = 7.4")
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
        parts.append("Second saturation output voltage = 5.55")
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
        parts.append("Exciter upper limit = 20")
    else:
        parts.append("Exciter upper limit = " + _one(_v))
    # Minimum exciter output limit, V_Emin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum exciter output limit, V_Emin (pu)")
    if _v in (None, ''):
        parts.append("Exciter lower limit = 0")
    else:
        parts.append("Exciter lower limit = " + _one(_v))
    # Potential circuit (voltage) gain coefficient, K_P (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Potential circuit (voltage) gain coefficient, K_P (pu)")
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
    # Additive independent source, K_BOOST (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Additive independent source, K_BOOST (pu)")
    if _v not in (None, ''):
        parts.append("Additive independent source 0 = " + _one(_v))
    # Reference value for applying additive (boost) circuit, V_BOOST (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference value for applying additive (boost) circuit, V_BOOST (pu)")
    if _v not in (None, ''):
        parts.append("Reference value for applying boost circuit 0 = " + _one(_v))

