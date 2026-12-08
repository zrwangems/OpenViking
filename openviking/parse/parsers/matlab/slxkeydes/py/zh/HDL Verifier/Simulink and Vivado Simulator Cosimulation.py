# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/HDL Verifier/For Use with AMD Vivado Simulator/HDL_Cosimulation.md
"""块描述：Simulink and Vivado Simulator Cosimulation（HDL Verifier，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulink and Vivado Simulator Cosimulation"
TITLE = "HDL Cosimulation"
TOOLBOX = "HDL Verifier"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "HDL Verifier/For Use with AMD Vivado Simulator/HDL_Cosimulation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过将 Simulink 与 HDL 仿真器连接来联合仿真 HDL 设计"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "HDL Cosimulation 模块通过向 HDL 仿真器中正在仿真的 HDL 模型施加输入信号并从中读取输出信号，来联合仿真硬件组件。使用 Cosimulation Wizard 配置并生成此模块。 使用 Vivado® 仿真器进行联合仿真时，必须先使用 Cosimulation Wizard 生成此模块、使用 VCS®、ModelSim™ 或 Xcelium™ 进行联合仿真时，可以选择绕过该向导并直接配置模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("HDL_input_port_name", "input", "从 Simulink 传递到 HDL 仿真器的信号 scalar | vector"),
    ("HDL_output_port_name", "output", "从 HDL 仿真器传递到 Simulink 的信号 scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Block Info", "Block Info", "Vivado 联合仿真的模块信息 Read-only: block generation settings", "value", None),
    ("Enable direct feedthrough", "Enable direct feedthrough", "规避代数环警告", "choice", "true"),
    ("Full HDL Name", "Full HDL Name", "信号路径名称 string", "value", None),
    ("I/O Mode", "I/O Mode", "端口方向", "choice", "Input"),
    ("HDL Type", "HDL Type", "HDL 端口信号的类型", "value", "Read-only: Logic"),
    ("HDL Dims", "HDL Dims", "HDL 端口信号的维度", "value", None),
    ("Sample Time", "Sample Time", "输出端口上读取样本之间的时间", "value", "1"),
    ("Data Type", "Data Type", "输出信号的 Simulink 数据类型", "choice", "Inherit"),
    ("Sign", "Sign", "输出数据类型的符号分量", "choice", "Unsigned"),
    ("Fraction Length", "Fraction Length", "输出数据类型中的小数位数 integer", "value", None),
    ("Simulink Word Length", "Simulink Word Length", "Simulink 端口的位宽 integer", "value", None),
    ("HDL Word Length", "HDL Word Length", "HDL 端口的位宽 Read-only: integer", "value", None),
    ("Time to run HDL simulator before cosimulation starts", "Time to run HDL simulator before cosimulation starts", "协同仿真开始前", "value", "HDL simulation before cosimulation starts 0"),
    ("Active Clock Edge", "Active Clock Edge", "用于采样信号的 HDL 时钟边沿", "choice", "Rising"),
    ("Waveform Type", "Waveform Type", "生成用于驱动 HDL 设计的时钟、复位或使能信号的波形", "choice", "Rising"),
    ("Period/Duration", "Period/Duration", "时钟周期", "value", "2"),
    ("Automatically determine timescale at start of simulation", "Automatically determine timescale at start of simulation", "自动时间尺度的计算时机", "choice", "true"),
    ("1 second in Simulink corresponds to （） in the HDL simulator", "1 second in Simulink corresponds to （） in the HDL simulator", "Simulink 与 HDL 仿真器之间的时序关系 integer and time units", "value", None),
    ("Connection mode", "Connection mode", "Simulink 与 HDL 仿真器之间的连接 Full", "choice", "Simulation"),
    ("HDL simulator is running on this computer", "HDL simulator is running on this computer", "HDL 仿真器与 Simulink 位于同一主机", "choice", "true"),
    ("Connection method", "Connection method", "HDL 仿真器与 Simulink 之间的连接", "choice", "Socket"),
    ("Host name", "Host name", "HDL 仿真器主机 string", "value", None),
    ("Port number or service", "Port number or service", "套接字端口号 string", "value", None),
    ("Show connection info on icon", "Show connection info on icon", "在模块图标上添加连接参数", "choice", "true"),
    ("Pre-simulation Tcl commands", "Pre-simulation Tcl commands", "协同仿真前在 HDL 仿真器中运行的命令 string", "value", None),
    ("Post-simulation Tcl commands", "Post-simulation Tcl commands", "协同仿真后在 HDL 仿真器中运行的命令 string", "value", None),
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
        parts.append("Vivado 联合仿真的模块信息 Read-only: block generation settings = " + _one(_v))
    # Enable direct feedthrough：选择量，按文档取值分支
    _v = _get(values, "Enable direct feedthrough")
    if _v is None:
        parts.append("规避代数环警告 = true")
    elif _same(_v, "true"):
        parts.append("规避代数环警告 = true")
    elif _same(_v, "false"):
        parts.append("规避代数环警告 = false")
    else:
        parts.append("规避代数环警告 = " + _one(_v))
    # Full HDL Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Full HDL Name")
    if _v not in (None, ''):
        parts.append("信号路径名称 string = " + _one(_v))
    # I/O Mode：选择量，按文档取值分支
    _v = _get(values, "I/O Mode")
    if _v is None:
        parts.append("端口方向 = Input")
    elif _same(_v, "Input"):
        parts.append("端口方向 = Input")
    elif _same(_v, "Output"):
        parts.append("端口方向 = Output")
    else:
        parts.append("端口方向 = " + _one(_v))
    # HDL Type：要填值或数据，取实例值或占位符
    _v = _get(values, "HDL Type")
    if _v in (None, ''):
        parts.append("HDL 端口信号的类型 = Read-only: Logic")
    else:
        parts.append("HDL 端口信号的类型 = " + _one(_v))
    # HDL Dims：要填值或数据，取实例值或占位符
    _v = _get(values, "HDL Dims")
    if _v not in (None, ''):
        parts.append("HDL 端口信号的维度 = " + _one(_v))
    # Sample Time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample Time")
    if _v in (None, ''):
        parts.append("输出端口上读取样本之间的时间 = 1")
    else:
        parts.append("输出端口上读取样本之间的时间 = " + _one(_v))
    # Data Type：选择量，按文档取值分支
    _v = _get(values, "Data Type")
    if _v is None:
        parts.append("输出信号的 Simulink 数据类型 = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("输出信号的 Simulink 数据类型 = Inherit")
    elif _same(_v, "Fixedpoint"):
        parts.append("输出信号的 Simulink 数据类型 = Fixedpoint")
    elif _same(_v, "Double"):
        parts.append("输出信号的 Simulink 数据类型 = Double")
    elif _same(_v, "Single"):
        parts.append("输出信号的 Simulink 数据类型 = Single")
    elif _same(_v, "Half"):
        parts.append("输出信号的 Simulink 数据类型 = Half")
    else:
        parts.append("输出信号的 Simulink 数据类型 = " + _one(_v))
    # Sign：选择量，按文档取值分支
    _v = _get(values, "Sign")
    if _v is None:
        parts.append("输出数据类型的符号分量 = Unsigned")
    elif _same(_v, "Unsigned"):
        parts.append("输出数据类型的符号分量 = Unsigned")
    elif _same(_v, "Signed"):
        parts.append("输出数据类型的符号分量 = Signed")
    else:
        parts.append("输出数据类型的符号分量 = " + _one(_v))
    # Fraction Length：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction Length")
    if _v not in (None, ''):
        parts.append("输出数据类型中的小数位数 integer = " + _one(_v))
    # Simulink Word Length：要填值或数据，取实例值或占位符
    _v = _get(values, "Simulink Word Length")
    if _v not in (None, ''):
        parts.append("Simulink 端口的位宽 integer = " + _one(_v))
    # HDL Word Length：要填值或数据，取实例值或占位符
    _v = _get(values, "HDL Word Length")
    if _v not in (None, ''):
        parts.append("HDL 端口的位宽 Read-only: integer = " + _one(_v))
    # Time to run HDL simulator before cosimulation starts：要填值或数据，取实例值或占位符
    _v = _get(values, "Time to run HDL simulator before cosimulation starts")
    if _v in (None, ''):
        parts.append("协同仿真开始前 = HDL 仿真所需的运行时间 0")
    else:
        parts.append("协同仿真开始前 = " + _one(_v))
    # Active Clock Edge：选择量，按文档取值分支
    _v = _get(values, "Active Clock Edge")
    if _v is None:
        parts.append("用于采样信号的 HDL 时钟边沿 = Rising")
    elif _same(_v, "Rising"):
        parts.append("用于采样信号的 HDL 时钟边沿 = Rising")
    elif _same(_v, "Falling"):
        parts.append("用于采样信号的 HDL 时钟边沿 = Falling")
    else:
        parts.append("用于采样信号的 HDL 时钟边沿 = " + _one(_v))
    # Waveform Type：选择量，按文档取值分支
    _v = _get(values, "Waveform Type")
    if _v is None:
        parts.append("生成用于驱动 HDL 设计的时钟、复位或使能信号的波形 = Rising")
    elif _same(_v, "Rising"):
        parts.append("生成用于驱动 HDL 设计的时钟、复位或使能信号的波形 = Rising")
    elif _same(_v, "Falling"):
        parts.append("生成用于驱动 HDL 设计的时钟、复位或使能信号的波形 = Falling")
    elif _same(_v, "Step 1 to 0"):
        parts.append("生成用于驱动 HDL 设计的时钟、复位或使能信号的波形 = Step 1 to 0")
    elif _same(_v, "Step 0 to 1"):
        parts.append("生成用于驱动 HDL 设计的时钟、复位或使能信号的波形 = Step 0 to 1")
    else:
        parts.append("生成用于驱动 HDL 设计的时钟、复位或使能信号的波形 = " + _one(_v))
    # Period/Duration：要填值或数据，取实例值或占位符
    _v = _get(values, "Period/Duration")
    if _v in (None, ''):
        parts.append("时钟周期 = 2")
    else:
        parts.append("时钟周期 = " + _one(_v))
    # Automatically determine timescale at start of simulation：选择量，按文档取值分支
    _v = _get(values, "Automatically determine timescale at start of simulation")
    if _v is None:
        parts.append("自动时间尺度的计算时机 = true")
    elif _same(_v, "true"):
        parts.append("自动时间尺度的计算时机 = true")
    elif _same(_v, "false"):
        parts.append("自动时间尺度的计算时机 = false")
    else:
        parts.append("自动时间尺度的计算时机 = " + _one(_v))
    # 1 second in Simulink corresponds to （） in the HDL simulator：要填值或数据，取实例值或占位符
    _v = _get(values, "1 second in Simulink corresponds to （） in the HDL simulator")
    if _v not in (None, ''):
        parts.append("Simulink 与 HDL 仿真器之间的时序关系 integer and time units = " + _one(_v))
    # Connection mode：选择量，按文档取值分支
    _v = _get(values, "Connection mode")
    if _v is None:
        parts.append("Simulink 与 HDL 仿真器之间的连接 Full = Simulation")
    elif _same(_v, "Simulation"):
        parts.append("Simulink 与 HDL 仿真器之间的连接 Full = Simulation")
    elif _same(_v, "Confirm Interface Only"):
        parts.append("Simulink 与 HDL 仿真器之间的连接 Full = Confirm Interface Only")
    elif _same(_v, "No Connection"):
        parts.append("Simulink 与 HDL 仿真器之间的连接 Full = No Connection")
    else:
        parts.append("Simulink 与 HDL 仿真器之间的连接 Full = " + _one(_v))
    # HDL simulator is running on this computer：选择量，按文档取值分支
    _v = _get(values, "HDL simulator is running on this computer")
    if _v is None:
        parts.append("HDL 仿真器与 Simulink 位于同一主机 = true")
    elif _same(_v, "true"):
        parts.append("HDL 仿真器与 Simulink 位于同一主机 = true")
    elif _same(_v, "false"):
        parts.append("HDL 仿真器与 Simulink 位于同一主机 = false")
    else:
        parts.append("HDL 仿真器与 Simulink 位于同一主机 = " + _one(_v))
    # Connection method：选择量，按文档取值分支
    _v = _get(values, "Connection method")
    if _v is None:
        parts.append("HDL 仿真器与 Simulink 之间的连接 = Socket")
    elif _same(_v, "Socket"):
        parts.append("HDL 仿真器与 Simulink 之间的连接 = Socket")
    elif _same(_v, "Shared memory"):
        parts.append("HDL 仿真器与 Simulink 之间的连接 = Shared memory")
    else:
        parts.append("HDL 仿真器与 Simulink 之间的连接 = " + _one(_v))
    # Host name：要填值或数据，取实例值或占位符
    _v = _get(values, "Host name")
    if _v not in (None, ''):
        parts.append("HDL 仿真器主机 string = " + _one(_v))
    # Port number or service：要填值或数据，取实例值或占位符
    _v = _get(values, "Port number or service")
    if _v not in (None, ''):
        parts.append("套接字端口号 string = " + _one(_v))
    # Show connection info on icon：选择量，按文档取值分支
    _v = _get(values, "Show connection info on icon")
    if _v is None:
        parts.append("在模块图标上添加连接参数 = true")
    elif _same(_v, "true"):
        parts.append("在模块图标上添加连接参数 = true")
    elif _same(_v, "false"):
        parts.append("在模块图标上添加连接参数 = false")
    else:
        parts.append("在模块图标上添加连接参数 = " + _one(_v))
    # Pre-simulation Tcl commands：要填值或数据，取实例值或占位符
    _v = _get(values, "Pre-simulation Tcl commands")
    if _v not in (None, ''):
        parts.append("协同仿真前在 HDL 仿真器中运行的命令 string = " + _one(_v))
    # Post-simulation Tcl commands：要填值或数据，取实例值或占位符
    _v = _get(values, "Post-simulation Tcl commands")
    if _v not in (None, ''):
        parts.append("协同仿真后在 HDL 仿真器中运行的命令 string = " + _one(_v))

