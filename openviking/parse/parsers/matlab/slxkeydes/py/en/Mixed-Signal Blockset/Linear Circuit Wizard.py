# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Mixed-Signal Blockset/Utilities/Linear_Circuit_Wizard.md
"""块描述：Linear Circuit Wizard（Mixed-Signal Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Linear Circuit Wizard"
TITLE = "Linear Circuit Wizard"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/Utilities/Linear_Circuit_Wizard.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate or modify linear circuit"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Linear Circuit Wizard block to create or modify a linear, time-invariant circuit such as a custom-design filter or a circuit with extracted parasitics."

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Circuit design name", "Circuit design name", "Name of circuit displayed on block icon", "value", "'Linear Circuit'"),
    ("Netlist file name", "Netlist file name", "Name of netlist file that defines circuit character", "value", None),
    ("Configuration name", "Configuration name", "Name of configuration file character", "value", None),
    ("Parse netlist file and start new configuration", "Parse netlist file and start new configuration", "Parse named netlist file button", "action", None),
    ("Save configuration", "Save configuration", "Save current configuration to file button", "action", None),
    ("Load configuration", "Load configuration", "Load existing configuration file button", "action", None),
    ("Attach configuration to block", "Attach configuration to block", "Attach selected configuration file to Simulink block", "toggle", "on"),
    ("Build Simulink block", "Build Simulink block", "Create Simulink block or object to model circuit defined by netlist button", "action", None),
    ("Pole/zero report", "Pole/zero report", "Add pole -zero report to base workspace", "toggle", "on"),
    ("Transfer function plot", "Transfer function plot", "Plot transfer functions", "toggle", "on"),
    ("Linear control system", "Linear control system", "Add matrices for control system differential equations to base workspace", "toggle", "on"),
    ("Analyze", "Analyze", "Analyze linear circuit to produce selected outputs button", "action", None),
    ("Output port", "Output port", "Outport port for primary output value drop-down menu created from port definitions", "value", None),
    ("Steady state output value(s)", "Steady state output value(s)", "Desired primary output value(s)", "value", "0"),
    ("Primary control variable", "Primary control variable", "Variable used to regulate output", "choice", "Duty cycle"),
    ("Duty cycle value [min,max]", "Duty cycle value [min,max]", "Minimum control duty cycle", "value", "0"),
    ("Frequency [min,max]", "Frequency [min,max]", "Minimum control frequency", "value", "0"),
    ("Phase offset(s)", "Phase offset(s)", "Phase of rising edge of control signal as fraction of control cycle", "value", "0"),
    ("Pulse Duration(s)", "Pulse Duration(s)", "Pulse duration of control signal as function of control cycle", "value", "0"),
    ("Samples per waveform", "Samples per waveform", "Number of samples in single switching cycle output wave", "value", "1024"),
    ("Analyze operating point", "Analyze operating point", "Operating point analysis of switched circuit button", "action", None),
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
    # Circuit design name：要填值或数据，取实例值或占位符
    _v = _get(values, "Circuit design name")
    if _v in (None, ''):
        parts.append("Name of circuit displayed on block icon = 'Linear Circuit'")
    else:
        parts.append("Name of circuit displayed on block icon = " + _one(_v))
    # Netlist file name：要填值或数据，取实例值或占位符
    _v = _get(values, "Netlist file name")
    if _v not in (None, ''):
        parts.append("Name of netlist file that defines circuit character = " + _one(_v))
    # Configuration name：要填值或数据，取实例值或占位符
    _v = _get(values, "Configuration name")
    if _v not in (None, ''):
        parts.append("Name of configuration file character = " + _one(_v))
    # Parse netlist file and start new configuration：按钮型，只有帮助说明
    parts.append("Parse named netlist file")
    # Save configuration：按钮型，只有帮助说明
    parts.append("Save current configuration to file")
    # Load configuration：按钮型，只有帮助说明
    parts.append("Load existing configuration file")
    # Attach configuration to block：开关量，if/else 分支
    _v = _get(values, "Attach configuration to block")
    if _v is None:
        parts.append("Attach selected configuration file to Simulink block = on")
    elif _on(_v):
        parts.append("Attach selected configuration file to Simulink block = on")
    else:
        parts.append("Attach selected configuration file to Simulink block = off")
    # Build Simulink block：按钮型，只有帮助说明
    parts.append("Create Simulink block or object to model circuit defined by netlist")
    # Pole/zero report：开关量，if/else 分支
    _v = _get(values, "Pole/zero report")
    if _v is None:
        parts.append("Add pole -zero report to base workspace = on")
    elif _on(_v):
        parts.append("Add pole -zero report to base workspace = on")
    else:
        parts.append("Add pole -zero report to base workspace = off")
    # Transfer function plot：开关量，if/else 分支
    _v = _get(values, "Transfer function plot")
    if _v is None:
        parts.append("Plot transfer functions = on")
    elif _on(_v):
        parts.append("Plot transfer functions = on")
    else:
        parts.append("Plot transfer functions = off")
    # Linear control system：开关量，if/else 分支
    _v = _get(values, "Linear control system")
    if _v is None:
        parts.append("Add matrices for control system differential equations to base workspace = on")
    elif _on(_v):
        parts.append("Add matrices for control system differential equations to base workspace = on")
    else:
        parts.append("Add matrices for control system differential equations to base workspace = off")
    # Analyze：按钮型，只有帮助说明
    parts.append("Analyze linear circuit to produce selected outputs")
    # Output port：要填值或数据，取实例值或占位符
    _v = _get(values, "Output port")
    if _v not in (None, ''):
        parts.append("Outport port for primary output value drop-down menu created from port definitions = " + _one(_v))
    # Steady state output value(s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Steady state output value(s)")
    if _v in (None, ''):
        parts.append("Desired primary output value(s) = 0")
    else:
        parts.append("Desired primary output value(s) = " + _one(_v))
    # Primary control variable：选择量，按文档取值分支
    _v = _get(values, "Primary control variable")
    if _v is None:
        parts.append("Variable used to regulate output = Duty cycle")
    elif _same(_v, "Duty cycle"):
        parts.append("Variable used to regulate output = Duty cycle")
    elif _same(_v, "Frequency"):
        parts.append("Variable used to regulate output = Frequency")
    else:
        parts.append("Variable used to regulate output = " + _one(_v))
    # Duty cycle value [min,max]：要填值或数据，取实例值或占位符
    _v = _get(values, "Duty cycle value [min,max]")
    if _v in (None, ''):
        parts.append("Minimum control duty cycle = 0")
    else:
        parts.append("Minimum control duty cycle = " + _one(_v))
    # Frequency [min,max]：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency [min,max]")
    if _v in (None, ''):
        parts.append("Minimum control frequency = 0")
    else:
        parts.append("Minimum control frequency = " + _one(_v))
    # Phase offset(s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset(s)")
    if _v in (None, ''):
        parts.append("Phase of rising edge of control signal as fraction of control cycle = 0")
    else:
        parts.append("Phase of rising edge of control signal as fraction of control cycle = " + _one(_v))
    # Pulse Duration(s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse Duration(s)")
    if _v in (None, ''):
        parts.append("Pulse duration of control signal as function of control cycle = 0")
    else:
        parts.append("Pulse duration of control signal as function of control cycle = " + _one(_v))
    # Samples per waveform：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per waveform")
    if _v in (None, ''):
        parts.append("Number of samples in single switching cycle output wave = 1024")
    else:
        parts.append("Number of samples in single switching cycle output wave = " + _one(_v))
    # Analyze operating point：按钮型，只有帮助说明
    parts.append("Operating point analysis of switched circuit")

