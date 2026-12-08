# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Continuous/Integrator_Second_Order.md
"""块描述：SecondOrderIntegrator（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SecondOrderIntegrator"
TITLE = "Integrator, Second-Order"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Continuous/Integrator_Second_Order.md",
    "Simulink/Continuous/Integrator_Second_Order_Limited.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Second-order integration of input signal"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Second-Order Integrator block and the Second-Order Integrator Limited block solve the second-order initial value problem: d2xdt2=u,dxdt|t=0=dxo,x|t=0=xo, where u is the input to the system."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u", "input", "Input signal u scalar | vector | matrix"),
    ("x0", "input", "Initial condition x0 scalar | vector | matrix"),
    ("dx0", "input", "Initial condition dx0 scalar | vector | matrix"),
    ("External Reset", "input", "Signal for resetting states to initial conditions scalar | vector | matrix"),
    ("x", "output", "Output signal x scalar | vector | matrix"),
    ("dx", "output", "Output signal dx scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Zero-Crossing Detection",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Initial condition source x", "Initial condition source x", "Source of initial condition for state x", "choice", "internal"),
    ("Initial condition x", "Initial condition x", "Initial condition of state x", "value", "0.0"),
    ("Limit x", "Limit x", "Limit values of state x", "toggle", "off"),
    ("Upper limit x", "Upper limit x", "Upper limit of state x", "value", "1"),
    ("Lower limit x", "Lower limit x", "Lower limit of state x", "value", "0"),
    ("Wrap x", "Wrap x", "Enable wrapping of x", "toggle", "off"),
    ("Wrapped upper value x", "Wrapped upper value x", "Upper value for wrapping x", "value", "pi"),
    ("Wrapped lower value x", "Wrapped lower value x", "Lower value for wrapping x", "value", "-pi"),
    ("Absolute tolerance x", "Absolute tolerance x", "Absolute tolerance for computing state x", "value", "auto"),
    ("State name x", "State name x", "Name for state x", "value", "''"),
    ("Initial condition source dx/dt", "Initial condition source dx/dt", "Source of initial condition for state dx/dt", "choice", "internal"),
    ("Initial condition dx/dt", "Initial condition dx/dt", "Initial condition of state dx/dt", "value", "0.0"),
    ("Limit dx/dt", "Limit dx/dt", "Limit values of state dx/dt", "toggle", "off"),
    ("Upper limit dx/dt", "Upper limit dx/dt", "Upper limit of state dx/dt", "value", "inf"),
    ("Lower limit dx/dt", "Lower limit dx/dt", "Lower limit of state dx/dt", "value", "-inf"),
    ("Absolute tolerance dx/dt", "Absolute tolerance dx/dt", "Absolute tolerance for computing state dx/dt", "value", "auto"),
    ("State name dx/dt", "State name dx/dt", "Name for state dx/dt", "value", "' '"),
    ("External reset", "External reset", "Reset states to their initial conditions", "choice", "none"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "Enable zero-crossing detection", "toggle", "on"),
    ("Reinitialize dx/dt when x reaches saturation", "Reinitialize dx/dt when x reaches saturation", "Reset dx/dt when x reaches saturation", "toggle", "off"),
    ("Ignore state limits and the reset for linearization", "Ignore state limits and the reset for linearization", "Ignore state limits and external reset for linearization", "toggle", "off"),
    ("Show output", "Show output", "Output ports to display", "choice", "both"),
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
    # Initial condition source x：选择量，按文档取值分支
    _v = _get(values, "Initial condition source x")
    if _v is None:
        parts.append("Source of initial condition for state x = internal")
    elif _same(_v, "internal"):
        parts.append("Source of initial condition for state x = internal")
    elif _same(_v, "external"):
        parts.append("Source of initial condition for state x = external")
    else:
        parts.append("Source of initial condition for state x = " + _one(_v))
    # Initial condition x：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial condition x")
    if _v in (None, ''):
        parts.append("Initial condition of state x = 0.0")
    else:
        parts.append("Initial condition of state x = " + _one(_v))
    # Limit x：开关量，if/else 分支
    _v = _get(values, "Limit x")
    if _v is None:
        parts.append("Limit values of state x = off")
    elif _on(_v):
        parts.append("Limit values of state x = on")
    else:
        parts.append("Limit values of state x = off")
    # Upper limit x：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper limit x")
    if _v in (None, ''):
        parts.append("Upper limit of state x = 1")
    else:
        parts.append("Upper limit of state x = " + _one(_v))
    # Lower limit x：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower limit x")
    if _v in (None, ''):
        parts.append("Lower limit of state x = 0")
    else:
        parts.append("Lower limit of state x = " + _one(_v))
    # Wrap x：开关量，if/else 分支
    _v = _get(values, "Wrap x")
    if _v is None:
        parts.append("Enable wrapping of x = off")
    elif _on(_v):
        parts.append("Enable wrapping of x = on")
    else:
        parts.append("Enable wrapping of x = off")
    # Wrapped upper value x：要填值或数据，取实例值或占位符
    _v = _get(values, "Wrapped upper value x")
    if _v in (None, ''):
        parts.append("Upper value for wrapping x = pi")
    else:
        parts.append("Upper value for wrapping x = " + _one(_v))
    # Wrapped lower value x：要填值或数据，取实例值或占位符
    _v = _get(values, "Wrapped lower value x")
    if _v in (None, ''):
        parts.append("Lower value for wrapping x = -pi")
    else:
        parts.append("Lower value for wrapping x = " + _one(_v))
    # Absolute tolerance x：要填值或数据，取实例值或占位符
    _v = _get(values, "Absolute tolerance x")
    if _v in (None, ''):
        parts.append("Absolute tolerance for computing state x = auto")
    else:
        parts.append("Absolute tolerance for computing state x = " + _one(_v))
    # State name x：要填值或数据，取实例值或占位符
    _v = _get(values, "State name x")
    if _v in (None, ''):
        parts.append("Name for state x = ''")
    else:
        parts.append("Name for state x = " + _one(_v))
    # Initial condition source dx/dt：选择量，按文档取值分支
    _v = _get(values, "Initial condition source dx/dt")
    if _v is None:
        parts.append("Source of initial condition for state dx/dt = internal")
    elif _same(_v, "internal"):
        parts.append("Source of initial condition for state dx/dt = internal")
    elif _same(_v, "external"):
        parts.append("Source of initial condition for state dx/dt = external")
    else:
        parts.append("Source of initial condition for state dx/dt = " + _one(_v))
    # Initial condition dx/dt：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial condition dx/dt")
    if _v in (None, ''):
        parts.append("Initial condition of state dx/dt = 0.0")
    else:
        parts.append("Initial condition of state dx/dt = " + _one(_v))
    # Limit dx/dt：开关量，if/else 分支
    _v = _get(values, "Limit dx/dt")
    if _v is None:
        parts.append("Limit values of state dx/dt = off")
    elif _on(_v):
        parts.append("Limit values of state dx/dt = on")
    else:
        parts.append("Limit values of state dx/dt = off")
    # Upper limit dx/dt：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper limit dx/dt")
    if _v in (None, ''):
        parts.append("Upper limit of state dx/dt = inf")
    else:
        parts.append("Upper limit of state dx/dt = " + _one(_v))
    # Lower limit dx/dt：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower limit dx/dt")
    if _v in (None, ''):
        parts.append("Lower limit of state dx/dt = -inf")
    else:
        parts.append("Lower limit of state dx/dt = " + _one(_v))
    # Absolute tolerance dx/dt：要填值或数据，取实例值或占位符
    _v = _get(values, "Absolute tolerance dx/dt")
    if _v in (None, ''):
        parts.append("Absolute tolerance for computing state dx/dt = auto")
    else:
        parts.append("Absolute tolerance for computing state dx/dt = " + _one(_v))
    # State name dx/dt：要填值或数据，取实例值或占位符
    _v = _get(values, "State name dx/dt")
    if _v in (None, ''):
        parts.append("Name for state dx/dt = ' '")
    else:
        parts.append("Name for state dx/dt = " + _one(_v))
    # External reset：选择量，按文档取值分支
    _v = _get(values, "External reset")
    if _v is None:
        parts.append("Reset states to their initial conditions = none")
    elif _same(_v, "none"):
        parts.append("Reset states to their initial conditions = none")
    elif _same(_v, "rising"):
        parts.append("Reset states to their initial conditions = rising")
    elif _same(_v, "falling"):
        parts.append("Reset states to their initial conditions = falling")
    elif _same(_v, "either"):
        parts.append("Reset states to their initial conditions = either")
    else:
        parts.append("Reset states to their initial conditions = " + _one(_v))
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("Enable zero-crossing detection = on")
    elif _on(_v):
        parts.append("Enable zero-crossing detection = on")
    else:
        parts.append("Enable zero-crossing detection = off")
    # Reinitialize dx/dt when x reaches saturation：开关量，if/else 分支
    _v = _get(values, "Reinitialize dx/dt when x reaches saturation")
    if _v is None:
        parts.append("Reset dx/dt when x reaches saturation = off")
    elif _on(_v):
        parts.append("Reset dx/dt when x reaches saturation = on")
    else:
        parts.append("Reset dx/dt when x reaches saturation = off")
    # Ignore state limits and the reset for linearization：开关量，if/else 分支
    _v = _get(values, "Ignore state limits and the reset for linearization")
    if _v is None:
        parts.append("Ignore state limits and external reset for linearization = off")
    elif _on(_v):
        parts.append("Ignore state limits and external reset for linearization = on")
    else:
        parts.append("Ignore state limits and external reset for linearization = off")
    # Show output：选择量，按文档取值分支
    _v = _get(values, "Show output")
    if _v is None:
        parts.append("Output ports to display = both")
    elif _same(_v, "both"):
        parts.append("Output ports to display = both")
    elif _same(_v, "x"):
        parts.append("Output ports to display = x")
    elif _same(_v, "dxdt"):
        parts.append("Output ports to display = dxdt")
    else:
        parts.append("Output ports to display = " + _one(_v))

