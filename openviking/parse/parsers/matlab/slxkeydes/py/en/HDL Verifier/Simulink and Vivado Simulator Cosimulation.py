# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/HDL Verifier/For Use with AMD Vivado Simulator/HDL_Cosimulation.md
"""块描述：Simulink and Vivado Simulator Cosimulation（HDL Verifier，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulink and Vivado Simulator Cosimulation"
TITLE = "HDL Cosimulation"
TOOLBOX = "HDL Verifier"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "HDL Verifier/For Use with AMD Vivado Simulator/HDL_Cosimulation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Cosimulate HDL design by connecting Simulink with HDL simulator"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The HDL Cosimulation block cosimulates a hardware component by applying input signals to and reading output signals from an HDL model under simulation in the HDL simulator. Configure and generate this block using the Cosimulation Wizard."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("HDL_input_port_name", "input", "Signal passed from Simulink to HDL simulator scalar | vector"),
    ("HDL_output_port_name", "output", "Signal passed from HDL simulator to Simulink scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Block Info", "Block Info", "Block information for Vivado cosimulation Read-only: block generation settings", "value", None),
    ("Enable direct feedthrough", "Enable direct feedthrough", "Work around algebraic loop warnings", "choice", "true"),
    ("Full HDL Name", "Full HDL Name", "Signal path name string", "value", None),
    ("I/O Mode", "I/O Mode", "Port direction", "choice", "Input"),
    ("HDL Type", "HDL Type", "Type of HDL port signal", "value", "Read-only: Logic"),
    ("HDL Dims", "HDL Dims", "Dimension of HDL port signal", "value", None),
    ("Sample Time", "Sample Time", "Time between reading samples on an output port", "value", "1"),
    ("Data Type", "Data Type", "Simulink Data type for output signal", "choice", "Inherit"),
    ("Sign", "Sign", "Sign component of output data type", "choice", "Unsigned"),
    ("Fraction Length", "Fraction Length", "Number of fractional bits in output data type integer", "value", None),
    ("Simulink Word Length", "Simulink Word Length", "Bit width of", "value", None),
    ("HDL Word Length", "HDL Word Length", "Bit width of HDL port Read-only: integer", "value", None),
    ("Time to run HDL simulator before cosimulation starts", "Time to run HDL simulator before cosimulation starts", "time required for", "value", "HDL simulation before cosimulation starts 0"),
    ("Active Clock Edge", "Active Clock Edge", "HDL clock edge used to sample signals", "choice", "Rising"),
    ("Waveform Type", "Waveform Type", "Generate waveforms to drive clocks, resets, or enables to HDL design", "choice", "Rising"),
    ("Period/Duration", "Period/Duration", "Clock period", "value", "2"),
    ("Automatically determine timescale at start of simulation", "Automatically determine timescale at start of simulation", "When to calculate automatic timescale", "choice", "true"),
    ("1 second in Simulink corresponds to （） in the HDL simulator", "1 second in Simulink corresponds to （） in the HDL simulator", "Timing relationship between Simulink and HDL simulator integer and time units", "value", None),
    ("Connection mode", "Connection mode", "Connection between Simulink and HDL simulator Full", "choice", "Simulation"),
    ("HDL simulator is running on this computer", "HDL simulator is running on this computer", "Same host for HDL simulator and Simulink", "choice", "true"),
    ("Connection method", "Connection method", "Connection between HDL simulator and Simulink", "choice", "Socket"),
    ("Host name", "Host name", "HDL simulator host machine string", "value", None),
    ("Port number or service", "Port number or service", "Socket port number string", "value", None),
    ("Show connection info on icon", "Show connection info on icon", "Add connection parameters on block icon", "choice", "true"),
    ("Pre-simulation Tcl commands", "Pre-simulation Tcl commands", "Commands to run in HDL simulator before cosimulation string", "value", None),
    ("Post-simulation Tcl commands", "Post-simulation Tcl commands", "Commands to run in HDL simulator after cosimulation string", "value", None),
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
    # Block Info：要填值或数据，取实例值或占位符
    _v = _get(values, "Block Info")
    if _v not in (None, ''):
        parts.append("Block information for Vivado cosimulation Read-only: block generation settings = " + _one(_v))
    # Enable direct feedthrough：选择量，按文档取值分支
    _v = _get(values, "Enable direct feedthrough")
    if _v is None:
        parts.append("Work around algebraic loop warnings = true")
    elif _same(_v, "true"):
        parts.append("Work around algebraic loop warnings = true")
    elif _same(_v, "false"):
        parts.append("Work around algebraic loop warnings = false")
    else:
        parts.append("Work around algebraic loop warnings = " + _one(_v))
    # Full HDL Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Full HDL Name")
    if _v not in (None, ''):
        parts.append("Signal path name string = " + _one(_v))
    # I/O Mode：选择量，按文档取值分支
    _v = _get(values, "I/O Mode")
    if _v is None:
        parts.append("Port direction = Input")
    elif _same(_v, "Input"):
        parts.append("Port direction = Input")
    elif _same(_v, "Output"):
        parts.append("Port direction = Output")
    else:
        parts.append("Port direction = " + _one(_v))
    # HDL Type：要填值或数据，取实例值或占位符
    _v = _get(values, "HDL Type")
    if _v in (None, ''):
        parts.append("Type of HDL port signal = Read-only: Logic")
    else:
        parts.append("Type of HDL port signal = " + _one(_v))
    # HDL Dims：要填值或数据，取实例值或占位符
    _v = _get(values, "HDL Dims")
    if _v not in (None, ''):
        parts.append("Dimension of HDL port signal = " + _one(_v))
    # Sample Time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample Time")
    if _v in (None, ''):
        parts.append("Time between reading samples on an output port = 1")
    else:
        parts.append("Time between reading samples on an output port = " + _one(_v))
    # Data Type：选择量，按文档取值分支
    _v = _get(values, "Data Type")
    if _v is None:
        parts.append("Simulink Data type for output signal = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("Simulink Data type for output signal = Inherit")
    elif _same(_v, "Fixedpoint"):
        parts.append("Simulink Data type for output signal = Fixedpoint")
    elif _same(_v, "Double"):
        parts.append("Simulink Data type for output signal = Double")
    elif _same(_v, "Single"):
        parts.append("Simulink Data type for output signal = Single")
    elif _same(_v, "Half"):
        parts.append("Simulink Data type for output signal = Half")
    else:
        parts.append("Simulink Data type for output signal = " + _one(_v))
    # Sign：选择量，按文档取值分支
    _v = _get(values, "Sign")
    if _v is None:
        parts.append("Sign component of output data type = Unsigned")
    elif _same(_v, "Unsigned"):
        parts.append("Sign component of output data type = Unsigned")
    elif _same(_v, "Signed"):
        parts.append("Sign component of output data type = Signed")
    else:
        parts.append("Sign component of output data type = " + _one(_v))
    # Fraction Length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction Length")
    if _v not in (None, ''):
        parts.append("Number of fractional bits in output data type integer = " + _one(_v))
    # Simulink Word Length：要填值或数据，取实例值或占位符
    _v = _get(values, "Simulink Word Length")
    if _v not in (None, ''):
        parts.append("Bit width of = " + _one(_v))
    # HDL Word Length：要填值或数据，取实例值或占位符
    _v = _get(values, "HDL Word Length")
    if _v not in (None, ''):
        parts.append("Bit width of HDL port Read-only: integer = " + _one(_v))
    # Time to run HDL simulator before cosimulation starts：要填值或数据，取实例值或占位符
    _v = _get(values, "Time to run HDL simulator before cosimulation starts")
    if _v in (None, ''):
        parts.append("time required for = HDL simulation before cosimulation starts 0")
    else:
        parts.append("time required for = " + _one(_v))
    # Active Clock Edge：选择量，按文档取值分支
    _v = _get(values, "Active Clock Edge")
    if _v is None:
        parts.append("HDL clock edge used to sample signals = Rising")
    elif _same(_v, "Rising"):
        parts.append("HDL clock edge used to sample signals = Rising")
    elif _same(_v, "Falling"):
        parts.append("HDL clock edge used to sample signals = Falling")
    else:
        parts.append("HDL clock edge used to sample signals = " + _one(_v))
    # Waveform Type：选择量，按文档取值分支
    _v = _get(values, "Waveform Type")
    if _v is None:
        parts.append("Generate waveforms to drive clocks, resets, or enables to HDL design = Rising")
    elif _same(_v, "Rising"):
        parts.append("Generate waveforms to drive clocks, resets, or enables to HDL design = Rising")
    elif _same(_v, "Falling"):
        parts.append("Generate waveforms to drive clocks, resets, or enables to HDL design = Falling")
    elif _same(_v, "Step 1 to 0"):
        parts.append("Generate waveforms to drive clocks, resets, or enables to HDL design = Step 1 to 0")
    elif _same(_v, "Step 0 to 1"):
        parts.append("Generate waveforms to drive clocks, resets, or enables to HDL design = Step 0 to 1")
    else:
        parts.append("Generate waveforms to drive clocks, resets, or enables to HDL design = " + _one(_v))
    # Period/Duration：要填值或数据，取实例值或占位符
    _v = _get(values, "Period/Duration")
    if _v in (None, ''):
        parts.append("Clock period = 2")
    else:
        parts.append("Clock period = " + _one(_v))
    # Automatically determine timescale at start of simulation：选择量，按文档取值分支
    _v = _get(values, "Automatically determine timescale at start of simulation")
    if _v is None:
        parts.append("When to calculate automatic timescale = true")
    elif _same(_v, "true"):
        parts.append("When to calculate automatic timescale = true")
    elif _same(_v, "false"):
        parts.append("When to calculate automatic timescale = false")
    else:
        parts.append("When to calculate automatic timescale = " + _one(_v))
    # 1 second in Simulink corresponds to （） in the HDL simulator：要填值或数据，取实例值或占位符
    _v = _get(values, "1 second in Simulink corresponds to （） in the HDL simulator")
    if _v not in (None, ''):
        parts.append("Timing relationship between Simulink and HDL simulator integer and time units = " + _one(_v))
    # Connection mode：选择量，按文档取值分支
    _v = _get(values, "Connection mode")
    if _v is None:
        parts.append("Connection between Simulink and HDL simulator Full = Simulation")
    elif _same(_v, "Simulation"):
        parts.append("Connection between Simulink and HDL simulator Full = Simulation")
    elif _same(_v, "Confirm Interface Only"):
        parts.append("Connection between Simulink and HDL simulator Full = Confirm Interface Only")
    elif _same(_v, "No Connection"):
        parts.append("Connection between Simulink and HDL simulator Full = No Connection")
    else:
        parts.append("Connection between Simulink and HDL simulator Full = " + _one(_v))
    # HDL simulator is running on this computer：选择量，按文档取值分支
    _v = _get(values, "HDL simulator is running on this computer")
    if _v is None:
        parts.append("Same host for HDL simulator and Simulink = true")
    elif _same(_v, "true"):
        parts.append("Same host for HDL simulator and Simulink = true")
    elif _same(_v, "false"):
        parts.append("Same host for HDL simulator and Simulink = false")
    else:
        parts.append("Same host for HDL simulator and Simulink = " + _one(_v))
    # Connection method：选择量，按文档取值分支
    _v = _get(values, "Connection method")
    if _v is None:
        parts.append("Connection between HDL simulator and Simulink = Socket")
    elif _same(_v, "Socket"):
        parts.append("Connection between HDL simulator and Simulink = Socket")
    elif _same(_v, "Shared memory"):
        parts.append("Connection between HDL simulator and Simulink = Shared memory")
    else:
        parts.append("Connection between HDL simulator and Simulink = " + _one(_v))
    # Host name：要填值或数据，取实例值或占位符
    _v = _get(values, "Host name")
    if _v not in (None, ''):
        parts.append("HDL simulator host machine string = " + _one(_v))
    # Port number or service：要填值或数据，取实例值或占位符
    _v = _get(values, "Port number or service")
    if _v not in (None, ''):
        parts.append("Socket port number string = " + _one(_v))
    # Show connection info on icon：选择量，按文档取值分支
    _v = _get(values, "Show connection info on icon")
    if _v is None:
        parts.append("Add connection parameters on block icon = true")
    elif _same(_v, "true"):
        parts.append("Add connection parameters on block icon = true")
    elif _same(_v, "false"):
        parts.append("Add connection parameters on block icon = false")
    else:
        parts.append("Add connection parameters on block icon = " + _one(_v))
    # Pre-simulation Tcl commands：要填值或数据，取实例值或占位符
    _v = _get(values, "Pre-simulation Tcl commands")
    if _v not in (None, ''):
        parts.append("Commands to run in HDL simulator before cosimulation string = " + _one(_v))
    # Post-simulation Tcl commands：要填值或数据，取实例值或占位符
    _v = _get(values, "Post-simulation Tcl commands")
    if _v not in (None, ''):
        parts.append("Commands to run in HDL simulator after cosimulation string = " + _one(_v))

