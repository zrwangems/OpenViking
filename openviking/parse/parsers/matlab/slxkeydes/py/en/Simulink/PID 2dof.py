# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Continuous/PID_Controller_2DOF.md
"""块描述：PID 2dof（Simulink，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PID 2dof"
TITLE = "PID Controller (2DOF)"
TOOLBOX = "Simulink"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Continuous/PID_Controller_2DOF.md",
    "Simulink/Discrete/Discrete_PID_Controller_2DOF.md",
    "Control System Toolbox/Linear Parameter Varying/Discrete_Varying_2DOF_PID.md",
    "Control System Toolbox/Linear Parameter Varying/Varying_2DOF_PID.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Continuous-time or discrete-time two-degree-of-freedom PID controller"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The PID Controller (2DOF) block implements a two-degree-of-freedom PID controller (PID, PI, or PD). The block is identical to the Discrete PID Controller (2DOF) block with the Time domain parameter set to Continuous-time."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Ref", "input", "Reference signal scalar | vector"),
    ("Port_1( y )", "input", "Measured system output scalar | vector"),
    ("ydot", "input", "Externally sourced derivative scalar | vector"),
    ("P", "input", "Proportional gain scalar | vector"),
    ("I", "input", "Integral gain scalar | vector"),
    ("I*T s", "input", "Integral gain multiplied by sample time scalar | vector"),
    ("D", "input", "Derivative gain scalar | vector"),
    ("N", "input", "Filter coefficient scalar | vector"),
    ("b", "input", "Proportional setpoint weight scalar | vector"),
    ("c", "input", "Derivative setpoint weight scalar | vector"),
    ("Reset", "input", "External reset trigger scalar"),
    ("I 0", "input", "Integrator initial condition scalar | vector"),
    ("D 0", "input", "Filter initial condition scalar | vector"),
    ("up", "input", "Output saturation upper limit scalar | vector"),
    ("lo", "input", "Output saturation lower limit scalar | vector"),
    ("TR", "input", "Tracking signal scalar | vector"),
    ("T DTI", "input", "Discrete-integrator time scalar"),
    ("extAW", "input", "External anti-windup algorithm scalar | vector"),
    ("Port_1( u )", "output", "Controller output scalar | vector"),
    ("preInt", "output", "Pre-integrator signal scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Controller", "Controller", "Controller type", "choice", "PID"),
    ("Form", "Form", "Controller structure", "choice", "Parallel"),
    ("Time domain", "Time domain", "Specify continuous-time or discrete-time controller", "choice", "Continuous-time"),
    ("PID Controller is inside a conditionally executed subsystem", "PID Controller is inside a conditionally executed subsystem", "Enable the discrete-integrator time port", "toggle", "off"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Discrete interval between samples", "value", "–1"),
    ("Integrator method", "Integrator method", "Method for computing integral in discrete-time controller Forward", "choice", "Euler"),
    ("Filter method", "Filter method", "Method for computing derivative in discrete-time controller Forward", "choice", "Euler"),
    ("Source", "Source", "Source for controller gains and filter coefficient", "choice", "internal"),
    ("Proportional (P)", "Proportional (P)", "Proportional gain", "value", "1"),
    ("Integral (I)", "Integral (I)", "Integral gain", "value", "1"),
    ("Integral (I*Ts)", "Integral (I*Ts)", "Integral gain multiplied by sample time", "value", "1"),
    ("Use I*Ts", "Use I*Ts", "Use integral gain multiplied by sample time", "toggle", "off"),
    ("Derivative (D)", "Derivative (D)", "Derivative gain", "value", "0"),
    ("Use externally sourced derivative", "Use externally sourced derivative", "Specify derivative at block input port", "toggle", "off"),
    ("Use filtered derivative", "Use filtered derivative", "Apply filter to derivative term", "toggle", "on"),
    ("Filter coefficient (N)", "Filter coefficient (N)", "Derivative filter coefficient", "value", "100"),
    ("Setpoint weight (b)", "Setpoint weight (b)", "Proportional setpoint weight", "value", "1"),
    ("Setpoint weight (c)", "Setpoint weight (c)", "Derivative setpoint weight", "value", "1"),
    ("Select tuning method", "Select tuning method", "Tool for automatic tuning of controller coefficients Transfer Function Based", "choice", "(PID Tuner App)"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "Detect zero crossings on reset and on entering or leaving a saturation state", "toggle", "on"),
    ("Integrator", "Integrator", "Integrator initial condition", "value", "0"),
    ("Filter", "Filter", "Filter initial condition", "value", "0"),
    ("Differentiator", "Differentiator", "Initial condition for unfiltered derivative", "value", "0"),
    ("Initial condition setting", "Initial condition setting", "Location at which initial condition is applied", "choice", "Auto"),
    ("External reset", "External reset", "Trigger for resetting integrator and filter values", "choice", "none"),
    ("Ignore reset when linearizing", "Ignore reset when linearizing", "Force linearization to ignore reset", "toggle", "off"),
    ("Enable tracking mode", "Enable tracking mode", "Activate signal tracking", "toggle", "off"),
    ("Tracking coefficient (Kt)", "Tracking coefficient (Kt)", "Gain of signal-tracking feedback loop", "value", "1"),
    ("Limit Output", "Limit Output", "Limit block output to specified saturation values", "toggle", "off"),
    ("Upper limit", "Upper limit", "Upper saturation limit for block output", "value", "Inf"),
    ("Lower limit", "Lower limit", "Lower saturation limit for block output", "value", "-Inf"),
    ("Ignore saturation when linearizing", "Ignore saturation when linearizing", "Force linearization to ignore output limits", "toggle", "off"),
    ("Anti-windup method", "Anti-windup method", "Integrator anti-windup method", "choice", "none"),
    ("Back-calculation coefficient (Kb)", "Back-calculation coefficient (Kb)", "Gain coefficient of anti-windup feedback loop", "value", "1"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "Prevent fixed-point tools from overriding data types", "toggle", "off"),
    ("State name (e.g., 'position')", "State name (e.g., 'position')", "Name for continuous-time filter and integrator states", "value", "''"),
    ("State name", "State name", "Names for discrete-time filter and integrator states empty", "value", "string"),
    ("State name must resolve to Simulink signal object", "State name must resolve to Simulink signal object", "Require that state name resolve to a signal object", "toggle", "off"),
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
    # Controller：选择量，按文档取值分支
    _v = _get(values, "Controller")
    if _v is None:
        parts.append("Controller type = PID")
    elif _same(_v, "PID"):
        parts.append("Controller type = PID")
    elif _same(_v, "PI"):
        parts.append("Controller type = PI")
    elif _same(_v, "PD"):
        parts.append("Controller type = PD")
    else:
        parts.append("Controller type = " + _one(_v))
    # Form：选择量，按文档取值分支
    _v = _get(values, "Form")
    if _v is None:
        parts.append("Controller structure = Parallel")
    elif _same(_v, "Parallel"):
        parts.append("Controller structure = Parallel")
    elif _same(_v, "Ideal"):
        parts.append("Controller structure = Ideal")
    else:
        parts.append("Controller structure = " + _one(_v))
    # Time domain：选择量，按文档取值分支
    _v = _get(values, "Time domain")
    if _v is None:
        parts.append("Specify continuous-time or discrete-time controller = Continuous-time")
    elif _same(_v, "Continuous-time"):
        parts.append("Specify continuous-time or discrete-time controller = Continuous-time")
    elif _same(_v, "Discrete-time"):
        parts.append("Specify continuous-time or discrete-time controller = Discrete-time")
    else:
        parts.append("Specify continuous-time or discrete-time controller = " + _one(_v))
    # PID Controller is inside a conditionally executed subsystem：开关量，if/else 分支
    _v = _get(values, "PID Controller is inside a conditionally executed subsystem")
    if _v is None:
        parts.append("Enable the discrete-integrator time port = off")
    elif _on(_v):
        parts.append("Enable the discrete-integrator time port = on")
    else:
        parts.append("Enable the discrete-integrator time port = off")
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Discrete interval between samples = –1")
    else:
        parts.append("Discrete interval between samples = " + _one(_v))
    # Integrator method：选择量，按文档取值分支
    _v = _get(values, "Integrator method")
    if _v is None:
        parts.append("Method for computing integral in discrete-time controller Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("Method for computing integral in discrete-time controller Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("Method for computing integral in discrete-time controller Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("Method for computing integral in discrete-time controller Forward = Trapezoidal")
    else:
        parts.append("Method for computing integral in discrete-time controller Forward = " + _one(_v))
    # Filter method：选择量，按文档取值分支
    _v = _get(values, "Filter method")
    if _v is None:
        parts.append("Method for computing derivative in discrete-time controller Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("Method for computing derivative in discrete-time controller Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("Method for computing derivative in discrete-time controller Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("Method for computing derivative in discrete-time controller Forward = Trapezoidal")
    else:
        parts.append("Method for computing derivative in discrete-time controller Forward = " + _one(_v))
    # Source：选择量，按文档取值分支
    _v = _get(values, "Source")
    if _v is None:
        parts.append("Source for controller gains and filter coefficient = internal")
    elif _same(_v, "internal"):
        parts.append("Source for controller gains and filter coefficient = internal")
    elif _same(_v, "external"):
        parts.append("Source for controller gains and filter coefficient = external")
    else:
        parts.append("Source for controller gains and filter coefficient = " + _one(_v))
    # Proportional (P)：要填值或数据，取实例值或占位符
    _v = _get(values, "Proportional (P)")
    if _v in (None, ''):
        parts.append("Proportional gain = 1")
    else:
        parts.append("Proportional gain = " + _one(_v))
    # Integral (I)：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral (I)")
    if _v in (None, ''):
        parts.append("Integral gain = 1")
    else:
        parts.append("Integral gain = " + _one(_v))
    # Integral (I*Ts)：要填值或数据，取实例值或占位符
    _v = _get(values, "Integral (I*Ts)")
    if _v in (None, ''):
        parts.append("Integral gain multiplied by sample time = 1")
    else:
        parts.append("Integral gain multiplied by sample time = " + _one(_v))
    # Use I*Ts：开关量，if/else 分支
    _v = _get(values, "Use I*Ts")
    if _v is None:
        parts.append("Use integral gain multiplied by sample time = off")
    elif _on(_v):
        parts.append("Use integral gain multiplied by sample time = on")
    else:
        parts.append("Use integral gain multiplied by sample time = off")
    # Derivative (D)：要填值或数据，取实例值或占位符
    _v = _get(values, "Derivative (D)")
    if _v in (None, ''):
        parts.append("Derivative gain = 0")
    else:
        parts.append("Derivative gain = " + _one(_v))
    # Use externally sourced derivative：开关量，if/else 分支
    _v = _get(values, "Use externally sourced derivative")
    if _v is None:
        parts.append("Specify derivative at block input port = off")
    elif _on(_v):
        parts.append("Specify derivative at block input port = on")
    else:
        parts.append("Specify derivative at block input port = off")
    # Use filtered derivative：开关量，if/else 分支
    _v = _get(values, "Use filtered derivative")
    if _v is None:
        parts.append("Apply filter to derivative term = on")
    elif _on(_v):
        parts.append("Apply filter to derivative term = on")
    else:
        parts.append("Apply filter to derivative term = off")
    # Filter coefficient (N)：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter coefficient (N)")
    if _v in (None, ''):
        parts.append("Derivative filter coefficient = 100")
    else:
        parts.append("Derivative filter coefficient = " + _one(_v))
    # Setpoint weight (b)：要填值或数据，取实例值或占位符
    _v = _get(values, "Setpoint weight (b)")
    if _v in (None, ''):
        parts.append("Proportional setpoint weight = 1")
    else:
        parts.append("Proportional setpoint weight = " + _one(_v))
    # Setpoint weight (c)：要填值或数据，取实例值或占位符
    _v = _get(values, "Setpoint weight (c)")
    if _v in (None, ''):
        parts.append("Derivative setpoint weight = 1")
    else:
        parts.append("Derivative setpoint weight = " + _one(_v))
    # Select tuning method：选择量，按文档取值分支
    _v = _get(values, "Select tuning method")
    if _v is None:
        parts.append("Tool for automatic tuning of controller coefficients Transfer Function Based = (PID Tuner App)")
    elif _same(_v, "(PID Tuner App)"):
        parts.append("Tool for automatic tuning of controller coefficients Transfer Function Based = (PID Tuner App)")
    elif _same(_v, "Frequency Response Based"):
        parts.append("Tool for automatic tuning of controller coefficients Transfer Function Based = Frequency Response Based")
    else:
        parts.append("Tool for automatic tuning of controller coefficients Transfer Function Based = " + _one(_v))
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("Detect zero crossings on reset and on entering or leaving a saturation state = on")
    elif _on(_v):
        parts.append("Detect zero crossings on reset and on entering or leaving a saturation state = on")
    else:
        parts.append("Detect zero crossings on reset and on entering or leaving a saturation state = off")
    # Integrator：要填值或数据，取实例值或占位符
    _v = _get(values, "Integrator")
    if _v in (None, ''):
        parts.append("Integrator initial condition = 0")
    else:
        parts.append("Integrator initial condition = " + _one(_v))
    # Filter：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter")
    if _v in (None, ''):
        parts.append("Filter initial condition = 0")
    else:
        parts.append("Filter initial condition = " + _one(_v))
    # Differentiator：要填值或数据，取实例值或占位符
    _v = _get(values, "Differentiator")
    if _v in (None, ''):
        parts.append("Initial condition for unfiltered derivative = 0")
    else:
        parts.append("Initial condition for unfiltered derivative = " + _one(_v))
    # Initial condition setting：选择量，按文档取值分支
    _v = _get(values, "Initial condition setting")
    if _v is None:
        parts.append("Location at which initial condition is applied = Auto")
    elif _same(_v, "Auto"):
        parts.append("Location at which initial condition is applied = Auto")
    elif _same(_v, "Output"):
        parts.append("Location at which initial condition is applied = Output")
    else:
        parts.append("Location at which initial condition is applied = " + _one(_v))
    # External reset：选择量，按文档取值分支
    _v = _get(values, "External reset")
    if _v is None:
        parts.append("Trigger for resetting integrator and filter values = none")
    elif _same(_v, "none"):
        parts.append("Trigger for resetting integrator and filter values = none")
    elif _same(_v, "rising"):
        parts.append("Trigger for resetting integrator and filter values = rising")
    elif _same(_v, "falling"):
        parts.append("Trigger for resetting integrator and filter values = falling")
    elif _same(_v, "either"):
        parts.append("Trigger for resetting integrator and filter values = either")
    elif _same(_v, "level"):
        parts.append("Trigger for resetting integrator and filter values = level")
    else:
        parts.append("Trigger for resetting integrator and filter values = " + _one(_v))
    # Ignore reset when linearizing：开关量，if/else 分支
    _v = _get(values, "Ignore reset when linearizing")
    if _v is None:
        parts.append("Force linearization to ignore reset = off")
    elif _on(_v):
        parts.append("Force linearization to ignore reset = on")
    else:
        parts.append("Force linearization to ignore reset = off")
    # Enable tracking mode：开关量，if/else 分支
    _v = _get(values, "Enable tracking mode")
    if _v is None:
        parts.append("Activate signal tracking = off")
    elif _on(_v):
        parts.append("Activate signal tracking = on")
    else:
        parts.append("Activate signal tracking = off")
    # Tracking coefficient (Kt)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tracking coefficient (Kt)")
    if _v in (None, ''):
        parts.append("Gain of signal-tracking feedback loop = 1")
    else:
        parts.append("Gain of signal-tracking feedback loop = " + _one(_v))
    # Limit Output：开关量，if/else 分支
    _v = _get(values, "Limit Output")
    if _v is None:
        parts.append("Limit block output to specified saturation values = off")
    elif _on(_v):
        parts.append("Limit block output to specified saturation values = on")
    else:
        parts.append("Limit block output to specified saturation values = off")
    # Upper limit：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper limit")
    if _v in (None, ''):
        parts.append("Upper saturation limit for block output = Inf")
    else:
        parts.append("Upper saturation limit for block output = " + _one(_v))
    # Lower limit：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower limit")
    if _v in (None, ''):
        parts.append("Lower saturation limit for block output = -Inf")
    else:
        parts.append("Lower saturation limit for block output = " + _one(_v))
    # Ignore saturation when linearizing：开关量，if/else 分支
    _v = _get(values, "Ignore saturation when linearizing")
    if _v is None:
        parts.append("Force linearization to ignore output limits = off")
    elif _on(_v):
        parts.append("Force linearization to ignore output limits = on")
    else:
        parts.append("Force linearization to ignore output limits = off")
    # Anti-windup method：选择量，按文档取值分支
    _v = _get(values, "Anti-windup method")
    if _v is None:
        parts.append("Integrator anti-windup method = none")
    elif _same(_v, "none"):
        parts.append("Integrator anti-windup method = none")
    elif _same(_v, "back-calculation"):
        parts.append("Integrator anti-windup method = back-calculation")
    elif _same(_v, "clamping"):
        parts.append("Integrator anti-windup method = clamping")
    elif _same(_v, "external"):
        parts.append("Integrator anti-windup method = external")
    else:
        parts.append("Integrator anti-windup method = " + _one(_v))
    # Back-calculation coefficient (Kb)：要填值或数据，取实例值或占位符
    _v = _get(values, "Back-calculation coefficient (Kb)")
    if _v in (None, ''):
        parts.append("Gain coefficient of anti-windup feedback loop = 1")
    else:
        parts.append("Gain coefficient of anti-windup feedback loop = " + _one(_v))
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode for fixed-point operations = Floor")
    else:
        parts.append("Rounding mode for fixed-point operations = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Method of overflow action = off")
    elif _on(_v):
        parts.append("Method of overflow action = on")
    else:
        parts.append("Method of overflow action = off")
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    # State name (e.g., 'position')：要填值或数据，取实例值或占位符
    _v = _get(values, "State name (e.g., 'position')")
    if _v in (None, ''):
        parts.append("Name for continuous-time filter and integrator states = ''")
    else:
        parts.append("Name for continuous-time filter and integrator states = " + _one(_v))
    # State name：要填值或数据，取实例值或占位符
    _v = _get(values, "State name")
    if _v in (None, ''):
        parts.append("Names for discrete-time filter and integrator states empty = string")
    else:
        parts.append("Names for discrete-time filter and integrator states empty = " + _one(_v))
    # State name must resolve to Simulink signal object：开关量，if/else 分支
    _v = _get(values, "State name must resolve to Simulink signal object")
    if _v is None:
        parts.append("Require that state name resolve to a signal object = off")
    elif _on(_v):
        parts.append("Require that state name resolve to a signal object = on")
    else:
        parts.append("Require that state name resolve to a signal object = off")

