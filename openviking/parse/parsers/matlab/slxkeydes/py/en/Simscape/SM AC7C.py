# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/SM Control/SM_AC7C.md
"""块描述：SM AC7C（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM AC7C"
TITLE = "SM AC7C"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_AC7C.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Discrete-time or continuous-time synchronous machine AC7C excitation system including an automatic voltage regulator and an exciter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SM AC7C block implements a synchronous machine type AC7C excitation system model in conformance with IEEE 421.5-2016[[1]](smac7c.html#mw_1512bd4a-e942-422d-a05f-fa8903f26144)."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V_REF", "input", "Voltage reference scalar"),
    ("V_S", "input", "Input from stabilizer scalar"),
    ("V_T", "input", "Terminal voltage scalar"),
    ("I_T", "input", "Terminal current scalar"),
    ("V_OEL", "input", "Overexcitation limit signal scalar"),
    ("V_UEL", "input", "Underexcitation limit signal scalar"),
    ("V_SCLsum", "input", "Summation point stator current limit signal scalar"),
    ("V_OELscl", "input", "Take-over stator current limit for overexcitation limiter scalar"),
    ("V_UELscl", "input", "Take-over stator current limit for underexcitation limiter scalar"),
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
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Block sample time", "value", "-1"),
    ("Resistive component of load compensation, R_C (pu)", "Resistive component of load compensation, R_C (pu)", "Compensation resistance", "value", "0"),
    ("Reactance component of load compensation, X_C (pu)", "Reactance component of load compensation, X_C (pu)", "Compensation reactance", "value", "0"),
    ("Regulator input filter time constant, T_R (s)", "Regulator input filter time constant, T_R (s)", "Regulator time constant", "value", "0"),
    ("Voltage regulator proportional gain, K_PR (pu)", "Voltage regulator proportional gain, K_PR (pu)", "Proportional gain of the voltage regulator 40", "value", None),
    ("Voltage regulator integral gain, K_IR (pu/s)", "Voltage regulator integral gain, K_IR (pu/s)", "Integral gain of the voltage regulator 5.6", "value", None),
    ("Voltage regulator derivative gain, K_DR (pu.s)", "Voltage regulator derivative gain, K_DR (pu.s)", "Derivative gain of the voltage regulator 0", "value", None),
    ("Lag time constant for derivative channel of PID controller, T_DR (s)", "Lag time constant for derivative channel of PID controller, T_DR (s)", "Lag time constant for", "value", "PID derivative channel 1"),
    ("Maximum regulator output, V_Rmax (pu)", "Maximum regulator output, V_Rmax (pu)", "Upper limit of the regulator output", "choice", "3.2"),
    ("Minimum regulator output, V_Rmin (pu)", "Minimum regulator output, V_Rmin (pu)", "Lower limit of the regulator output", "choice", "-3.2"),
    ("Field current regulator proportional gain, K_PA (pu)", "Field current regulator proportional gain, K_PA (pu)", "Proportional gain of the field current regulator", "choice", "112"),
    ("Field current regulator integral gain, K_IA (pu/s)", "Field current regulator integral gain, K_IA (pu/s)", "Integral gain of the field current regulator", "choice", "0"),
    ("Maximum field current regulator output, V_Amax (pu)", "Maximum field current regulator output, V_Amax (pu)", "Maximum field current regulator output", "choice", "65.2"),
    ("Minimum field current regulator output, V_Amin (pu)", "Minimum field current regulator output, V_Amin (pu)", "Minimum field current regulator output", "choice", "-54"),
    ("Generator field voltage feedback gain, K_F1 (pu)", "Generator field voltage feedback gain, K_F1 (pu)", "Generator field voltage feedback gain", "choice", "0"),
    ("Exciter field current feedback gain, K_F2 (pu)", "Exciter field current feedback gain, K_F2 (pu)", "Exciter field current feedback gain", "choice", "0.08"),
    ("Rate feedback gain, K_F3 (pu)", "Rate feedback gain, K_F3 (pu)", "Rate feedback gain", "choice", "0.01"),
    ("Rate feedback time constant, T_F (s)", "Rate feedback time constant, T_F (s)", "Rate feedback time constant", "value", "1"),
    ("Alternate PSS input locations (V_S)", "Alternate PSS input locations (V_S)", "PSS input location", "choice", "Voltage error calculation"),
    ("Alternate OEL input locations (V_OEL)", "Alternate OEL input locations (V_OEL)", "OEL input location", "choice", "Unused"),
    ("Alternate UEL input locations (V_UEL)", "Alternate UEL input locations (V_UEL)", "UEL input location", "choice", "Unused"),
    ("Alternate SCL input locations (V_SCL)", "Alternate SCL input locations (V_SCL)", "SCL input location", "choice", "Unused"),
    ("Exciter field proportional constant, K_E (pu)", "Exciter field proportional constant, K_E (pu)", "Exciter field gain", "value", "1"),
    ("Exciter field time constant, T_E (s)", "Exciter field time constant, T_E (s)", "Exciter field time constant", "value", "1.2"),
    ("Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor", "value", "0.12"),
    ("Demagnetizing factor, function of exciter alternator reactances, K_D (pu)", "Demagnetizing factor, function of exciter alternator reactances, K_D (pu)", "Demagnetization factor", "value", "3.3"),
    ("Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "First saturation output voltage", "value", "13.6"),
    ("Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "First saturation lookup voltage", "value", "3.74"),
    ("Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "Second saturation output voltage", "value", "10.2"),
    ("Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "Second saturation lookup voltage", "value", "0.32"),
    ("Maximum exciter field current limit reference, V_FEmax (pu)", "Maximum exciter field current limit reference, V_FEmax (pu)", "Exciter upper limit", "choice", "23.2"),
    ("Minimum exciter voltage output, V_Emin (pu)", "Minimum exciter voltage output, V_Emin (pu)", "Exciter lower limit", "choice", "0"),
    ("Potential circuit gain coefficient, K_P (pu)", "Potential circuit gain coefficient, K_P (pu)", "Potential circuit gain coefficient", "choice", "1"),
    ("Potential circuit phase angle (degrees)", "Potential circuit phase angle (degrees)", "Potential circuit phase angle", "choice", "0"),
    ("Potential circuit (current) gain coefficient, K_I (pu)", "Potential circuit (current) gain coefficient, K_I (pu)", "Potential circuit current gain coefficient", "choice", "0"),
    ("Reactance associated with potential source, X_L (pu)", "Reactance associated with potential source, X_L (pu)", "Reactance associated with potential source", "choice", "0"),
    ("Gain related to regulator and alternator field power supply, K_R (pu)", "Gain related to regulator and alternator field power supply, K_R (pu)", "Gain related to regulator and alternator field power supply", "choice", "0"),
    ("Gain related to negative exciter field current capability, K_L (pu)", "Gain related to negative exciter field current capability, K_L (pu)", "Gain related to negative exciter field current capability", "choice", "0"),
    ("Rectifier loading factor proportional to commutating reactance, K_C1 (pu)", "Rectifier loading factor proportional to commutating reactance, K_C1 (pu)", "Loading factor of rectifier proportional to commutating reactance", "choice", "0"),
    ("Maximum available exciter field voltage, V_Bmax (pu)", "Maximum available exciter field voltage, V_Bmax (pu)", "Maximum available field voltage of exciter", "choice", "999"),
    ("Power source selector SW1", "Power source selector SW1", "Power source selector Position", "value", "A: power source derived from terminal voltage"),
    ("Power source selector SW2", "Power source selector SW2", "Power source selector Position", "choice", "A: use variable V_B"),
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
    # Voltage regulator proportional gain, K_PR (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator proportional gain, K_PR (pu)")
    if _v not in (None, ''):
        parts.append("Proportional gain of the voltage regulator 40 = " + _one(_v))
    # Voltage regulator integral gain, K_IR (pu/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator integral gain, K_IR (pu/s)")
    if _v not in (None, ''):
        parts.append("Integral gain of the voltage regulator 5.6 = " + _one(_v))
    # Voltage regulator derivative gain, K_DR (pu.s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage regulator derivative gain, K_DR (pu.s)")
    if _v not in (None, ''):
        parts.append("Derivative gain of the voltage regulator 0 = " + _one(_v))
    # Lag time constant for derivative channel of PID controller, T_DR (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lag time constant for derivative channel of PID controller, T_DR (s)")
    if _v in (None, ''):
        parts.append("Lag time constant for = PID derivative channel 1")
    else:
        parts.append("Lag time constant for = " + _one(_v))
    # Maximum regulator output, V_Rmax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum regulator output, V_Rmax (pu)")
    if _v is None:
        parts.append("Upper limit of the regulator output = 3.2")
    elif _same(_v, "3.2"):
        parts.append("Upper limit of the regulator output = 3.2")
    elif _same(_v, "real number"):
        parts.append("Upper limit of the regulator output = real number")
    else:
        parts.append("Upper limit of the regulator output = " + _one(_v))
    # Minimum regulator output, V_Rmin (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum regulator output, V_Rmin (pu)")
    if _v is None:
        parts.append("Lower limit of the regulator output = -3.2")
    elif _same(_v, "-3.2"):
        parts.append("Lower limit of the regulator output = -3.2")
    elif _same(_v, "real number"):
        parts.append("Lower limit of the regulator output = real number")
    else:
        parts.append("Lower limit of the regulator output = " + _one(_v))
    # Field current regulator proportional gain, K_PA (pu)：选择量，按文档取值分支
    _v = _get(values, "Field current regulator proportional gain, K_PA (pu)")
    if _v is None:
        parts.append("Proportional gain of the field current regulator = 112")
    elif _same(_v, "112"):
        parts.append("Proportional gain of the field current regulator = 112")
    elif _same(_v, "real number"):
        parts.append("Proportional gain of the field current regulator = real number")
    else:
        parts.append("Proportional gain of the field current regulator = " + _one(_v))
    # Field current regulator integral gain, K_IA (pu/s)：选择量，按文档取值分支
    _v = _get(values, "Field current regulator integral gain, K_IA (pu/s)")
    if _v is None:
        parts.append("Integral gain of the field current regulator = 0")
    elif _same(_v, "0"):
        parts.append("Integral gain of the field current regulator = 0")
    elif _same(_v, "real number"):
        parts.append("Integral gain of the field current regulator = real number")
    else:
        parts.append("Integral gain of the field current regulator = " + _one(_v))
    # Maximum field current regulator output, V_Amax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum field current regulator output, V_Amax (pu)")
    if _v is None:
        parts.append("Maximum field current regulator output = 65.2")
    elif _same(_v, "65.2"):
        parts.append("Maximum field current regulator output = 65.2")
    elif _same(_v, "real number"):
        parts.append("Maximum field current regulator output = real number")
    else:
        parts.append("Maximum field current regulator output = " + _one(_v))
    # Minimum field current regulator output, V_Amin (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum field current regulator output, V_Amin (pu)")
    if _v is None:
        parts.append("Minimum field current regulator output = -54")
    elif _same(_v, "-54"):
        parts.append("Minimum field current regulator output = -54")
    elif _same(_v, "real number"):
        parts.append("Minimum field current regulator output = real number")
    else:
        parts.append("Minimum field current regulator output = " + _one(_v))
    # Generator field voltage feedback gain, K_F1 (pu)：选择量，按文档取值分支
    _v = _get(values, "Generator field voltage feedback gain, K_F1 (pu)")
    if _v is None:
        parts.append("Generator field voltage feedback gain = 0")
    elif _same(_v, "0"):
        parts.append("Generator field voltage feedback gain = 0")
    elif _same(_v, "real number"):
        parts.append("Generator field voltage feedback gain = real number")
    else:
        parts.append("Generator field voltage feedback gain = " + _one(_v))
    # Exciter field current feedback gain, K_F2 (pu)：选择量，按文档取值分支
    _v = _get(values, "Exciter field current feedback gain, K_F2 (pu)")
    if _v is None:
        parts.append("Exciter field current feedback gain = 0.08")
    elif _same(_v, "0.08"):
        parts.append("Exciter field current feedback gain = 0.08")
    elif _same(_v, "real number"):
        parts.append("Exciter field current feedback gain = real number")
    else:
        parts.append("Exciter field current feedback gain = " + _one(_v))
    # Rate feedback gain, K_F3 (pu)：选择量，按文档取值分支
    _v = _get(values, "Rate feedback gain, K_F3 (pu)")
    if _v is None:
        parts.append("Rate feedback gain = 0.01")
    elif _same(_v, "0.01"):
        parts.append("Rate feedback gain = 0.01")
    elif _same(_v, "real number"):
        parts.append("Rate feedback gain = real number")
    else:
        parts.append("Rate feedback gain = " + _one(_v))
    # Rate feedback time constant, T_F (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate feedback time constant, T_F (s)")
    if _v in (None, ''):
        parts.append("Rate feedback time constant = 1")
    else:
        parts.append("Rate feedback time constant = " + _one(_v))
    # Alternate PSS input locations (V_S)：选择量，按文档取值分支
    _v = _get(values, "Alternate PSS input locations (V_S)")
    if _v is None:
        parts.append("PSS input location = Voltage error calculation")
    elif _same(_v, "Voltage error calculation"):
        parts.append("PSS input location = Voltage error calculation")
    elif _same(_v, "After take-over UEL"):
        parts.append("PSS input location = After take-over UEL")
    else:
        parts.append("PSS input location = " + _one(_v))
    # Alternate OEL input locations (V_OEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate OEL input locations (V_OEL)")
    if _v is None:
        parts.append("OEL input location = Unused")
    elif _same(_v, "Unused"):
        parts.append("OEL input location = Unused")
    elif _same(_v, "Summation point at voltage error"):
        parts.append("OEL input location = Summation point at voltage error")
    elif _same(_v, "Take-over at voltage error"):
        parts.append("OEL input location = Take-over at voltage error")
    elif _same(_v, "Take-over at voltage regulator output"):
        parts.append("OEL input location = Take-over at voltage regulator output")
    elif _same(_v, "Take-over at output of inner loop regulator"):
        parts.append("OEL input location = Take-over at output of inner loop regulator")
    else:
        parts.append("OEL input location = " + _one(_v))
    # Alternate UEL input locations (V_UEL)：选择量，按文档取值分支
    _v = _get(values, "Alternate UEL input locations (V_UEL)")
    if _v is None:
        parts.append("UEL input location = Unused")
    elif _same(_v, "Unused"):
        parts.append("UEL input location = Unused")
    elif _same(_v, "Summation point at voltage error"):
        parts.append("UEL input location = Summation point at voltage error")
    elif _same(_v, "Take-over at voltage error"):
        parts.append("UEL input location = Take-over at voltage error")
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
    elif _same(_v, "Summation point at voltage error"):
        parts.append("SCL input location = Summation point at voltage error")
    elif _same(_v, "Take-over at voltage error"):
        parts.append("SCL input location = Take-over at voltage error")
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
        parts.append("Exciter field time constant = 1.2")
    else:
        parts.append("Exciter field time constant = " + _one(_v))
    # Rectifier loading factor proportional to commutating reactance, K_C (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C (pu)")
    if _v in (None, ''):
        parts.append("Rectifier loading factor = 0.12")
    else:
        parts.append("Rectifier loading factor = " + _one(_v))
    # Demagnetizing factor, function of exciter alternator reactances, K_D (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Demagnetizing factor, function of exciter alternator reactances, K_D (pu)")
    if _v in (None, ''):
        parts.append("Demagnetization factor = 3.3")
    else:
        parts.append("Demagnetization factor = " + _one(_v))
    # Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)")
    if _v in (None, ''):
        parts.append("First saturation output voltage = 13.6")
    else:
        parts.append("First saturation output voltage = " + _one(_v))
    # Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)")
    if _v in (None, ''):
        parts.append("First saturation lookup voltage = 3.74")
    else:
        parts.append("First saturation lookup voltage = " + _one(_v))
    # Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)")
    if _v in (None, ''):
        parts.append("Second saturation output voltage = 10.2")
    else:
        parts.append("Second saturation output voltage = " + _one(_v))
    # Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)")
    if _v in (None, ''):
        parts.append("Second saturation lookup voltage = 0.32")
    else:
        parts.append("Second saturation lookup voltage = " + _one(_v))
    # Maximum exciter field current limit reference, V_FEmax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum exciter field current limit reference, V_FEmax (pu)")
    if _v is None:
        parts.append("Exciter upper limit = 23.2")
    elif _same(_v, "23.2"):
        parts.append("Exciter upper limit = 23.2")
    elif _same(_v, "real number"):
        parts.append("Exciter upper limit = real number")
    else:
        parts.append("Exciter upper limit = " + _one(_v))
    # Minimum exciter voltage output, V_Emin (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum exciter voltage output, V_Emin (pu)")
    if _v is None:
        parts.append("Exciter lower limit = 0")
    elif _same(_v, "0"):
        parts.append("Exciter lower limit = 0")
    elif _same(_v, "real number"):
        parts.append("Exciter lower limit = real number")
    else:
        parts.append("Exciter lower limit = " + _one(_v))
    # Potential circuit gain coefficient, K_P (pu)：选择量，按文档取值分支
    _v = _get(values, "Potential circuit gain coefficient, K_P (pu)")
    if _v is None:
        parts.append("Potential circuit gain coefficient = 1")
    elif _same(_v, "1"):
        parts.append("Potential circuit gain coefficient = 1")
    elif _same(_v, "real number"):
        parts.append("Potential circuit gain coefficient = real number")
    else:
        parts.append("Potential circuit gain coefficient = " + _one(_v))
    # Potential circuit phase angle (degrees)：选择量，按文档取值分支
    _v = _get(values, "Potential circuit phase angle (degrees)")
    if _v is None:
        parts.append("Potential circuit phase angle = 0")
    elif _same(_v, "0"):
        parts.append("Potential circuit phase angle = 0")
    elif _same(_v, "real number"):
        parts.append("Potential circuit phase angle = real number")
    else:
        parts.append("Potential circuit phase angle = " + _one(_v))
    # Potential circuit (current) gain coefficient, K_I (pu)：选择量，按文档取值分支
    _v = _get(values, "Potential circuit (current) gain coefficient, K_I (pu)")
    if _v is None:
        parts.append("Potential circuit current gain coefficient = 0")
    elif _same(_v, "0"):
        parts.append("Potential circuit current gain coefficient = 0")
    elif _same(_v, "real number"):
        parts.append("Potential circuit current gain coefficient = real number")
    else:
        parts.append("Potential circuit current gain coefficient = " + _one(_v))
    # Reactance associated with potential source, X_L (pu)：选择量，按文档取值分支
    _v = _get(values, "Reactance associated with potential source, X_L (pu)")
    if _v is None:
        parts.append("Reactance associated with potential source = 0")
    elif _same(_v, "0"):
        parts.append("Reactance associated with potential source = 0")
    elif _same(_v, "real number"):
        parts.append("Reactance associated with potential source = real number")
    else:
        parts.append("Reactance associated with potential source = " + _one(_v))
    # Gain related to regulator and alternator field power supply, K_R (pu)：选择量，按文档取值分支
    _v = _get(values, "Gain related to regulator and alternator field power supply, K_R (pu)")
    if _v is None:
        parts.append("Gain related to regulator and alternator field power supply = 0")
    elif _same(_v, "0"):
        parts.append("Gain related to regulator and alternator field power supply = 0")
    elif _same(_v, "real number"):
        parts.append("Gain related to regulator and alternator field power supply = real number")
    else:
        parts.append("Gain related to regulator and alternator field power supply = " + _one(_v))
    # Gain related to negative exciter field current capability, K_L (pu)：选择量，按文档取值分支
    _v = _get(values, "Gain related to negative exciter field current capability, K_L (pu)")
    if _v is None:
        parts.append("Gain related to negative exciter field current capability = 0")
    elif _same(_v, "0"):
        parts.append("Gain related to negative exciter field current capability = 0")
    elif _same(_v, "real number"):
        parts.append("Gain related to negative exciter field current capability = real number")
    else:
        parts.append("Gain related to negative exciter field current capability = " + _one(_v))
    # Rectifier loading factor proportional to commutating reactance, K_C1 (pu)：选择量，按文档取值分支
    _v = _get(values, "Rectifier loading factor proportional to commutating reactance, K_C1 (pu)")
    if _v is None:
        parts.append("Loading factor of rectifier proportional to commutating reactance = 0")
    elif _same(_v, "0"):
        parts.append("Loading factor of rectifier proportional to commutating reactance = 0")
    elif _same(_v, "real number"):
        parts.append("Loading factor of rectifier proportional to commutating reactance = real number")
    else:
        parts.append("Loading factor of rectifier proportional to commutating reactance = " + _one(_v))
    # Maximum available exciter field voltage, V_Bmax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum available exciter field voltage, V_Bmax (pu)")
    if _v is None:
        parts.append("Maximum available field voltage of exciter = 999")
    elif _same(_v, "999"):
        parts.append("Maximum available field voltage of exciter = 999")
    elif _same(_v, "real number"):
        parts.append("Maximum available field voltage of exciter = real number")
    else:
        parts.append("Maximum available field voltage of exciter = " + _one(_v))
    # Power source selector SW1：要填值或数据，取实例值或占位符
    _v = _get(values, "Power source selector SW1")
    if _v in (None, ''):
        parts.append("Power source selector Position = A: power source derived from terminal voltage")
    else:
        parts.append("Power source selector Position = " + _one(_v))
    # Power source selector SW2：选择量，按文档取值分支
    _v = _get(values, "Power source selector SW2")
    if _v is None:
        parts.append("Power source selector Position = A: use variable V_B")
    elif _same(_v, "A: use variable V_B"):
        parts.append("Power source selector Position = A: use variable V_B")
    elif _same(_v, "Position B: do not use variable V_B"):
        parts.append("Power source selector Position = Position B: do not use variable V_B")
    else:
        parts.append("Power source selector Position = " + _one(_v))

