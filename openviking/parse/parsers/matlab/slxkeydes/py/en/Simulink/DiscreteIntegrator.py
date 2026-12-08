# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Commonly Used Blocks/Discrete_Time_Integrator.md
"""块描述：DiscreteIntegrator（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DiscreteIntegrator"
TITLE = "Discrete-Time Integrator"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/Discrete_Time_Integrator.md",
    "Simulink/Discrete/Discrete_Time_Integrator.md",
    "Simulink/Quick Insert/Discrete/Accumulator.md",
    "HDL Coder/Discrete/Discrete_Time_Integrator.md",
    "HDL Coder/HDL Floating Point Operations/Discrete_Time_Integrator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Perform discrete-time integration or accumulation of signal"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Discrete-Time Integrator block in place of the Integrator block to create a purely discrete model. With the Discrete-Time Integrator block, you can: Define initial conditions on the block dialog box or as input to the。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal scalar | vector | matrix"),
    ("External reset", "input", "External reset signal scalar"),
    ("IC", "input", "Initial conditions of the states scalar | vector | matrix"),
    ("Port_1", "output", "Discrete-time integration or accumulation of input scalar | vector | matrix"),
    ("Port_2", "output", "Saturation output scalar | vector | matrix"),
    ("Port_3", "output", "State output scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Integrator method", "Integrator method", "Accumulation method", "choice", "Integration: Forward Euler"),
    ("Gain value", "Gain value", "Value to multiply with integrator input", "value", "1.0"),
    ("External reset", "External reset", "Select when to reset states to initial conditions", "choice", "none"),
    ("Initial condition source", "Initial condition source", "Option to set initial condition using external signal", "choice", "internal"),
    ("Initial condition", "Initial condition", "Initial condition of states", "value", "0"),
    ("Initial condition setting", "Initial condition setting", "Select where to apply the initial condition", "choice", "Auto"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Interval between samples", "value", "-1"),
    ("Limit output", "Limit output", "Limit block output values to specified range", "toggle", "off"),
    ("Upper saturation limit", "Upper saturation limit", "Upper limit for the integral", "value", "inf"),
    ("Lower saturation limit", "Lower saturation limit", "Lower limit for the integral", "value", "-inf"),
    ("Show saturation port", "Show saturation port", "Enable saturation output port", "toggle", "off"),
    ("Show state port", "Show state port", "Enable state output port", "toggle", "off"),
    ("Ignore limit and reset when linearizing", "Ignore limit and reset when linearizing", "Treat block as not resettable", "toggle", "off"),
    ("Output minimum", "Output minimum", "Minimum output value for range checking", "value", "[]"),
    ("Output maximum", "Output maximum", "Maximum output value for range checking", "value", "[]"),
    ("Data type", "Data type", "Output data type", "value", "Inherit: Inherit via internal rule"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "Option to prevent fixed-point tools from overriding Output data type", "toggle", "off"),
    ("Integer rounding mode", "Integer rounding mode", "Specify the rounding mode for fixed-point operations", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
    ("Mode", "Mode", "Select data type mode", "choice", "Inherit"),
    ("Data type override", "Data type override", "Specify data type override mode for this signal", "choice", "Inherit"),
    ("Signedness", "Signedness", "Signedness of fixed-point data", "choice", "Signed"),
    ("Word length", "Word length", "Bit size of the word that holds the quantized integer", "value", "16"),
    ("Scaling", "Scaling", "Method for scaling fixed-point data", "choice", "Best precision"),
    ("Fraction length", "Fraction length", "Specify fraction length for fixed-point data type", "value", "0"),
    ("Slope", "Slope", "Specify slope for the fixed-point data type", "value", "2^0"),
    ("Bias", "Bias", "Specify bias for the fixed-point data type", "value", "0"),
    ("State name", "State name", "Unique name for block state", "choice", "''"),
    ("State name must resolve to Simulink signal object", "State name must resolve to Simulink signal object", "Option to require that state names resolve to signal object", "toggle", "off"),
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
    # Integrator method：选择量，按文档取值分支
    _v = _get(values, "Integrator method")
    if _v is None:
        parts.append("Accumulation method = Integration: Forward Euler")
    elif _same(_v, "Integration: Forward Euler"):
        parts.append("Accumulation method = Integration: Forward Euler")
    elif _same(_v, "Integration: Backward Euler"):
        parts.append("Accumulation method = Integration: Backward Euler")
    elif _same(_v, "Integration: Trapezoidal"):
        parts.append("Accumulation method = Integration: Trapezoidal")
    elif _same(_v, "Accumulation: Forward Euler"):
        parts.append("Accumulation method = Accumulation: Forward Euler")
    elif _same(_v, "Accumulation: Backward Euler"):
        parts.append("Accumulation method = Accumulation: Backward Euler")
    elif _same(_v, "Accumulation: Trapezoidal"):
        parts.append("Accumulation method = Accumulation: Trapezoidal")
    else:
        parts.append("Accumulation method = " + _one(_v))
    # Gain value：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain value")
    if _v in (None, ''):
        parts.append("Value to multiply with integrator input = 1.0")
    else:
        parts.append("Value to multiply with integrator input = " + _one(_v))
    # External reset：选择量，按文档取值分支
    _v = _get(values, "External reset")
    if _v is None:
        parts.append("Select when to reset states to initial conditions = none")
    elif _same(_v, "none"):
        parts.append("Select when to reset states to initial conditions = none")
    elif _same(_v, "rising"):
        parts.append("Select when to reset states to initial conditions = rising")
    elif _same(_v, "falling"):
        parts.append("Select when to reset states to initial conditions = falling")
    elif _same(_v, "either"):
        parts.append("Select when to reset states to initial conditions = either")
    elif _same(_v, "level"):
        parts.append("Select when to reset states to initial conditions = level")
    elif _same(_v, "sampled level"):
        parts.append("Select when to reset states to initial conditions = sampled level")
    else:
        parts.append("Select when to reset states to initial conditions = " + _one(_v))
    # Initial condition source：选择量，按文档取值分支
    _v = _get(values, "Initial condition source")
    if _v is None:
        parts.append("Option to set initial condition using external signal = internal")
    elif _same(_v, "internal"):
        parts.append("Option to set initial condition using external signal = internal")
    elif _same(_v, "external"):
        parts.append("Option to set initial condition using external signal = external")
    else:
        parts.append("Option to set initial condition using external signal = " + _one(_v))
    # Initial condition：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial condition")
    if _v in (None, ''):
        parts.append("Initial condition of states = 0")
    else:
        parts.append("Initial condition of states = " + _one(_v))
    # Initial condition setting：选择量，按文档取值分支
    _v = _get(values, "Initial condition setting")
    if _v is None:
        parts.append("Select where to apply the initial condition = Auto")
    elif _same(_v, "Auto"):
        parts.append("Select where to apply the initial condition = Auto")
    elif _same(_v, "Output"):
        parts.append("Select where to apply the initial condition = Output")
    elif _same(_v, "Compatibility"):
        parts.append("Select where to apply the initial condition = Compatibility")
    else:
        parts.append("Select where to apply the initial condition = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Interval between samples = -1")
    else:
        parts.append("Interval between samples = " + _one(_v))
    # Limit output：开关量，if/else 分支
    _v = _get(values, "Limit output")
    if _v is None:
        parts.append("Limit block output values to specified range = off")
    elif _on(_v):
        parts.append("Limit block output values to specified range = on")
    else:
        parts.append("Limit block output values to specified range = off")
    # Upper saturation limit：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper saturation limit")
    if _v in (None, ''):
        parts.append("Upper limit for the integral = inf")
    else:
        parts.append("Upper limit for the integral = " + _one(_v))
    # Lower saturation limit：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower saturation limit")
    if _v in (None, ''):
        parts.append("Lower limit for the integral = -inf")
    else:
        parts.append("Lower limit for the integral = " + _one(_v))
    # Show saturation port：开关量，if/else 分支
    _v = _get(values, "Show saturation port")
    if _v is None:
        parts.append("Enable saturation output port = off")
    elif _on(_v):
        parts.append("Enable saturation output port = on")
    else:
        parts.append("Enable saturation output port = off")
    # Show state port：开关量，if/else 分支
    _v = _get(values, "Show state port")
    if _v is None:
        parts.append("Enable state output port = off")
    elif _on(_v):
        parts.append("Enable state output port = on")
    else:
        parts.append("Enable state output port = off")
    # Ignore limit and reset when linearizing：开关量，if/else 分支
    _v = _get(values, "Ignore limit and reset when linearizing")
    if _v is None:
        parts.append("Treat block as not resettable = off")
    elif _on(_v):
        parts.append("Treat block as not resettable = on")
    else:
        parts.append("Treat block as not resettable = off")
    # Output minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output minimum")
    if _v in (None, ''):
        parts.append("Minimum output value for range checking = []")
    else:
        parts.append("Minimum output value for range checking = " + _one(_v))
    # Output maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output maximum")
    if _v in (None, ''):
        parts.append("Maximum output value for range checking = []")
    else:
        parts.append("Maximum output value for range checking = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("Output data type = Inherit: Inherit via internal rule")
    else:
        parts.append("Output data type = " + _one(_v))
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("Option to prevent fixed-point tools from overriding Output data type = off")
    elif _on(_v):
        parts.append("Option to prevent fixed-point tools from overriding Output data type = on")
    else:
        parts.append("Option to prevent fixed-point tools from overriding Output data type = off")
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("Specify the rounding mode for fixed-point operations = Floor")
    else:
        parts.append("Specify the rounding mode for fixed-point operations = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Method of overflow action = off")
    elif _on(_v):
        parts.append("Method of overflow action = on")
    else:
        parts.append("Method of overflow action = off")
    # Mode：选择量，按文档取值分支
    _v = _get(values, "Mode")
    if _v is None:
        parts.append("Select data type mode = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("Select data type mode = Inherit")
    elif _same(_v, "Built in"):
        parts.append("Select data type mode = Built in")
    elif _same(_v, "Fixed Point"):
        parts.append("Select data type mode = Fixed Point")
    else:
        parts.append("Select data type mode = " + _one(_v))
    # Data type override：选择量，按文档取值分支
    _v = _get(values, "Data type override")
    if _v is None:
        parts.append("Specify data type override mode for this signal = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("Specify data type override mode for this signal = Inherit")
    elif _same(_v, "Off"):
        parts.append("Specify data type override mode for this signal = Off")
    else:
        parts.append("Specify data type override mode for this signal = " + _one(_v))
    # Signedness：选择量，按文档取值分支
    _v = _get(values, "Signedness")
    if _v is None:
        parts.append("Signedness of fixed-point data = Signed")
    elif _same(_v, "Signed"):
        parts.append("Signedness of fixed-point data = Signed")
    elif _same(_v, "Unsigned"):
        parts.append("Signedness of fixed-point data = Unsigned")
    else:
        parts.append("Signedness of fixed-point data = " + _one(_v))
    # Word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("Bit size of the word that holds the quantized integer = 16")
    else:
        parts.append("Bit size of the word that holds the quantized integer = " + _one(_v))
    # Scaling：选择量，按文档取值分支
    _v = _get(values, "Scaling")
    if _v is None:
        parts.append("Method for scaling fixed-point data = Best precision")
    elif _same(_v, "Best precision"):
        parts.append("Method for scaling fixed-point data = Best precision")
    elif _same(_v, "Binary point"):
        parts.append("Method for scaling fixed-point data = Binary point")
    elif _same(_v, "Slope and bias"):
        parts.append("Method for scaling fixed-point data = Slope and bias")
    else:
        parts.append("Method for scaling fixed-point data = " + _one(_v))
    # Fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v in (None, ''):
        parts.append("Specify fraction length for fixed-point data type = 0")
    else:
        parts.append("Specify fraction length for fixed-point data type = " + _one(_v))
    # Slope：要填值或数据，取实例值或占位符
    _v = _get(values, "Slope")
    if _v in (None, ''):
        parts.append("Specify slope for the fixed-point data type = 2^0")
    else:
        parts.append("Specify slope for the fixed-point data type = " + _one(_v))
    # Bias：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias")
    if _v in (None, ''):
        parts.append("Specify bias for the fixed-point data type = 0")
    else:
        parts.append("Specify bias for the fixed-point data type = " + _one(_v))
    # State name：选择量，按文档取值分支
    _v = _get(values, "State name")
    if _v is None:
        parts.append("Unique name for block state = ''")
    elif _same(_v, "''"):
        parts.append("Unique name for block state = ''")
    elif _same(_v, "alphanumeric string"):
        parts.append("Unique name for block state = alphanumeric string")
    else:
        parts.append("Unique name for block state = " + _one(_v))
    # State name must resolve to Simulink signal object：开关量，if/else 分支
    _v = _get(values, "State name must resolve to Simulink signal object")
    if _v is None:
        parts.append("Option to require that state names resolve to signal object = off")
    elif _on(_v):
        parts.append("Option to require that state names resolve to signal object = on")
    else:
        parts.append("Option to require that state names resolve to signal object = off")

