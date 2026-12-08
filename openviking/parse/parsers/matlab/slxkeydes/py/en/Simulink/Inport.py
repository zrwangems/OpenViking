# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Quick Insert/Ports & Subsystems/Inport.md
"""块描述：Inport（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Inport"
TITLE = "Inport"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Quick Insert/Ports & Subsystems/Inport.md",
    "Simulink/Ports & Subsystems/In_Bus_Element.md",
    "Simulink/Signal Routing/Bus_Element_In.md",
    "Simulink/Sources/In_Bus_Element.md",
    "Simulink/Commonly Used Blocks/In1.md",
    "Simulink/Ports & Subsystems/In1.md",
    "Simulink/Sources/In1.md",
    "Simulink/Quick Insert/Ports & Subsystems/Input.md",
    "Simulink/Ports & Subsystems/Function_Element_Call.md",
    "RF Blockset/Circuit Envelope/Utilities/Inport.md",
    "HDL Coder/Ports & Subsystems/In_Bus_Element.md",
    "HDL Coder/Signal Routing/Bus_Element_In.md",
    "HDL Coder/Sources/In_Bus_Element.md",
    "HDL Coder/Commonly Used Blocks/In1.md",
    "HDL Coder/Ports & Subsystems/In1.md",
    "HDL Coder/Sources/In1.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Create input port for subsystem or external input"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Inport blocks link signals from outside a system into the system. The software assigns Inport block port numbers according to these rules: Inport blocks within a top-level system or subsystem are。 numbered sequentially, starting with 1."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "Input signal scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Port number", "Port number", "Position of port on parent block", "value", "1"),
    ("Icon display", "Icon display", "Icon display", "choice", "Port number"),
    ("Latch input by delaying outside signal", "Latch input by delaying outside signal", "Option to latch signal by delay", "toggle", "off"),
    ("Latch input for feedback signals of function-call subsystem outputs", "Latch input for feedback signals of function-call subsystem outputs", "Latch signal from changing", "toggle", "off"),
    ("Connect Inputs", "Connect Inputs", "Option to open Root Inport Mapper tool button", "action", None),
    ("Output function call", "Output function call", "Option to produce function-call event", "toggle", "off"),
    ("Minimum", "Minimum", "Minimum output value", "value", "[]"),
    ("Maximum", "Maximum", "Maximum output value", "value", "[]"),
    ("Data type", "Data type", "Output data type", "value", "Inherit: auto"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "Option to prevent fixed-point tools from overriding data types", "toggle", "off"),
    ("Output as nonvirtual bus", "Output as nonvirtual bus", "Option to specify virtuality of bus output", "toggle", "off"),
    ("Unit (e.g., m, m/s^2, N*m)", "Unit (e.g., m, m/s^2, N*m)", "Physical unit of the input signal to the block", "choice", "inherit"),
    ("Port dimensions (-1 for inherited)", "Port dimensions (-1 for inherited)", "Port dimensions", "value", "-1"),
    ("Variable-size signal", "Variable-size signal", "Option to allow or disallow variable-size signals", "choice", "Inherit"),
    ("Signal type", "Signal type", "Output signal type", "choice", "auto"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Option to specify sample time", "value", "-1"),
    ("Interpolate data", "Interpolate data", "Option to linearly interpolate output data", "toggle", "on"),
    ("Events", "Events", "Option to trigger model partition based on flow of data into port cell array of event trigger objects", "value", None),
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
    # Latch input by delaying outside signal：开关量，if/else 分支
    _v = _get(values, "Latch input by delaying outside signal")
    if _v is None:
        parts.append("Option to latch signal by delay = off")
    elif _on(_v):
        parts.append("Option to latch signal by delay = on")
    else:
        parts.append("Option to latch signal by delay = off")
    # Latch input for feedback signals of function-call subsystem outputs：开关量，if/else 分支
    _v = _get(values, "Latch input for feedback signals of function-call subsystem outputs")
    if _v is None:
        parts.append("Latch signal from changing = off")
    elif _on(_v):
        parts.append("Latch signal from changing = on")
    else:
        parts.append("Latch signal from changing = off")
    # Connect Inputs：按钮型，只有帮助说明
    parts.append("Option to open Root Inport Mapper tool")
    # Output function call：开关量，if/else 分支
    _v = _get(values, "Output function call")
    if _v is None:
        parts.append("Option to produce function-call event = off")
    elif _on(_v):
        parts.append("Option to produce function-call event = on")
    else:
        parts.append("Option to produce function-call event = off")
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
    # Output as nonvirtual bus：开关量，if/else 分支
    _v = _get(values, "Output as nonvirtual bus")
    if _v is None:
        parts.append("Option to specify virtuality of bus output = off")
    elif _on(_v):
        parts.append("Option to specify virtuality of bus output = on")
    else:
        parts.append("Option to specify virtuality of bus output = off")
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
        parts.append("Option to allow or disallow variable-size signals = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("Option to allow or disallow variable-size signals = Inherit")
    elif _same(_v, "No"):
        parts.append("Option to allow or disallow variable-size signals = No")
    elif _same(_v, "Yes"):
        parts.append("Option to allow or disallow variable-size signals = Yes")
    else:
        parts.append("Option to allow or disallow variable-size signals = " + _one(_v))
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
    # Interpolate data：开关量，if/else 分支
    _v = _get(values, "Interpolate data")
    if _v is None:
        parts.append("Option to linearly interpolate output data = on")
    elif _on(_v):
        parts.append("Option to linearly interpolate output data = on")
    else:
        parts.append("Option to linearly interpolate output data = off")
    # Events：要填值或数据，取实例值或占位符
    _v = _get(values, "Events")
    if _v not in (None, ''):
        parts.append("Option to trigger model partition based on flow of data into port cell array of event trigger objects = " + _one(_v))

