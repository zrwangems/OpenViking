# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Powertrain Blockset/Energy Storage and Auxiliary Drive/Network Battery/Equivalent_Circuit_Battery.md
"""块描述：Equivalent Circuit Battery（Powertrain Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Equivalent Circuit Battery"
TITLE = "Equivalent Circuit Battery"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Powertrain Blockset/Energy Storage and Auxiliary Drive/Network Battery/Equivalent_Circuit_Battery.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Resistor-capacitor (RC) circuit battery"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Equivalent Circuit Battery block implements a resistor-capacitor (RC) circuit battery that you can parameterize using equivalent circuit modeling (ECM)."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("CapInit", "unknown", "Battery capacity scalar"),
    ("BattCurr", "unknown", "Battery network current scalar"),
    ("BattTemp", "unknown", "Battery temperature scalar"),
    ("Info", "output", "Bus signal bus"),
    ("BattVolt", "output", "Battery output voltage scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Initial battery capacity", "Initial battery capacity", "Input or parameter", "choice", "Parameter"),
    ("Output battery voltage", "Output battery voltage", "Unfiltered or Filter", "choice", "Unfiltered"),
    ("Include current polarity", "Include current polarity", "Add current direction", "toggle", "off"),
    ("Include hysteresis", "Include hysteresis", "Add hysteresis voltage", "toggle", "off"),
    ("Include entropic heating", "Include entropic heating", "Add entropic heating", "toggle", "off"),
    ("Number of series RC pairs", "Number of series RC pairs", "RC pairs", "choice", "1"),
    ("Open circuit voltage Em table data, Em", "Open circuit voltage Em table data, Em", "Voltage table", "value", "[3.5042 3.5136; 3.5573 3.5646; 3.6009 3.6153; 3.6393 3.6565; 3.6742 3.6889; 3.7121 3.7214; 3.7937 3.8078; 3.8753 3.8945; 3.97 3.9859; 4.0764 4.0821; 4.1924 4.193]"),
    ("Series resistance table data, R0", "Series resistance table data, R0", "Resistance array", "value", None),
    ("Series charge resistance table data, R0Charge", "Series charge resistance table data, R0Charge", "Charge resistance array", "value", None),
    ("Series discharge resistance table data, R0Discharge", "Series discharge resistance table data, R0Discharge", "Discharge resistance array", "value", None),
    ("State of charge breakpoints, SOC_BP", "State of charge breakpoints, SOC_BP", "SOC breakpoints", "value", "[0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1]"),
    ("Temperature breakpoints, Temperature_BP", "Temperature breakpoints, Temperature_BP", "Battery", "value", "[293.15 313.15]"),
    ("Battery capacity table, BattCap", "Battery capacity table, BattCap", "Capacity", "value", "[28 28]"),
    ("Initial battery capacity, BattCapInit", "Initial battery capacity, BattCapInit", "Capacity", "value", "28"),
    ("Initial capacitor voltage, InitialCapVoltage", "Initial capacitor voltage, InitialCapVoltage", "Voltage", "value", "0"),
    ("Output battery voltage time constant, Tc", "Output battery voltage time constant, Tc", "Filter time constant", "value", "1/1000"),
    ("Output battery voltage initial value, Vinit", "Output battery voltage initial value, Vinit", "Filter initial voltage", "value", "4.193"),
    ("Network resistance table data, R n", "Network resistance table data, R n", "Lookup table", "value", "[0.010342 0.0012244; 0.0067316 0.0011396; 0.0051156 0.0012661; 0.0043447 0.0012265; 0.0038826 0.0011163; 0.0034226 0.0009968; 0.003346 0.0011458; 0.0033222 0.001345; 0.0033201 0.0013091; 0.0032886 0.0010986; 0.0028114 0.0010309]"),
    ("Network capacitance table data, C n", "Network capacitance table data, C n", "Lookup table", "value", "[2287.7 11897; 6122 24515; 18460 42098; 20975 44453; 15254 33098; 10440 24492; 13903 32975; 16694 40007; 15784 35937; 12165 26430; 9118 24795]"),
    ("Network charge resistance table data, R n Charge", "Network charge resistance table data, R n Charge", "Lookup table", "value", "[0.010342 0.0012244; 0.0067316 0.0011396; 0.0051156 0.0012661; 0.0043447 0.0012265; 0.0038826 0.0011163; 0.0034226 0.0009968; 0.003346 0.0011458; 0.0033222 0.001345; 0.0033201 0.0013091; 0.0032886 0.0010986; 0.0028114 0.0010309]"),
    ("Network charge capacitance table data, C n Charge", "Network charge capacitance table data, C n Charge", "Lookup table", "value", "[2287.7 11897; 6122 24515; 18460 42098; 20975 44453; 15254 33098; 10440 24492; 13903 32975; 16694 40007; 15784 35937; 12165 26430; 9118 24795]"),
    ("Network discharge resistance table data, R n Discharge", "Network discharge resistance table data, R n Discharge", "Lookup table", "value", "[0.010342 0.0012244; 0.0067316 0.0011396; 0.0051156 0.0012661; 0.0043447 0.0012265; 0.0038826 0.0011163; 0.0034226 0.0009968; 0.003346 0.0011458; 0.0033222 0.001345; 0.0033201 0.0013091; 0.0032886 0.0010986; 0.0028114 0.0010309]"),
    ("Network discharge capacitance table data, C n Disharge", "Network discharge capacitance table data, C n Disharge", "Lookup table", "value", "[2287.7 11897; 6122 24515; 18460 42098; 20975 44453; 15254 33098; 10440 24492; 13903 32975; 16694 40007; 15784 35937; 12165 26430; 9118 24795]"),
    ("Upper integrator voltage limit, Vu", "Upper integrator voltage limit, Vu", "Maximum", "value", "-Inf"),
    ("Lower integrator voltage limit, Vl", "Lower integrator voltage limit, Vl", "Minimum", "value", "-Inf"),
    ("Entropic Coefficient, EntdUdT", "Entropic Coefficient, EntdUdT", "Lookup table", "value", "[-0.2226 -0.2922 -0.1085 -0.0580 0.1027 0.1195 0.0549 -0.0202 -0.0231 0.0165 0.0324]/1000"),
    ("Hysteresis Rate, HystRate", "Hysteresis Rate, HystRate", "Hysteresis rate", "value", "0.1"),
    ("Maximum Hysteresis Voltage, MaxHystVolt", "Maximum Hysteresis Voltage, MaxHystVolt", "Lookup table", "value", "[0 0;0 0;0 0;0 0;0 0; 0 0; 0 0; 0 0; 0 0; 0 0; 0 0]"),
    ("Instantaneous Hysteresis Voltage, InstHystVolt", "Instantaneous Hysteresis Voltage, InstHystVolt", "Lookup table", "value", "[0 0;0 0;0 0;0 0;0 0; 0 0; 0 0; 0 0; 0 0; 0 0; 0 0]"),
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
    # Initial battery capacity：选择量，按文档取值分支
    _v = _get(values, "Initial battery capacity")
    if _v is None:
        parts.append("Input or parameter = Parameter")
    elif _same(_v, "Parameter"):
        parts.append("Input or parameter = Parameter")
    elif _same(_v, "External Input"):
        parts.append("Input or parameter = External Input")
    else:
        parts.append("Input or parameter = " + _one(_v))
    # Output battery voltage：选择量，按文档取值分支
    _v = _get(values, "Output battery voltage")
    if _v is None:
        parts.append("Unfiltered or Filter = Unfiltered")
    elif _same(_v, "Unfiltered"):
        parts.append("Unfiltered or Filter = Unfiltered")
    elif _same(_v, "Filtered"):
        parts.append("Unfiltered or Filter = Filtered")
    else:
        parts.append("Unfiltered or Filter = " + _one(_v))
    # Include current polarity：开关量，if/else 分支
    _v = _get(values, "Include current polarity")
    if _v is None:
        parts.append("Add current direction = off")
    elif _on(_v):
        parts.append("Add current direction = on")
    else:
        parts.append("Add current direction = off")
    # Include hysteresis：开关量，if/else 分支
    _v = _get(values, "Include hysteresis")
    if _v is None:
        parts.append("Add hysteresis voltage = off")
    elif _on(_v):
        parts.append("Add hysteresis voltage = on")
    else:
        parts.append("Add hysteresis voltage = off")
    # Include entropic heating：开关量，if/else 分支
    _v = _get(values, "Include entropic heating")
    if _v is None:
        parts.append("Add entropic heating = off")
    elif _on(_v):
        parts.append("Add entropic heating = on")
    else:
        parts.append("Add entropic heating = off")
    # Number of series RC pairs：选择量，按文档取值分支
    _v = _get(values, "Number of series RC pairs")
    if _v is None:
        parts.append("RC pairs = 1")
    elif _same(_v, "1"):
        parts.append("RC pairs = 1")
    elif _same(_v, "0"):
        parts.append("RC pairs = 0")
    elif _same(_v, "2"):
        parts.append("RC pairs = 2")
    elif _same(_v, "3"):
        parts.append("RC pairs = 3")
    elif _same(_v, "4"):
        parts.append("RC pairs = 4")
    elif _same(_v, "5"):
        parts.append("RC pairs = 5")
    else:
        parts.append("RC pairs = " + _one(_v))
    # Open circuit voltage Em table data, Em：要填值或数据，取实例值或占位符
    _v = _get(values, "Open circuit voltage Em table data, Em")
    if _v in (None, ''):
        parts.append("Voltage table = [3.5042 3.5136; 3.5573 3.5646; 3.6009 3.6153; 3.6393 3.6565; 3.6742 3.6889; 3.7121 3.7214; 3.7937 3.8078; 3.8753 3.8945; 3.97 3.9859; 4.0764 4.0821; 4.1924 4.193]")
    else:
        parts.append("Voltage table = " + _one(_v))
    # Series resistance table data, R0：要填值或数据，取实例值或占位符
    _v = _get(values, "Series resistance table data, R0")
    if _v not in (None, ''):
        parts.append("Resistance array = " + _one(_v))
    # Series charge resistance table data, R0Charge：要填值或数据，取实例值或占位符
    _v = _get(values, "Series charge resistance table data, R0Charge")
    if _v not in (None, ''):
        parts.append("Charge resistance array = " + _one(_v))
    # Series discharge resistance table data, R0Discharge：要填值或数据，取实例值或占位符
    _v = _get(values, "Series discharge resistance table data, R0Discharge")
    if _v not in (None, ''):
        parts.append("Discharge resistance array = " + _one(_v))
    # State of charge breakpoints, SOC_BP：要填值或数据，取实例值或占位符
    _v = _get(values, "State of charge breakpoints, SOC_BP")
    if _v in (None, ''):
        parts.append("SOC breakpoints = [0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1]")
    else:
        parts.append("SOC breakpoints = " + _one(_v))
    # Temperature breakpoints, Temperature_BP：要填值或数据，取实例值或占位符
    _v = _get(values, "Temperature breakpoints, Temperature_BP")
    if _v in (None, ''):
        parts.append("Battery = [293.15 313.15]")
    else:
        parts.append("Battery = " + _one(_v))
    # Battery capacity table, BattCap：要填值或数据，取实例值或占位符
    _v = _get(values, "Battery capacity table, BattCap")
    if _v in (None, ''):
        parts.append("Capacity = [28 28]")
    else:
        parts.append("Capacity = " + _one(_v))
    # Initial battery capacity, BattCapInit：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial battery capacity, BattCapInit")
    if _v in (None, ''):
        parts.append("Capacity = 28")
    else:
        parts.append("Capacity = " + _one(_v))
    # Initial capacitor voltage, InitialCapVoltage：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial capacitor voltage, InitialCapVoltage")
    if _v in (None, ''):
        parts.append("Voltage = 0")
    else:
        parts.append("Voltage = " + _one(_v))
    # Output battery voltage time constant, Tc：要填值或数据，取实例值或占位符
    _v = _get(values, "Output battery voltage time constant, Tc")
    if _v in (None, ''):
        parts.append("Filter time constant = 1/1000")
    else:
        parts.append("Filter time constant = " + _one(_v))
    # Output battery voltage initial value, Vinit：要填值或数据，取实例值或占位符
    _v = _get(values, "Output battery voltage initial value, Vinit")
    if _v in (None, ''):
        parts.append("Filter initial voltage = 4.193")
    else:
        parts.append("Filter initial voltage = " + _one(_v))
    # Network resistance table data, R n：要填值或数据，取实例值或占位符
    _v = _get(values, "Network resistance table data, R n")
    if _v in (None, ''):
        parts.append("Lookup table = [0.010342 0.0012244; 0.0067316 0.0011396; 0.0051156 0.0012661; 0.0043447 0.0012265; 0.0038826 0.0011163; 0.0034226 0.0009968; 0.003346 0.0011458; 0.0033222 0.001345; 0.0033201 0.0013091; 0.0032886 0.0010986; 0.0028114 0.0010309]")
    else:
        parts.append("Lookup table = " + _one(_v))
    # Network capacitance table data, C n：要填值或数据，取实例值或占位符
    _v = _get(values, "Network capacitance table data, C n")
    if _v in (None, ''):
        parts.append("Lookup table = [2287.7 11897; 6122 24515; 18460 42098; 20975 44453; 15254 33098; 10440 24492; 13903 32975; 16694 40007; 15784 35937; 12165 26430; 9118 24795]")
    else:
        parts.append("Lookup table = " + _one(_v))
    # Network charge resistance table data, R n Charge：要填值或数据，取实例值或占位符
    _v = _get(values, "Network charge resistance table data, R n Charge")
    if _v in (None, ''):
        parts.append("Lookup table = [0.010342 0.0012244; 0.0067316 0.0011396; 0.0051156 0.0012661; 0.0043447 0.0012265; 0.0038826 0.0011163; 0.0034226 0.0009968; 0.003346 0.0011458; 0.0033222 0.001345; 0.0033201 0.0013091; 0.0032886 0.0010986; 0.0028114 0.0010309]")
    else:
        parts.append("Lookup table = " + _one(_v))
    # Network charge capacitance table data, C n Charge：要填值或数据，取实例值或占位符
    _v = _get(values, "Network charge capacitance table data, C n Charge")
    if _v in (None, ''):
        parts.append("Lookup table = [2287.7 11897; 6122 24515; 18460 42098; 20975 44453; 15254 33098; 10440 24492; 13903 32975; 16694 40007; 15784 35937; 12165 26430; 9118 24795]")
    else:
        parts.append("Lookup table = " + _one(_v))
    # Network discharge resistance table data, R n Discharge：要填值或数据，取实例值或占位符
    _v = _get(values, "Network discharge resistance table data, R n Discharge")
    if _v in (None, ''):
        parts.append("Lookup table = [0.010342 0.0012244; 0.0067316 0.0011396; 0.0051156 0.0012661; 0.0043447 0.0012265; 0.0038826 0.0011163; 0.0034226 0.0009968; 0.003346 0.0011458; 0.0033222 0.001345; 0.0033201 0.0013091; 0.0032886 0.0010986; 0.0028114 0.0010309]")
    else:
        parts.append("Lookup table = " + _one(_v))
    # Network discharge capacitance table data, C n Disharge：要填值或数据，取实例值或占位符
    _v = _get(values, "Network discharge capacitance table data, C n Disharge")
    if _v in (None, ''):
        parts.append("Lookup table = [2287.7 11897; 6122 24515; 18460 42098; 20975 44453; 15254 33098; 10440 24492; 13903 32975; 16694 40007; 15784 35937; 12165 26430; 9118 24795]")
    else:
        parts.append("Lookup table = " + _one(_v))
    # Upper integrator voltage limit, Vu：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper integrator voltage limit, Vu")
    if _v in (None, ''):
        parts.append("Maximum = -Inf")
    else:
        parts.append("Maximum = " + _one(_v))
    # Lower integrator voltage limit, Vl：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower integrator voltage limit, Vl")
    if _v in (None, ''):
        parts.append("Minimum = -Inf")
    else:
        parts.append("Minimum = " + _one(_v))
    # Entropic Coefficient, EntdUdT：要填值或数据，取实例值或占位符
    _v = _get(values, "Entropic Coefficient, EntdUdT")
    if _v in (None, ''):
        parts.append("Lookup table = [-0.2226 -0.2922 -0.1085 -0.0580 0.1027 0.1195 0.0549 -0.0202 -0.0231 0.0165 0.0324]/1000")
    else:
        parts.append("Lookup table = " + _one(_v))
    # Hysteresis Rate, HystRate：要填值或数据，取实例值或占位符
    _v = _get(values, "Hysteresis Rate, HystRate")
    if _v in (None, ''):
        parts.append("Hysteresis rate = 0.1")
    else:
        parts.append("Hysteresis rate = " + _one(_v))
    # Maximum Hysteresis Voltage, MaxHystVolt：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum Hysteresis Voltage, MaxHystVolt")
    if _v in (None, ''):
        parts.append("Lookup table = [0 0;0 0;0 0;0 0;0 0; 0 0; 0 0; 0 0; 0 0; 0 0; 0 0]")
    else:
        parts.append("Lookup table = " + _one(_v))
    # Instantaneous Hysteresis Voltage, InstHystVolt：要填值或数据，取实例值或占位符
    _v = _get(values, "Instantaneous Hysteresis Voltage, InstHystVolt")
    if _v in (None, ''):
        parts.append("Lookup table = [0 0;0 0;0 0;0 0;0 0; 0 0; 0 0; 0 0; 0 0; 0 0; 0 0]")
    else:
        parts.append("Lookup table = " + _one(_v))

