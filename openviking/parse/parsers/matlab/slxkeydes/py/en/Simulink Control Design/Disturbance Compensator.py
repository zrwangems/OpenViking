# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink Control Design/Disturbance Observer/Disturbance_Compensator.md
"""块描述：Disturbance Compensator（Simulink Control Design，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Disturbance Compensator"
TITLE = "Disturbance Compensator"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink Control Design/Disturbance Observer/Disturbance_Compensator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Modify control actions to compensate for unknown dynamics and disturbances"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Use the Disturbance Compensator block to modify control actions of a nominal controller to reject and compensate for disturbances in your model."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u0", "input", "Nominal controller inputs scalar | vector"),
    ("y", "input", "Measured outputs scalar | vector"),
    ("A", "input", "State matrix scalar | vector | matrix"),
    ("Bu", "input", "Input matrix scalar | vector | matrix"),
    ("Cm", "input", "Output matrix scalar | vector | matrix"),
    ("Bd", "input", "Disturbance matrix scalar | vector | matrix"),
    ("S0", "input", "Initial conditions scalar | vector"),
    ("L", "input", "Observer matrix scalar | vector | matrix"),
    ("Kd", "input", "Compensation gain matrix scalar | vector | matrix"),
    ("u", "output", "Modified control input scalar"),
    ("dhat", "output", "Estimated disturbances vector"),
    ("xhat", "output", "Estimated states vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Time domain", "Time domain", "Controller time domain", "choice", "discrete-time"),
    ("LTI state-space variable", "LTI state-space variable", "Known plant dynamics ss", "choice", "object"),
    ("Use external source for model matrices (A,Bu,Cm)", "Use external source for model matrices (A,Bu,Cm)", "Specify model matrices at block input ports", "toggle", "off"),
    ("Number of states", "Number of states", "Number of states in the model", "value", "1"),
    ("Number of inputs", "Number of inputs", "Number of inputs in the model", "value", "1"),
    ("Number of outputs", "Number of outputs", "Number of outputs in the model", "value", "1"),
    ("Specify gain k (such that Bd = k*Bu)", "Specify gain k (such that Bd = k*Bu)", "Gain value for computing disturbance input matrix", "value", "1"),
    ("Use external source for matrix Bd", "Use external source for matrix Bd", "Specify disturbance matrix at block input port", "toggle", "off"),
    ("Number of disturbances", "Number of disturbances", "Number of disturbances in the model", "value", "1"),
    ("Initial conditions", "Initial conditions", "Initial conditions for the extended states", "value", "0"),
    ("Use external source for initial conditions S0 (x0,d0)", "Use external source for initial conditions S0 (x0,d0)", "Specify initial conditions at block input port", "toggle", "off"),
    ("Bandwidth (rad/s)", "Bandwidth (rad/s)", "Observer bandwidth", "value", "1"),
    ("Spacing (rad/s)", "Spacing (rad/s)", "Observer bandwidth spacing", "value", "0.01"),
    ("Use external source for matrix L", "Use external source for matrix L", "Specify observer matrix at block input port", "toggle", "off"),
    ("Use external source for matrix Kd", "Use external source for matrix Kd", "Specify compensation gain matrix at block input port", "toggle", "off"),
    ("Limit output (u)", "Limit output (u)", "Limit block output to specified saturation limits", "toggle", "off"),
    ("Upper limit", "Upper limit", "Upper saturation limit for block output", "value", "inf"),
    ("Lower limit", "Lower limit", "Lower saturation limit for block output", "value", "–inf"),
    ("Data type", "Data type", "Floating point precision", "choice", "double"),
    ("Time delay", "Time delay", "Specify time delays", "value", "1"),
    ("Output estimated model states xhat", "Output estimated model states xhat", "Output estimated states at block output port", "toggle", "off"),
    ("Output estimated model states dhat", "Output estimated model states dhat", "Output estimated disturbances at block output port", "toggle", "off"),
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
    # Time domain：选择量，按文档取值分支
    _v = _get(values, "Time domain")
    if _v is None:
        parts.append("Controller time domain = discrete-time")
    elif _same(_v, "discrete-time"):
        parts.append("Controller time domain = discrete-time")
    elif _same(_v, "continuous-time"):
        parts.append("Controller time domain = continuous-time")
    else:
        parts.append("Controller time domain = " + _one(_v))
    # LTI state-space variable：选择量，按文档取值分支
    _v = _get(values, "LTI state-space variable")
    if _v is None:
        parts.append("Known plant dynamics ss = object")
    elif _same(_v, "object"):
        parts.append("Known plant dynamics ss = object")
    elif _same(_v, "idss object"):
        parts.append("Known plant dynamics ss = idss object")
    else:
        parts.append("Known plant dynamics ss = " + _one(_v))
    # Use external source for model matrices (A,Bu,Cm)：开关量，if/else 分支
    _v = _get(values, "Use external source for model matrices (A,Bu,Cm)")
    if _v is None:
        parts.append("Specify model matrices at block input ports = off")
    elif _on(_v):
        parts.append("Specify model matrices at block input ports = on")
    else:
        parts.append("Specify model matrices at block input ports = off")
    # Number of states：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of states")
    if _v in (None, ''):
        parts.append("Number of states in the model = 1")
    else:
        parts.append("Number of states in the model = " + _one(_v))
    # Number of inputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of inputs")
    if _v in (None, ''):
        parts.append("Number of inputs in the model = 1")
    else:
        parts.append("Number of inputs in the model = " + _one(_v))
    # Number of outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of outputs")
    if _v in (None, ''):
        parts.append("Number of outputs in the model = 1")
    else:
        parts.append("Number of outputs in the model = " + _one(_v))
    # Specify gain k (such that Bd = k*Bu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify gain k (such that Bd = k*Bu)")
    if _v in (None, ''):
        parts.append("Gain value for computing disturbance input matrix = 1")
    else:
        parts.append("Gain value for computing disturbance input matrix = " + _one(_v))
    # Use external source for matrix Bd：开关量，if/else 分支
    _v = _get(values, "Use external source for matrix Bd")
    if _v is None:
        parts.append("Specify disturbance matrix at block input port = off")
    elif _on(_v):
        parts.append("Specify disturbance matrix at block input port = on")
    else:
        parts.append("Specify disturbance matrix at block input port = off")
    # Number of disturbances：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of disturbances")
    if _v in (None, ''):
        parts.append("Number of disturbances in the model = 1")
    else:
        parts.append("Number of disturbances in the model = " + _one(_v))
    # Initial conditions：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial conditions")
    if _v in (None, ''):
        parts.append("Initial conditions for the extended states = 0")
    else:
        parts.append("Initial conditions for the extended states = " + _one(_v))
    # Use external source for initial conditions S0 (x0,d0)：开关量，if/else 分支
    _v = _get(values, "Use external source for initial conditions S0 (x0,d0)")
    if _v is None:
        parts.append("Specify initial conditions at block input port = off")
    elif _on(_v):
        parts.append("Specify initial conditions at block input port = on")
    else:
        parts.append("Specify initial conditions at block input port = off")
    # Bandwidth (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Bandwidth (rad/s)")
    if _v in (None, ''):
        parts.append("Observer bandwidth = 1")
    else:
        parts.append("Observer bandwidth = " + _one(_v))
    # Spacing (rad/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Spacing (rad/s)")
    if _v in (None, ''):
        parts.append("Observer bandwidth spacing = 0.01")
    else:
        parts.append("Observer bandwidth spacing = " + _one(_v))
    # Use external source for matrix L：开关量，if/else 分支
    _v = _get(values, "Use external source for matrix L")
    if _v is None:
        parts.append("Specify observer matrix at block input port = off")
    elif _on(_v):
        parts.append("Specify observer matrix at block input port = on")
    else:
        parts.append("Specify observer matrix at block input port = off")
    # Use external source for matrix Kd：开关量，if/else 分支
    _v = _get(values, "Use external source for matrix Kd")
    if _v is None:
        parts.append("Specify compensation gain matrix at block input port = off")
    elif _on(_v):
        parts.append("Specify compensation gain matrix at block input port = on")
    else:
        parts.append("Specify compensation gain matrix at block input port = off")
    # Limit output (u)：开关量，if/else 分支
    _v = _get(values, "Limit output (u)")
    if _v is None:
        parts.append("Limit block output to specified saturation limits = off")
    elif _on(_v):
        parts.append("Limit block output to specified saturation limits = on")
    else:
        parts.append("Limit block output to specified saturation limits = off")
    # Upper limit：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper limit")
    if _v in (None, ''):
        parts.append("Upper saturation limit for block output = inf")
    else:
        parts.append("Upper saturation limit for block output = " + _one(_v))
    # Lower limit：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower limit")
    if _v in (None, ''):
        parts.append("Lower saturation limit for block output = –inf")
    else:
        parts.append("Lower saturation limit for block output = " + _one(_v))
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("Floating point precision = double")
    elif _same(_v, "double"):
        parts.append("Floating point precision = double")
    elif _same(_v, "single"):
        parts.append("Floating point precision = single")
    else:
        parts.append("Floating point precision = " + _one(_v))
    # Time delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Time delay")
    if _v in (None, ''):
        parts.append("Specify time delays = 1")
    else:
        parts.append("Specify time delays = " + _one(_v))
    # Output estimated model states xhat：开关量，if/else 分支
    _v = _get(values, "Output estimated model states xhat")
    if _v is None:
        parts.append("Output estimated states at block output port = off")
    elif _on(_v):
        parts.append("Output estimated states at block output port = on")
    else:
        parts.append("Output estimated states at block output port = off")
    # Output estimated model states dhat：开关量，if/else 分支
    _v = _get(values, "Output estimated model states dhat")
    if _v is None:
        parts.append("Output estimated disturbances at block output port = off")
    elif _on(_v):
        parts.append("Output estimated disturbances at block output port = on")
    else:
        parts.append("Output estimated disturbances at block output port = off")

