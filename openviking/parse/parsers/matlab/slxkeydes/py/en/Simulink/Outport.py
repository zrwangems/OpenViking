# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Quick Insert/Ports & Subsystems/Outport.md
"""块描述：Outport（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Outport"
TITLE = "Outport"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Quick Insert/Ports & Subsystems/Outport.md",
    "Simulink/Commonly Used Blocks/Out1.md",
    "Simulink/Ports & Subsystems/Out1.md",
    "Simulink/Sinks/Out1.md",
    "Simulink/Quick Insert/Ports & Subsystems/Output.md",
    "Simulink/Ports & Subsystems/Out_Bus_Element.md",
    "Simulink/Signal Routing/Bus_Element_Out.md",
    "Simulink/Sinks/Out_Bus_Element.md",
    "Simulink/Ports & Subsystems/Function_Element.md",
    "RF Blockset/Circuit Envelope/Utilities/Outport.md",
    "HDL Coder/Commonly Used Blocks/Out1.md",
    "HDL Coder/Ports & Subsystems/Out1.md",
    "HDL Coder/Sinks/Out1.md",
    "HDL Coder/Ports & Subsystems/Out_Bus_Element.md",
    "HDL Coder/Signal Routing/Bus_Element_Out.md",
    "HDL Coder/Sinks/Out_Bus_Element.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Create output port for subsystem or external output"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Outport blocks link signals from a system to a destination outside of the system. They can connect signals flowing from a subsystem to other parts of the model. They can also supply external outputs at the top level of a model hierarchy."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Outport signal scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Port number", "Port number", "Position of port on parent block", "value", "1"),
    ("Signal name", "Signal name", "Signal name", "value", "' '"),
    ("Icon display", "Icon display", "Icon display", "choice", "Port number"),
    ("Specify output when source is unconnected", "Specify output when source is unconnected", "Specify unconnected output value", "toggle", "off"),
    ("Constant value", "Constant value", "Output value when the block is not connected", "value", "0"),
    ("Interpret vector parameters as 1-D", "Interpret vector parameters as 1-D", "Treat vectors as 1-D", "toggle", "on"),
    ("Ensure outport is virtual", "Ensure outport is virtual", "Ensure that outport is virtual", "toggle", "off"),
    ("Output when disabled", "Output when disabled", "Output when disabled", "choice", "held"),
    ("Initial output", "Initial output", "Initial output for conditionally executed subsystems", "value", "[]"),
    ("Minimum", "Minimum", "Minimum output value", "value", "[]"),
    ("Maximum", "Maximum", "Maximum output value", "value", "[]"),
    ("Data type", "Data type", "Output data type", "value", "Inherit: auto"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "Option to prevent fixed-point tools from overriding data types", "toggle", "off"),
    ("Output as nonvirtual bus in parent model", "Output as nonvirtual bus in parent model", "Output as nonvirtual bus in parent model", "toggle", "off"),
    ("Unit (e.g., m, m/s^2, N*m)", "Unit (e.g., m, m/s^2, N*m)", "Physical unit of the input signal to the block", "choice", "inherit"),
    ("Port dimensions (-1 for inherited)", "Port dimensions (-1 for inherited)", "Port dimensions", "value", "-1"),
    ("Variable-size signal", "Variable-size signal", "Allow variable-size signals", "choice", "Inherit"),
    ("Signal type", "Signal type", "Output signal type", "choice", "auto"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Option to specify sample time", "value", "-1"),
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
    # Port number：要填值或数据，取实例值或占位符
    _v = _get(values, "Port number")
    if _v in (None, ''):
        parts.append("Position of port on parent block = 1")
    else:
        parts.append("Position of port on parent block = " + _one(_v))
    # Signal name：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal name")
    if _v in (None, ''):
        parts.append("Signal name = ' '")
    else:
        parts.append("Signal name = " + _one(_v))
    # Icon display：选择量，按文档取值分支
    _v = _get(values, "Icon display")
    if _v is None:
        parts.append("Icon display = Port number")
    elif _same(_v, "Port number"):
        parts.append("Icon display = Port number")
    elif _same(_v, "Signal name"):
        parts.append("Icon display = Signal name")
    elif _same(_v, "Port number and signal name"):
        parts.append("Icon display = Port number and signal name")
    else:
        parts.append("Icon display = " + _one(_v))
    # Specify output when source is unconnected：开关量，if/else 分支
    _v = _get(values, "Specify output when source is unconnected")
    if _v is None:
        parts.append("Specify unconnected output value = off")
    elif _on(_v):
        parts.append("Specify unconnected output value = on")
    else:
        parts.append("Specify unconnected output value = off")
    # Constant value：要填值或数据，取实例值或占位符
    _v = _get(values, "Constant value")
    if _v in (None, ''):
        parts.append("Output value when the block is not connected = 0")
    else:
        parts.append("Output value when the block is not connected = " + _one(_v))
    # Interpret vector parameters as 1-D：开关量，if/else 分支
    _v = _get(values, "Interpret vector parameters as 1-D")
    if _v is None:
        parts.append("Treat vectors as 1-D = on")
    elif _on(_v):
        parts.append("Treat vectors as 1-D = on")
    else:
        parts.append("Treat vectors as 1-D = off")
    # Ensure outport is virtual：开关量，if/else 分支
    _v = _get(values, "Ensure outport is virtual")
    if _v is None:
        parts.append("Ensure that outport is virtual = off")
    elif _on(_v):
        parts.append("Ensure that outport is virtual = on")
    else:
        parts.append("Ensure that outport is virtual = off")
    # Output when disabled：选择量，按文档取值分支
    _v = _get(values, "Output when disabled")
    if _v is None:
        parts.append("Output when disabled = held")
    elif _same(_v, "held"):
        parts.append("Output when disabled = held")
    elif _same(_v, "reset"):
        parts.append("Output when disabled = reset")
    else:
        parts.append("Output when disabled = " + _one(_v))
    # Initial output：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial output")
    if _v in (None, ''):
        parts.append("Initial output for conditionally executed subsystems = []")
    else:
        parts.append("Initial output for conditionally executed subsystems = " + _one(_v))
    # Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("Minimum output value = []")
    else:
        parts.append("Minimum output value = " + _one(_v))
    # Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("Maximum output value = []")
    else:
        parts.append("Maximum output value = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("Output data type = Inherit: auto")
    else:
        parts.append("Output data type = " + _one(_v))
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("Option to prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Option to prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Option to prevent fixed-point tools from overriding data types = off")
    # Output as nonvirtual bus in parent model：开关量，if/else 分支
    _v = _get(values, "Output as nonvirtual bus in parent model")
    if _v is None:
        parts.append("Output as nonvirtual bus in parent model = off")
    elif _on(_v):
        parts.append("Output as nonvirtual bus in parent model = on")
    else:
        parts.append("Output as nonvirtual bus in parent model = off")
    # Unit (e.g., m, m/s^2, N*m)：选择量，按文档取值分支
    _v = _get(values, "Unit (e.g., m, m/s^2, N*m)")
    if _v is None:
        parts.append("Physical unit of the input signal to the block = inherit")
    elif _same(_v, "inherit"):
        parts.append("Physical unit of the input signal to the block = inherit")
    else:
        parts.append("Physical unit of the input signal to the block = " + _one(_v))
    # Port dimensions (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Port dimensions (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Port dimensions = -1")
    else:
        parts.append("Port dimensions = " + _one(_v))
    # Variable-size signal：选择量，按文档取值分支
    _v = _get(values, "Variable-size signal")
    if _v is None:
        parts.append("Allow variable-size signals = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("Allow variable-size signals = Inherit")
    elif _same(_v, "No"):
        parts.append("Allow variable-size signals = No")
    elif _same(_v, "Yes"):
        parts.append("Allow variable-size signals = Yes")
    else:
        parts.append("Allow variable-size signals = " + _one(_v))
    # Signal type：选择量，按文档取值分支
    _v = _get(values, "Signal type")
    if _v is None:
        parts.append("Output signal type = auto")
    elif _same(_v, "auto"):
        parts.append("Output signal type = auto")
    elif _same(_v, "real"):
        parts.append("Output signal type = real")
    elif _same(_v, "complex"):
        parts.append("Output signal type = complex")
    else:
        parts.append("Output signal type = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Option to specify sample time = -1")
    else:
        parts.append("Option to specify sample time = " + _one(_v))

