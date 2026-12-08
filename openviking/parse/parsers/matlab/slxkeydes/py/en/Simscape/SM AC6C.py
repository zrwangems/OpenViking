# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/SM Control/SM_AC6C.md
"""块描述：SM AC6C（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM AC6C"
TITLE = "SM AC6C"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_AC6C.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Discrete-time or continuous-time synchronous machine AC6C excitation system including an automatic voltage regulator and an exciter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The SM AC6C block implements a synchronous machine type AC6C excitation system model in conformance with IEEE 421.5-2016[[1]](smac6c.html#mw_2234f8f7-1420-4df8-ba6f-1b4b8fcb0050)."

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
    ("Regulator input filter time constant, T_R (s)", "Regulator input filter time constant, T_R (s)", "Regulator time constant", "value", "0.02"),
    ("Regulator output gain, K_A (pu)", "Regulator output gain, K_A (pu)", "Regulator gain", "value", "536"),
    ("Regulator output time constant, T_A (s)", "Regulator output time constant, T_A (s)", "Regulator time constant", "value", "0.086"),
    ("Regulator denominator (lag) time constant, T_B (s)", "Regulator denominator (lag) time constant, T_B (s)", "Regulator lag time constant", "value", "9"),
    ("Regulator numerator (lead) time constant, T_C (s)", "Regulator numerator (lead) time constant, T_C (s)", "Regulator lead time constant", "value", "3"),
    ("Regulator numerator (lead) time constant, T_K (s)", "Regulator numerator (lead) time constant, T_K (s)", "Regulator lead time constant", "value", "0.18"),
    ("Exciter field current limiter gain, K_H (pu)", "Exciter field current limiter gain, K_H (pu)", "Exciter field current limiter gain", "value", "92"),
    ("Exciter field current limiter maximum output, V_Hmax (pu)", "Exciter field current limiter maximum output, V_Hmax (pu)", "Maximum output of the exciter field current limiter", "value", "75"),
    ("Exciter field current limiter reference, V_FELIM (pu)", "Exciter field current limiter reference, V_FELIM (pu)", "Exciter field current limiter reference", "value", "19"),
    ("Exciter field current limiter denominator (lag) time constant, T_H (s)", "Exciter field current limiter denominator (lag) time constant, T_H (s)", "Lag time constant for the exciter field current limiter", "value", "0.08"),
    ("Exciter field current limiter numerator (lead) time constant, T_J (s)", "Exciter field current limiter numerator (lead) time constant, T_J (s)", "Lead time constant for the exciter field current limiter", "value", "0.02"),
    ("Maximum regulator output, V_Amax (pu)", "Maximum regulator output, V_Amax (pu)", "Upper limit of the regulator output", "choice", "75"),
    ("Minimum regulator output, V_Amin (pu)", "Minimum regulator output, V_Amin (pu)", "Lower limit of the regulator output", "choice", "-75"),
    ("Maximum exciter field voltage, E_FEmax (pu)", "Maximum exciter field voltage, E_FEmax (pu)", "Upper limit of the exciter voltage", "choice", "44"),
    ("Minimum exciter field voltage, E_FEmin (pu)", "Minimum exciter field voltage, E_FEmin (pu)", "Lower limit of the exciter voltage", "choice", "-36"),
    ("Alternate OEL input locations (V_OEL)", "Alternate OEL input locations (V_OEL)", "OEL input location", "choice", "Unused"),
    ("Alternate UEL input locations (V_UEL)", "Alternate UEL input locations (V_UEL)", "UEL input location", "choice", "Unused"),
    ("Alternate SCL input locations (V_SCL)", "Alternate SCL input locations (V_SCL)", "SCL input location", "choice", "Unused"),
    ("Exciter field proportional constant, K_E (pu)", "Exciter field proportional constant, K_E (pu)", "Exciter field gain", "value", "1.6"),
    ("Exciter field time constant, T_E (s)", "Exciter field time constant, T_E (s)", "Exciter field time constant", "value", "1"),
    ("Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor proportional to commutating reactance, K_C (pu)", "Rectifier loading factor", "value", "0.173"),
    ("Demagnetizing factor, function of exciter alternator reactances, K_D (pu)", "Demagnetizing factor, function of exciter alternator reactances, K_D (pu)", "Demagnetization factor", "value", "1.91"),
    ("Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "Exciter output voltage for saturation factor S_E(E_1), E_1 (pu)", "First saturation output voltage", "value", "7.4"),
    ("Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "Exciter saturation factor at exciter output voltage E_1, S_E(E_1) (1)", "First saturation lookup voltage", "value", "0.214"),
    ("Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "Exciter output voltage for saturation factor S_E(E_2), E_2 (pu)", "Second saturation output voltage", "value", "5.55"),
    ("Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "Exciter saturation factor at exciter output voltage E_2, S_E(E_2) (1)", "Second saturation lookup voltage", "value", "0.044"),
    ("Maximum exciter field current limit reference, V_FEmax (pu)", "Maximum exciter field current limit reference, V_FEmax (pu)", "Exciter upper limit", "choice", "999"),
    ("Minimum exciter voltage output, V_Emin (pu)", "Minimum exciter voltage output, V_Emin (pu)", "Exciter lower limit", "choice", "0"),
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
        parts.append("Regulator time constant = 0.02")
    else:
        parts.append("Regulator time constant = " + _one(_v))
    # Regulator output gain, K_A (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator output gain, K_A (pu)")
    if _v in (None, ''):
        parts.append("Regulator gain = 536")
    else:
        parts.append("Regulator gain = " + _one(_v))
    # Regulator output time constant, T_A (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator output time constant, T_A (s)")
    if _v in (None, ''):
        parts.append("Regulator time constant = 0.086")
    else:
        parts.append("Regulator time constant = " + _one(_v))
    # Regulator denominator (lag) time constant, T_B (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator denominator (lag) time constant, T_B (s)")
    if _v in (None, ''):
        parts.append("Regulator lag time constant = 9")
    else:
        parts.append("Regulator lag time constant = " + _one(_v))
    # Regulator numerator (lead) time constant, T_C (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator numerator (lead) time constant, T_C (s)")
    if _v in (None, ''):
        parts.append("Regulator lead time constant = 3")
    else:
        parts.append("Regulator lead time constant = " + _one(_v))
    # Regulator numerator (lead) time constant, T_K (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Regulator numerator (lead) time constant, T_K (s)")
    if _v in (None, ''):
        parts.append("Regulator lead time constant = 0.18")
    else:
        parts.append("Regulator lead time constant = " + _one(_v))
    # Exciter field current limiter gain, K_H (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current limiter gain, K_H (pu)")
    if _v in (None, ''):
        parts.append("Exciter field current limiter gain = 92")
    else:
        parts.append("Exciter field current limiter gain = " + _one(_v))
    # Exciter field current limiter maximum output, V_Hmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current limiter maximum output, V_Hmax (pu)")
    if _v in (None, ''):
        parts.append("Maximum output of the exciter field current limiter = 75")
    else:
        parts.append("Maximum output of the exciter field current limiter = " + _one(_v))
    # Exciter field current limiter reference, V_FELIM (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current limiter reference, V_FELIM (pu)")
    if _v in (None, ''):
        parts.append("Exciter field current limiter reference = 19")
    else:
        parts.append("Exciter field current limiter reference = " + _one(_v))
    # Exciter field current limiter denominator (lag) time constant, T_H (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current limiter denominator (lag) time constant, T_H (s)")
    if _v in (None, ''):
        parts.append("Lag time constant for the exciter field current limiter = 0.08")
    else:
        parts.append("Lag time constant for the exciter field current limiter = " + _one(_v))
    # Exciter field current limiter numerator (lead) time constant, T_J (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field current limiter numerator (lead) time constant, T_J (s)")
    if _v in (None, ''):
        parts.append("Lead time constant for the exciter field current limiter = 0.02")
    else:
        parts.append("Lead time constant for the exciter field current limiter = " + _one(_v))
    # Maximum regulator output, V_Amax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum regulator output, V_Amax (pu)")
    if _v is None:
        parts.append("Upper limit of the regulator output = 75")
    elif _same(_v, "75"):
        parts.append("Upper limit of the regulator output = 75")
    elif _same(_v, "real number"):
        parts.append("Upper limit of the regulator output = real number")
    else:
        parts.append("Upper limit of the regulator output = " + _one(_v))
    # Minimum regulator output, V_Amin (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum regulator output, V_Amin (pu)")
    if _v is None:
        parts.append("Lower limit of the regulator output = -75")
    elif _same(_v, "-75"):
        parts.append("Lower limit of the regulator output = -75")
    elif _same(_v, "real number"):
        parts.append("Lower limit of the regulator output = real number")
    else:
        parts.append("Lower limit of the regulator output = " + _one(_v))
    # Maximum exciter field voltage, E_FEmax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum exciter field voltage, E_FEmax (pu)")
    if _v is None:
        parts.append("Upper limit of the exciter voltage = 44")
    elif _same(_v, "44"):
        parts.append("Upper limit of the exciter voltage = 44")
    elif _same(_v, "real number"):
        parts.append("Upper limit of the exciter voltage = real number")
    else:
        parts.append("Upper limit of the exciter voltage = " + _one(_v))
    # Minimum exciter field voltage, E_FEmin (pu)：选择量，按文档取值分支
    _v = _get(values, "Minimum exciter field voltage, E_FEmin (pu)")
    if _v is None:
        parts.append("Lower limit of the exciter voltage = -36")
    elif _same(_v, "-36"):
        parts.append("Lower limit of the exciter voltage = -36")
    elif _same(_v, "real number"):
        parts.append("Lower limit of the exciter voltage = real number")
    else:
        parts.append("Lower limit of the exciter voltage = " + _one(_v))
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
        parts.append("Exciter field gain = 1.6")
    else:
        parts.append("Exciter field gain = " + _one(_v))
    # Exciter field time constant, T_E (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Exciter field time constant, T_E (s)")
    if _v in (None, ''):
        parts.append("Exciter field time constant = 1")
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
        parts.append("Demagnetization factor = 1.91")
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
    # Maximum exciter field current limit reference, V_FEmax (pu)：选择量，按文档取值分支
    _v = _get(values, "Maximum exciter field current limit reference, V_FEmax (pu)")
    if _v is None:
        parts.append("Exciter upper limit = 999")
    elif _same(_v, "999"):
        parts.append("Exciter upper limit = 999")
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

