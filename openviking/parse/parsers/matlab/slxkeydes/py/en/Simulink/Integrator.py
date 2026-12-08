# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Commonly Used Blocks/Integrator.md
"""块描述：Integrator（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Integrator"
TITLE = "Integrator"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/Integrator.md",
    "Simulink/Continuous/Integrator.md",
    "Simulink/Continuous/Integrator_Limited.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Integrate signal"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Integrator block integrates an input signal with respect to time and provides the result as an output signal. Simulink® treats the Integrator block as a dynamic system with one state."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Signal to integrate scalar | vector | matrix"),
    ("External Reset", "input", "Signal for resetting state to initial condition scalar | vector | matrix"),
    ("x 0", "input", "Initial condition scalar | vector | matrix"),
    ("Port_1", "output", "Integrated signal scalar | vector | matrix"),
    ("Port_2", "output", "Output saturation signal scalar | vector | matrix"),
    ("Port_3", "output", "Block state scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Zero-Crossing Detection",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("External reset", "External reset", "Reset states to their initial conditions", "choice", "none"),
    ("Initial condition source", "Initial condition source", "Option to set initial condition using external signal", "choice", "internal"),
    ("Initial condition", "Initial condition", "Initial state", "value", "0"),
    ("Limit output", "Limit output", "Limit block output values to specified range off", "choice", "(default for Integrator )"),
    ("Upper saturation limit", "Upper saturation limit", "Upper limit for the integral", "value", "inf"),
    ("Lower saturation limit", "Lower saturation limit", "Lower limit for the integral", "value", "-inf"),
    ("Wrap state", "Wrap state", "Enable wrapping of states", "toggle", "off"),
    ("Wrapped state upper value", "Wrapped state upper value", "Specify upper value for wrapped state", "value", "pi"),
    ("Wrapped state lower value", "Wrapped state lower value", "Specify lower value for wrap state", "value", "-pi"),
    ("Show saturation port", "Show saturation port", "Enable saturation output port", "toggle", "off"),
    ("Show state port", "Show state port", "Enable state output port", "toggle", "off"),
    ("Absolute tolerance", "Absolute tolerance", "Absolute tolerance for block states", "value", "auto"),
    ("Ignore limit and reset when linearizing", "Ignore limit and reset when linearizing", "Option to use default reset and limit behavior for block during linearization", "toggle", "off"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "Enable zero-crossing detection", "toggle", "on"),
    ("State Name (e.g., 'position')", "State Name (e.g., 'position')", "Assign unique name to each state", "value", "' '"),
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
    elif _same(_v, "level"):
        parts.append("Reset states to their initial conditions = level")
    elif _same(_v, "level hold"):
        parts.append("Reset states to their initial conditions = level hold")
    else:
        parts.append("Reset states to their initial conditions = " + _one(_v))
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
        parts.append("Initial state = 0")
    else:
        parts.append("Initial state = " + _one(_v))
    # Limit output：选择量，按文档取值分支
    _v = _get(values, "Limit output")
    if _v is None:
        parts.append("Limit block output values to specified range off = (default for Integrator )")
    elif _same(_v, "(default for Integrator )"):
        parts.append("Limit block output values to specified range off = (default for Integrator )")
    elif _same(_v, "on (default for Integrator Limited )"):
        parts.append("Limit block output values to specified range off = on (default for Integrator Limited )")
    else:
        parts.append("Limit block output values to specified range off = " + _one(_v))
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
    # Wrap state：开关量，if/else 分支
    _v = _get(values, "Wrap state")
    if _v is None:
        parts.append("Enable wrapping of states = off")
    elif _on(_v):
        parts.append("Enable wrapping of states = on")
    else:
        parts.append("Enable wrapping of states = off")
    # Wrapped state upper value：要填值或数据，取实例值或占位符
    _v = _get(values, "Wrapped state upper value")
    if _v in (None, ''):
        parts.append("Specify upper value for wrapped state = pi")
    else:
        parts.append("Specify upper value for wrapped state = " + _one(_v))
    # Wrapped state lower value：要填值或数据，取实例值或占位符
    _v = _get(values, "Wrapped state lower value")
    if _v in (None, ''):
        parts.append("Specify lower value for wrap state = -pi")
    else:
        parts.append("Specify lower value for wrap state = " + _one(_v))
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
    # Absolute tolerance：要填值或数据，取实例值或占位符
    _v = _get(values, "Absolute tolerance")
    if _v in (None, ''):
        parts.append("Absolute tolerance for block states = auto")
    else:
        parts.append("Absolute tolerance for block states = " + _one(_v))
    # Ignore limit and reset when linearizing：开关量，if/else 分支
    _v = _get(values, "Ignore limit and reset when linearizing")
    if _v is None:
        parts.append("Option to use default reset and limit behavior for block during linearization = off")
    elif _on(_v):
        parts.append("Option to use default reset and limit behavior for block during linearization = on")
    else:
        parts.append("Option to use default reset and limit behavior for block during linearization = off")
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("Enable zero-crossing detection = on")
    elif _on(_v):
        parts.append("Enable zero-crossing detection = on")
    else:
        parts.append("Enable zero-crossing detection = off")
    # State Name (e.g., 'position')：要填值或数据，取实例值或占位符
    _v = _get(values, "State Name (e.g., 'position')")
    if _v in (None, ''):
        parts.append("Assign unique name to each state = ' '")
    else:
        parts.append("Assign unique name to each state = " + _one(_v))

