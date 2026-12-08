# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset/Parameter Estimation/ACIM Parameter Estimation/Parameter_Estimation_Configurator.md
"""块描述：ACIM Parameter Estimation Configurator（Motor Control Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ACIM Parameter Estimation Configurator"
TITLE = "Parameter Estimation Configurator"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset/Parameter Estimation/ACIM Parameter Estimation/Parameter_Estimation_Configurator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate configuration elements for AC induction motor (ACIM) parameter estimation"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The ACIM Parameter Estimation Configurator block generates the following configuration elements for estimating the parameters of an AC induction motor: Elements for motor and inverter hardware、Elements for estimating magnetizing current。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Config", "output", "Bus signal bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of pole pairs", "Number of pole pairs", "Number of motor pole pairs", "value", "2"),
    ("Rated frequency (Hz)", "Rated frequency (Hz)", "Motor rated frequency", "value", "50"),
    ("Nominal motor current (A)", "Nominal motor current (A)", "Motor nominal current", "value", "2"),
    ("Nominal voltage (V)", "Nominal voltage (V)", "Motor nominal voltage", "value", "24"),
    ("Maximum inverter current (A)", "Maximum inverter current (A)", "Maximum measurable current", "value", "21"),
    ("Board resistance (ohm)", "Board resistance (ohm)", "Inverter bridge resistance", "value", "0.0043"),
    ("Current sense gain (A/ADC Count)", "Current sense gain (A/ADC Count)", "Current per", "value", "ADC count 0.0105"),
    ("Voltage sense gain (V/ADC Count)", "Voltage sense gain (V/ADC Count)", "Voltage per", "value", "ADC count 0.0098"),
    ("Measurement time (sec)", "Measurement time (sec)", "Time used to measure and average-out current", "value", "5"),
    ("Open loop ramp time (sec)", "Open loop ramp time (sec)", "Time allotted to ramp up frequency", "value", "3"),
    ("Estimation time (sec)", "Estimation time (sec)", "Time to run", "value", "R s estimation algorithm 2"),
    ("Vd reference voltage 1 (PU)", "Vd reference voltage 1 (PU)", "First reference voltage for", "value", "R s estimation 0.1"),
    ("Vd reference voltage 2 (PU)", "Vd reference voltage 2 (PU)", "Second reference voltage for", "value", "R s estimation 0.2"),
    ("Frequency 1 as a ratio of rated frequency (PU)", "Frequency 1 as a ratio of rated frequency (PU)", "Ratio of first injected low frequency over rated frequency", "value", "0.1"),
    ("Frequency 2 as a ratio of rated frequency (PU)", "Frequency 2 as a ratio of rated frequency (PU)", "Ratio of second injected low frequency over rated frequency", "value", "0.2"),
    ("High Frequency for Lm (Hz)", "High Frequency for Lm (Hz)", "Frequency of third injected signal", "value", "200"),
    ("Voltage sweep start value voltage (PU)", "Voltage sweep start value voltage (PU)", "Initial voltage at which voltage sweep begins", "value", "0.1"),
    ("Voltage sweep step value voltage (PU)", "Voltage sweep step value voltage (PU)", "Step size for voltage sweep", "value", "0.0125"),
    ("High frequency injection voltage (PU)", "High frequency injection voltage (PU)", "Voltage of third injected signal", "value", "0.1"),
    ("Current measurement delay (s)", "Current measurement delay (s)", "Delay in current measurement 2 *", "value", "50e-6"),
    ("Closed loop duration (sec)", "Closed loop duration (sec)", "Closed-loop motor run duration", "value", "5"),
    ("Closed loop speed (RPM)", "Closed loop speed (RPM)", "Closed-loop motor speed", "value", "950"),
    ("Iq reference current for FOC (PU)", "Iq reference current for FOC (PU)", "Reference current for FOC when estimating J and", "value", "B 0.2"),
    ("Specify current controller gains", "Specify current controller gains", "Specify PI current controller gains", "toggle", "off"),
    ("Proportional gain", "Proportional gain", "Proportional gain of", "value", "PI controller 1"),
    ("Integral gain", "Integral gain", "Integral gain of", "value", "PI controller 1000"),
    ("Speed lower limit for inertia estimation (RPM)", "Speed lower limit for inertia estimation (RPM)", "Lower speed limit during coast-down", "value", "100"),
    ("Parameter estimation sample time (sec)", "Parameter estimation sample time (sec)", "Sample time for parameter estimation", "value", "50e-6"),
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
    # Number of pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("Number of motor pole pairs = 2")
    else:
        parts.append("Number of motor pole pairs = " + _one(_v))
    # Rated frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rated frequency (Hz)")
    if _v in (None, ''):
        parts.append("Motor rated frequency = 50")
    else:
        parts.append("Motor rated frequency = " + _one(_v))
    # Nominal motor current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal motor current (A)")
    if _v in (None, ''):
        parts.append("Motor nominal current = 2")
    else:
        parts.append("Motor nominal current = " + _one(_v))
    # Nominal voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal voltage (V)")
    if _v in (None, ''):
        parts.append("Motor nominal voltage = 24")
    else:
        parts.append("Motor nominal voltage = " + _one(_v))
    # Maximum inverter current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum inverter current (A)")
    if _v in (None, ''):
        parts.append("Maximum measurable current = 21")
    else:
        parts.append("Maximum measurable current = " + _one(_v))
    # Board resistance (ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Board resistance (ohm)")
    if _v in (None, ''):
        parts.append("Inverter bridge resistance = 0.0043")
    else:
        parts.append("Inverter bridge resistance = " + _one(_v))
    # Current sense gain (A/ADC Count)：要填值或数据，取实例值或占位符
    _v = _get(values, "Current sense gain (A/ADC Count)")
    if _v in (None, ''):
        parts.append("Current per = ADC count 0.0105")
    else:
        parts.append("Current per = " + _one(_v))
    # Voltage sense gain (V/ADC Count)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage sense gain (V/ADC Count)")
    if _v in (None, ''):
        parts.append("Voltage per = ADC count 0.0098")
    else:
        parts.append("Voltage per = " + _one(_v))
    # Measurement time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Measurement time (sec)")
    if _v in (None, ''):
        parts.append("Time used to measure and average-out current = 5")
    else:
        parts.append("Time used to measure and average-out current = " + _one(_v))
    # Open loop ramp time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Open loop ramp time (sec)")
    if _v in (None, ''):
        parts.append("Time allotted to ramp up frequency = 3")
    else:
        parts.append("Time allotted to ramp up frequency = " + _one(_v))
    # Estimation time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Estimation time (sec)")
    if _v in (None, ''):
        parts.append("Time to run = R s estimation algorithm 2")
    else:
        parts.append("Time to run = " + _one(_v))
    # Vd reference voltage 1 (PU)：要填值或数据，取实例值或占位符
    _v = _get(values, "Vd reference voltage 1 (PU)")
    if _v in (None, ''):
        parts.append("First reference voltage for = R s estimation 0.1")
    else:
        parts.append("First reference voltage for = " + _one(_v))
    # Vd reference voltage 2 (PU)：要填值或数据，取实例值或占位符
    _v = _get(values, "Vd reference voltage 2 (PU)")
    if _v in (None, ''):
        parts.append("Second reference voltage for = R s estimation 0.2")
    else:
        parts.append("Second reference voltage for = " + _one(_v))
    # Frequency 1 as a ratio of rated frequency (PU)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency 1 as a ratio of rated frequency (PU)")
    if _v in (None, ''):
        parts.append("Ratio of first injected low frequency over rated frequency = 0.1")
    else:
        parts.append("Ratio of first injected low frequency over rated frequency = " + _one(_v))
    # Frequency 2 as a ratio of rated frequency (PU)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency 2 as a ratio of rated frequency (PU)")
    if _v in (None, ''):
        parts.append("Ratio of second injected low frequency over rated frequency = 0.2")
    else:
        parts.append("Ratio of second injected low frequency over rated frequency = " + _one(_v))
    # High Frequency for Lm (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "High Frequency for Lm (Hz)")
    if _v in (None, ''):
        parts.append("Frequency of third injected signal = 200")
    else:
        parts.append("Frequency of third injected signal = " + _one(_v))
    # Voltage sweep start value voltage (PU)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage sweep start value voltage (PU)")
    if _v in (None, ''):
        parts.append("Initial voltage at which voltage sweep begins = 0.1")
    else:
        parts.append("Initial voltage at which voltage sweep begins = " + _one(_v))
    # Voltage sweep step value voltage (PU)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage sweep step value voltage (PU)")
    if _v in (None, ''):
        parts.append("Step size for voltage sweep = 0.0125")
    else:
        parts.append("Step size for voltage sweep = " + _one(_v))
    # High frequency injection voltage (PU)：要填值或数据，取实例值或占位符
    _v = _get(values, "High frequency injection voltage (PU)")
    if _v in (None, ''):
        parts.append("Voltage of third injected signal = 0.1")
    else:
        parts.append("Voltage of third injected signal = " + _one(_v))
    # Current measurement delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Current measurement delay (s)")
    if _v in (None, ''):
        parts.append("Delay in current measurement 2 * = 50e-6")
    else:
        parts.append("Delay in current measurement 2 * = " + _one(_v))
    # Closed loop duration (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Closed loop duration (sec)")
    if _v in (None, ''):
        parts.append("Closed-loop motor run duration = 5")
    else:
        parts.append("Closed-loop motor run duration = " + _one(_v))
    # Closed loop speed (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Closed loop speed (RPM)")
    if _v in (None, ''):
        parts.append("Closed-loop motor speed = 950")
    else:
        parts.append("Closed-loop motor speed = " + _one(_v))
    # Iq reference current for FOC (PU)：要填值或数据，取实例值或占位符
    _v = _get(values, "Iq reference current for FOC (PU)")
    if _v in (None, ''):
        parts.append("Reference current for FOC when estimating J and = B 0.2")
    else:
        parts.append("Reference current for FOC when estimating J and = " + _one(_v))
    # Specify current controller gains：开关量，if/else 分支
    _v = _get(values, "Specify current controller gains")
    if _v is None:
        parts.append("Specify PI current controller gains = off")
    elif _on(_v):
        parts.append("Specify PI current controller gains = on")
    else:
        parts.append("Specify PI current controller gains = off")
    # Proportional gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional gain")
    if _v in (None, ''):
        parts.append("Proportional gain of = PI controller 1")
    else:
        parts.append("Proportional gain of = " + _one(_v))
    # Integral gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral gain")
    if _v in (None, ''):
        parts.append("Integral gain of = PI controller 1000")
    else:
        parts.append("Integral gain of = " + _one(_v))
    # Speed lower limit for inertia estimation (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed lower limit for inertia estimation (RPM)")
    if _v in (None, ''):
        parts.append("Lower speed limit during coast-down = 100")
    else:
        parts.append("Lower speed limit during coast-down = " + _one(_v))
    # Parameter estimation sample time (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Parameter estimation sample time (sec)")
    if _v in (None, ''):
        parts.append("Sample time for parameter estimation = 50e-6")
    else:
        parts.append("Sample time for parameter estimation = " + _one(_v))

