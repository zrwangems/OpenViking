# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink Design Optimization/Model Verification/Check_Step_Response_Characteristics.md
"""块描述：Checks_StepResponse（Simulink Design Optimization，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Checks_StepResponse"
TITLE = "Check Step Response Characteristics"
TOOLBOX = "Simulink Design Optimization"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink Design Optimization/Model Verification/Check_Step_Response_Characteristics.md",
    "Simulink Design Optimization/Signal Constraints/Check_Step_Response_Characteristics.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Check that model signal satisfies step response bounds during simulation"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Check that a signal satisfies the step response bounds during simulation. If the signal satisfies all bounds, the block does nothing、If the signal does not satisfy a bound, a warning message appears in the MATLAB® command window."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1 (u)", "input", "Signal to check against specified bounds scalar | vector | matrix"),
    ("Port_1 (out)", "output", "Output assertion signal 1 | 0"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Show Plot", "Show Plot", "Open plot window button", "action", None),
    ("Show plot on block open", "Show plot on block open", "Double-click block to open plot", "toggle", "off"),
    ("Response Optimization", "Response Optimization", "Open Response Optimizer button", "action", None),
    ("Include step response bound in assertion", "Include step response bound in assertion", "Check that signal satisfies step response bounds", "toggle", "on"),
    ("Step time", "Step time", "Time when step response bounds start", "value", "0"),
    ("Initial value", "Initial value", "Signal value before step", "value", "0"),
    ("Final value", "Final value", "Signal value after step", "value", "1"),
    ("Rise time", "Rise time", "Time taken to reach specified percentage of step range", "value", "5"),
    ("% Rise", "% Rise", "Percentage of step range value for rise time", "value", "80"),
    ("Settling time (seconds)", "Settling time (seconds)", "Time taken to reach settling range", "value", "7"),
    ("% Settling", "% Settling", "Settling range around final value", "value", "1"),
    ("% Overshoot", "% Overshoot", "Amount by which signal can exceed final value", "value", "10"),
    ("% Undershoot", "% Undershoot", "Amount by which signal can undershoot initial value", "value", "1"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "Evaluate model at bound edges", "toggle", "on"),
    ("Enable assertion", "Enable assertion", "Enable or disable check", "toggle", "on"),
    ("Simulation callback when assertion fails (optional)", "Simulation callback when assertion fails (optional)", "Expression to evaluate when assertion fails", "value", "''"),
    ("Stop simulation when assertion fails", "Stop simulation when assertion fails", "Halt simulation when assertion fails", "toggle", "off"),
    ("Output assertion signal", "Output assertion signal", "Create output signal", "toggle", "off"),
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
    # Show Plot：按钮型，只有帮助说明
    parts.append("Open plot window")
    # Show plot on block open：开关量，if/else 分支
    _v = _get(values, "Show plot on block open")
    if _v is None:
        parts.append("Double-click block to open plot = off")
    elif _on(_v):
        parts.append("Double-click block to open plot = on")
    else:
        parts.append("Double-click block to open plot = off")
    # Response Optimization：按钮型，只有帮助说明
    parts.append("Open Response Optimizer")
    # Include step response bound in assertion：开关量，if/else 分支
    _v = _get(values, "Include step response bound in assertion")
    if _v is None:
        parts.append("Check that signal satisfies step response bounds = on")
    elif _on(_v):
        parts.append("Check that signal satisfies step response bounds = on")
    else:
        parts.append("Check that signal satisfies step response bounds = off")
    # Step time：要填值或数据，取实例值或占位符
    _v = _get(values, "Step time")
    if _v in (None, ''):
        parts.append("Time when step response bounds start = 0")
    else:
        parts.append("Time when step response bounds start = " + _one(_v))
    # Initial value：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial value")
    if _v in (None, ''):
        parts.append("Signal value before step = 0")
    else:
        parts.append("Signal value before step = " + _one(_v))
    # Final value：要填值或数据，取实例值或占位符
    _v = _get(values, "Final value")
    if _v in (None, ''):
        parts.append("Signal value after step = 1")
    else:
        parts.append("Signal value after step = " + _one(_v))
    # Rise time：要填值或数据，取实例值或占位符
    _v = _get(values, "Rise time")
    if _v in (None, ''):
        parts.append("Time taken to reach specified percentage of step range = 5")
    else:
        parts.append("Time taken to reach specified percentage of step range = " + _one(_v))
    # % Rise：要填值或数据，取实例值或占位符
    _v = _get(values, "% Rise")
    if _v in (None, ''):
        parts.append("Percentage of step range value for rise time = 80")
    else:
        parts.append("Percentage of step range value for rise time = " + _one(_v))
    # Settling time (seconds)：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time (seconds)")
    if _v in (None, ''):
        parts.append("Time taken to reach settling range = 7")
    else:
        parts.append("Time taken to reach settling range = " + _one(_v))
    # % Settling：要填值或数据，取实例值或占位符
    _v = _get(values, "% Settling")
    if _v in (None, ''):
        parts.append("Settling range around final value = 1")
    else:
        parts.append("Settling range around final value = " + _one(_v))
    # % Overshoot：要填值或数据，取实例值或占位符
    _v = _get(values, "% Overshoot")
    if _v in (None, ''):
        parts.append("Amount by which signal can exceed final value = 10")
    else:
        parts.append("Amount by which signal can exceed final value = " + _one(_v))
    # % Undershoot：要填值或数据，取实例值或占位符
    _v = _get(values, "% Undershoot")
    if _v in (None, ''):
        parts.append("Amount by which signal can undershoot initial value = 1")
    else:
        parts.append("Amount by which signal can undershoot initial value = " + _one(_v))
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("Evaluate model at bound edges = on")
    elif _on(_v):
        parts.append("Evaluate model at bound edges = on")
    else:
        parts.append("Evaluate model at bound edges = off")
    # Enable assertion：开关量，if/else 分支
    _v = _get(values, "Enable assertion")
    if _v is None:
        parts.append("Enable or disable check = on")
    elif _on(_v):
        parts.append("Enable or disable check = on")
    else:
        parts.append("Enable or disable check = off")
    # Simulation callback when assertion fails (optional)：要填值或数据，取实例值或占位符
    _v = _get(values, "Simulation callback when assertion fails (optional)")
    if _v in (None, ''):
        parts.append("Expression to evaluate when assertion fails = ''")
    else:
        parts.append("Expression to evaluate when assertion fails = " + _one(_v))
    # Stop simulation when assertion fails：开关量，if/else 分支
    _v = _get(values, "Stop simulation when assertion fails")
    if _v is None:
        parts.append("Halt simulation when assertion fails = off")
    elif _on(_v):
        parts.append("Halt simulation when assertion fails = on")
    else:
        parts.append("Halt simulation when assertion fails = off")
    # Output assertion signal：开关量，if/else 分支
    _v = _get(values, "Output assertion signal")
    if _v is None:
        parts.append("Create output signal = off")
    elif _on(_v):
        parts.append("Create output signal = on")
    else:
        parts.append("Create output signal = off")

