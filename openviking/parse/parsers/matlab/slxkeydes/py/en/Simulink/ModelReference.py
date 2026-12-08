# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Ports & Subsystems/Model.md
"""块描述：ModelReference（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ModelReference"
TITLE = "Model"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Ports & Subsystems/Model.md",
    "HDL Coder/Ports & Subsystems/Model.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Reference another model to create model hierarchy"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Model block references the specified model. It displays input and output ports that correspond to the top-level input and output ports of the referenced model."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input that corresponds to root-level blocks of referenced model scalar | vector | matrix | array | bus"),
    ("Port_1", "output", "Output that corresponds to root-level blocks of referenced model scalar | vector | matrix | array | bus"),
    ("Enable", "unknown", "Control signal that enables referenced model scalar | vector | matrix"),
    ("Trigger", "unknown", "Control signal that triggers referenced model scalar | vector | matrix"),
    ("Function Call", "unknown", "Control signal for function-call event scalar"),
    ("initialize", "unknown", "Control signal for model initialize event scalar"),
    ("reset", "unknown", "Control signal for model reset event scalar"),
    ("reinit", "unknown", "Control signal for model reinitialize event scalar"),
    ("terminate", "unknown", "Control signal for model terminate event scalar"),
    ("D", "unknown", "Control signal for scheduling periodic events scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Model name", "Model name", "File name of referenced model no default", "value", None),
    ("Simulation mode", "Simulation mode", "Simulation mode for model reference", "choice", "Normal"),
    ("Code interface", "Code interface", "Option to generate code from top model or referenced model", "choice", "Model reference"),
    ("Show model initialize port", "Show model initialize port", "Option to display initialize event port", "toggle", "off"),
    ("Show model reinitialize ports", "Show model reinitialize ports", "Option to display reinitialize event ports", "toggle", "off"),
    ("Show model reset ports", "Show model reset ports", "Option to display reset event ports", "toggle", "off"),
    ("Show model terminate port", "Show model terminate port", "Option to display terminate event port", "toggle", "off"),
    ("Schedule rates", "Schedule rates", "Option to schedule periodic events", "toggle", "off"),
    ("Schedule rates with", "Schedule rates with", "Option to create partitions or periodic event ports", "choice", "Ports"),
    ("Instance parameters", "Instance parameters", "Display instance parameters and specify values for referenced model", "value", "number"),
    ("Use local solver", "Use local solver", "Option to use local solver to solve referenced model link to referenced model configuration parameter", "value", None),
    ("Solver", "Solver", "Option to select local solver link to referenced model configuration parameter", "value", None),
    ("Fixed step", "Fixed step", "Option to specify step size for fixed-step local solver link to referenced model configuration parameter", "value", None),
    ("Communication step size", "Communication step size", "Discrete interval of communication between local solver and parent solver positive scalar double", "value", None),
    ("Input signal handling", "Input signal handling", "Extrapolation method for local solver inputs", "choice", "Auto"),
    ("Output signal handling", "Output signal handling", "Interpolation method for outputs from local solver", "choice", "Auto"),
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
    # Model name：要填值或数据，取实例值或占位符
    _v = _get(values, "Model name")
    if _v not in (None, ''):
        parts.append("File name of referenced model no default = " + _one(_v))
    # Simulation mode：选择量，按文档取值分支
    _v = _get(values, "Simulation mode")
    if _v is None:
        parts.append("Simulation mode for model reference = Normal")
    elif _same(_v, "Normal"):
        parts.append("Simulation mode for model reference = Normal")
    elif _same(_v, "Accelerator"):
        parts.append("Simulation mode for model reference = Accelerator")
    elif _same(_v, "Software-in-the-loop (SIL)"):
        parts.append("Simulation mode for model reference = Software-in-the-loop (SIL)")
    elif _same(_v, "Processor-in-the-loop (PIL)"):
        parts.append("Simulation mode for model reference = Processor-in-the-loop (PIL)")
    else:
        parts.append("Simulation mode for model reference = " + _one(_v))
    # Code interface：选择量，按文档取值分支
    _v = _get(values, "Code interface")
    if _v is None:
        parts.append("Option to generate code from top model or referenced model = Model reference")
    elif _same(_v, "Model reference"):
        parts.append("Option to generate code from top model or referenced model = Model reference")
    elif _same(_v, "Top model"):
        parts.append("Option to generate code from top model or referenced model = Top model")
    else:
        parts.append("Option to generate code from top model or referenced model = " + _one(_v))
    # Show model initialize port：开关量，if/else 分支
    _v = _get(values, "Show model initialize port")
    if _v is None:
        parts.append("Option to display initialize event port = off")
    elif _on(_v):
        parts.append("Option to display initialize event port = on")
    else:
        parts.append("Option to display initialize event port = off")
    # Show model reinitialize ports：开关量，if/else 分支
    _v = _get(values, "Show model reinitialize ports")
    if _v is None:
        parts.append("Option to display reinitialize event ports = off")
    elif _on(_v):
        parts.append("Option to display reinitialize event ports = on")
    else:
        parts.append("Option to display reinitialize event ports = off")
    # Show model reset ports：开关量，if/else 分支
    _v = _get(values, "Show model reset ports")
    if _v is None:
        parts.append("Option to display reset event ports = off")
    elif _on(_v):
        parts.append("Option to display reset event ports = on")
    else:
        parts.append("Option to display reset event ports = off")
    # Show model terminate port：开关量，if/else 分支
    _v = _get(values, "Show model terminate port")
    if _v is None:
        parts.append("Option to display terminate event port = off")
    elif _on(_v):
        parts.append("Option to display terminate event port = on")
    else:
        parts.append("Option to display terminate event port = off")
    # Schedule rates：开关量，if/else 分支
    _v = _get(values, "Schedule rates")
    if _v is None:
        parts.append("Option to schedule periodic events = off")
    elif _on(_v):
        parts.append("Option to schedule periodic events = on")
    else:
        parts.append("Option to schedule periodic events = off")
    # Schedule rates with：选择量，按文档取值分支
    _v = _get(values, "Schedule rates with")
    if _v is None:
        parts.append("Option to create partitions or periodic event ports = Ports")
    elif _same(_v, "Ports"):
        parts.append("Option to create partitions or periodic event ports = Ports")
    elif _same(_v, "Schedule Editor"):
        parts.append("Option to create partitions or periodic event ports = Schedule Editor")
    else:
        parts.append("Option to create partitions or periodic event ports = " + _one(_v))
    # Instance parameters：要填值或数据，取实例值或占位符
    _v = _get(values, "Instance parameters")
    if _v in (None, ''):
        parts.append("Display instance parameters and specify values for referenced model = number")
    else:
        parts.append("Display instance parameters and specify values for referenced model = " + _one(_v))
    # Use local solver：要填值或数据，取实例值或占位符
    _v = _get(values, "Use local solver")
    if _v not in (None, ''):
        parts.append("Option to use local solver to solve referenced model link to referenced model configuration parameter = " + _one(_v))
    # Solver：要填值或数据，取实例值或占位符
    _v = _get(values, "Solver")
    if _v not in (None, ''):
        parts.append("Option to select local solver link to referenced model configuration parameter = " + _one(_v))
    # Fixed step：要填值或数据，取实例值或占位符
    _v = _get(values, "Fixed step")
    if _v not in (None, ''):
        parts.append("Option to specify step size for fixed-step local solver link to referenced model configuration parameter = " + _one(_v))
    # Communication step size：要填值或数据，取实例值或占位符
    _v = _get(values, "Communication step size")
    if _v not in (None, ''):
        parts.append("Discrete interval of communication between local solver and parent solver positive scalar double = " + _one(_v))
    # Input signal handling：选择量，按文档取值分支
    _v = _get(values, "Input signal handling")
    if _v is None:
        parts.append("Extrapolation method for local solver inputs = Auto")
    elif _same(_v, "Auto"):
        parts.append("Extrapolation method for local solver inputs = Auto")
    elif _same(_v, "Zero-order hold"):
        parts.append("Extrapolation method for local solver inputs = Zero-order hold")
    else:
        parts.append("Extrapolation method for local solver inputs = " + _one(_v))
    # Output signal handling：选择量，按文档取值分支
    _v = _get(values, "Output signal handling")
    if _v is None:
        parts.append("Interpolation method for outputs from local solver = Auto")
    elif _same(_v, "Auto"):
        parts.append("Interpolation method for outputs from local solver = Auto")
    elif _same(_v, "Use solver interpolant"):
        parts.append("Interpolation method for outputs from local solver = Use solver interpolant")
    elif _same(_v, "Zero-order hold"):
        parts.append("Interpolation method for outputs from local solver = Zero-order hold")
    else:
        parts.append("Interpolation method for outputs from local solver = " + _one(_v))

