# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Fuzzy Logic Toolbox/Fuzzy_PID_Controller.md
"""块描述：Fuzzy PID Controller（Fuzzy Logic Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Fuzzy PID Controller"
TITLE = "Fuzzy PID Controller"
TOOLBOX = "Fuzzy Logic Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Fuzzy Logic Toolbox/Fuzzy_PID_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Fuzzy logic-based PID controller"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Fuzzy PID Controller block implements a PID controller with a single Fuzzy Logic Controller block and parallel structure. The control architecture is shown in the following figure."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("r", "input", "Reference scalar"),
    ("y", "input", "Plant output scalar"),
    ("u", "output", "Controller output scalar"),
    ("e", "output", "Error scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Time Domain", "Time Domain", "Controller time domain", "choice", "Discrete-time"),
    ("Ce", "Ce", "Gain for error", "value", "1"),
    ("Cd", "Cd", "Gain for derivative signal", "value", "1"),
    ("C0", "C0", "Gain for change in", "value", "FIS output 1"),
    ("C1", "C1", "Gain for", "value", "FIS output 1"),
    ("Integrator method", "Integrator method", "Method for computing integral in discrete-time controller Forward", "choice", "Euler"),
    ("Use accumulator", "Use accumulator", "Accumulate signal in integrator", "toggle", "off"),
    ("Derivative signal", "Derivative signal", "Signal used for computing derivative Error", "choice", "(e)"),
    ("Use filtered derivative", "Use filtered derivative", "Apply filter to derivative term", "toggle", "on"),
    ("Filter coefficient", "Filter coefficient", "Derivative filter coefficient", "value", "100"),
    ("Filter method", "Filter method", "Method for computing derivative in discrete-time controller Forward", "choice", "Euler"),
    ("Add error (e) output", "Add error (e) output", "Enable e output port", "toggle", "off"),
    ("Sample time (–1 for inherited)", "Sample time (–1 for inherited)", "Sample time", "value", "-1"),
    ("FIS name", "FIS name", "Fuzzy inference system mamfis", "choice", "object"),
    ("Number of samples for output discretization", "Number of samples for output discretization", "Number of points in output fuzzy sets", "value", "101"),
    ("Implement FIS as lookup table", "Implement FIS as lookup table", "Convert FIS to lookup table", "toggle", "off"),
    ("Number of input breakpoints (samples)", "Number of input breakpoints (samples)", "Number of lookup table breakpoints", "value", "10"),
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
    # Time Domain：选择量，按文档取值分支
    _v = _get(values, "Time Domain")
    if _v is None:
        parts.append("Controller time domain = Discrete-time")
    elif _same(_v, "Discrete-time"):
        parts.append("Controller time domain = Discrete-time")
    elif _same(_v, "Continuous-time"):
        parts.append("Controller time domain = Continuous-time")
    else:
        parts.append("Controller time domain = " + _one(_v))
    # Ce：要填值或数据，取实例值或占位符
    _v = _get(values, "Ce")
    if _v in (None, ''):
        parts.append("Gain for error = 1")
    else:
        parts.append("Gain for error = " + _one(_v))
    # Cd：要填值或数据，取实例值或占位符
    _v = _get(values, "Cd")
    if _v in (None, ''):
        parts.append("Gain for derivative signal = 1")
    else:
        parts.append("Gain for derivative signal = " + _one(_v))
    # C0：要填值或数据，取实例值或占位符
    _v = _get(values, "C0")
    if _v in (None, ''):
        parts.append("Gain for change in = FIS output 1")
    else:
        parts.append("Gain for change in = " + _one(_v))
    # C1：要填值或数据，取实例值或占位符
    _v = _get(values, "C1")
    if _v in (None, ''):
        parts.append("Gain for = FIS output 1")
    else:
        parts.append("Gain for = " + _one(_v))
    # Integrator method：选择量，按文档取值分支
    _v = _get(values, "Integrator method")
    if _v is None:
        parts.append("Method for computing integral in discrete-time controller Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("Method for computing integral in discrete-time controller Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("Method for computing integral in discrete-time controller Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("Method for computing integral in discrete-time controller Forward = Trapezoidal")
    else:
        parts.append("Method for computing integral in discrete-time controller Forward = " + _one(_v))
    # Use accumulator：开关量，if/else 分支
    _v = _get(values, "Use accumulator")
    if _v is None:
        parts.append("Accumulate signal in integrator = off")
    elif _on(_v):
        parts.append("Accumulate signal in integrator = on")
    else:
        parts.append("Accumulate signal in integrator = off")
    # Derivative signal：选择量，按文档取值分支
    _v = _get(values, "Derivative signal")
    if _v is None:
        parts.append("Signal used for computing derivative Error = (e)")
    elif _same(_v, "(e)"):
        parts.append("Signal used for computing derivative Error = (e)")
    elif _same(_v, "Process output (y)"):
        parts.append("Signal used for computing derivative Error = Process output (y)")
    else:
        parts.append("Signal used for computing derivative Error = " + _one(_v))
    # Use filtered derivative：开关量，if/else 分支
    _v = _get(values, "Use filtered derivative")
    if _v is None:
        parts.append("Apply filter to derivative term = on")
    elif _on(_v):
        parts.append("Apply filter to derivative term = on")
    else:
        parts.append("Apply filter to derivative term = off")
    # Filter coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter coefficient")
    if _v in (None, ''):
        parts.append("Derivative filter coefficient = 100")
    else:
        parts.append("Derivative filter coefficient = " + _one(_v))
    # Filter method：选择量，按文档取值分支
    _v = _get(values, "Filter method")
    if _v is None:
        parts.append("Method for computing derivative in discrete-time controller Forward = Euler")
    elif _same(_v, "Euler"):
        parts.append("Method for computing derivative in discrete-time controller Forward = Euler")
    elif _same(_v, "Backward Euler"):
        parts.append("Method for computing derivative in discrete-time controller Forward = Backward Euler")
    elif _same(_v, "Trapezoidal"):
        parts.append("Method for computing derivative in discrete-time controller Forward = Trapezoidal")
    else:
        parts.append("Method for computing derivative in discrete-time controller Forward = " + _one(_v))
    # Add error (e) output：开关量，if/else 分支
    _v = _get(values, "Add error (e) output")
    if _v is None:
        parts.append("Enable e output port = off")
    elif _on(_v):
        parts.append("Enable e output port = on")
    else:
        parts.append("Enable e output port = off")
    # Sample time (–1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (–1 for inherited)")
    if _v in (None, ''):
        parts.append("Sample time = -1")
    else:
        parts.append("Sample time = " + _one(_v))
    # FIS name：选择量，按文档取值分支
    _v = _get(values, "FIS name")
    if _v is None:
        parts.append("Fuzzy inference system mamfis = object")
    elif _same(_v, "object"):
        parts.append("Fuzzy inference system mamfis = object")
    elif _same(_v, "sugfis object"):
        parts.append("Fuzzy inference system mamfis = sugfis object")
    elif _same(_v, "mamfistype2 object"):
        parts.append("Fuzzy inference system mamfis = mamfistype2 object")
    elif _same(_v, "sugfistype2 object"):
        parts.append("Fuzzy inference system mamfis = sugfistype2 object")
    elif _same(_v, "FIS file name in quotes"):
        parts.append("Fuzzy inference system mamfis = FIS file name in quotes")
    elif _same(_v, "MAT file name in quotes"):
        parts.append("Fuzzy inference system mamfis = MAT file name in quotes")
    else:
        parts.append("Fuzzy inference system mamfis = " + _one(_v))
    # Number of samples for output discretization：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples for output discretization")
    if _v in (None, ''):
        parts.append("Number of points in output fuzzy sets = 101")
    else:
        parts.append("Number of points in output fuzzy sets = " + _one(_v))
    # Implement FIS as lookup table：开关量，if/else 分支
    _v = _get(values, "Implement FIS as lookup table")
    if _v is None:
        parts.append("Convert FIS to lookup table = off")
    elif _on(_v):
        parts.append("Convert FIS to lookup table = on")
    else:
        parts.append("Convert FIS to lookup table = off")
    # Number of input breakpoints (samples)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of input breakpoints (samples)")
    if _v in (None, ''):
        parts.append("Number of lookup table breakpoints = 10")
    else:
        parts.append("Number of lookup table breakpoints = " + _one(_v))

