# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Filtering/Adaptive Filters/LMS_Update.md
"""块描述：dsp.simulink.LMSUpdate（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.LMSUpdate"
TITLE = "LMS Update"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Adaptive Filters/LMS_Update.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Estimate weights of least mean squares (LMS) adaptive filter"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The LMS Update block estimates the weights of an least mean squares (LMS) adaptive filter. Specify data and error as inputs and the block computes the filter weights based on the algorithm specified in the Algorithm parameter."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "Data input scalar | column vector"),
    ("Error", "input", "Error scalar | column vector"),
    ("Mu", "input", "Filter adaptation step size 0.1 | scalar in the range [0,1]"),
    ("Adapt", "input", "Update filter weights real scalar | vector"),
    ("Reset", "input", "Reset filter weights real scalar"),
    ("Wts", "output", "Filter weights row vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Algorithm", "Algorithm", "LMS adaptive algorithm", "choice", "LMS"),
    ("Filter length", "Filter length", "Length of the filter", "value", "32"),
    ("Number of adaptive filters", "Number of adaptive filters", "Number of adaptive filters", "value", "1"),
    ("Step size source", "Step size source", "Method to specify the step size", "choice", "Property"),
    ("Step size (mu)", "Step size (mu)", "Size of the adaptation step", "value", "0.1"),
    ("Leakage factor (0 to 1)", "Leakage factor (0 to 1)", "Leakage factor", "value", "1.0"),
    ("Initial value of filter weights", "Initial value of filter weights", "Initial value of filter weights", "value", "0"),
    ("Adaptive filter mode", "Adaptive filter mode", "Adaptive filter mode Tapped delay-line", "choice", "FIR filter"),
    ("Enable adapt input", "Enable adapt input", "Update the filter weights", "toggle", "off"),
    ("Enable reset input", "Enable reset input", "Reset the filter weights", "toggle", "off"),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Interpreted execution"),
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
    # Algorithm：选择量，按文档取值分支
    _v = _get(values, "Algorithm")
    if _v is None:
        parts.append("LMS adaptive algorithm = LMS")
    elif _same(_v, "LMS"):
        parts.append("LMS adaptive algorithm = LMS")
    elif _same(_v, "Normalized LMS"):
        parts.append("LMS adaptive algorithm = Normalized LMS")
    elif _same(_v, "Sign—Error LMS"):
        parts.append("LMS adaptive algorithm = Sign—Error LMS")
    elif _same(_v, "Sign—Data LMS"):
        parts.append("LMS adaptive algorithm = Sign—Data LMS")
    elif _same(_v, "Sign—Sign LMS"):
        parts.append("LMS adaptive algorithm = Sign—Sign LMS")
    else:
        parts.append("LMS adaptive algorithm = " + _one(_v))
    # Filter length：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter length")
    if _v in (None, ''):
        parts.append("Length of the filter = 32")
    else:
        parts.append("Length of the filter = " + _one(_v))
    # Number of adaptive filters：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of adaptive filters")
    if _v in (None, ''):
        parts.append("Number of adaptive filters = 1")
    else:
        parts.append("Number of adaptive filters = " + _one(_v))
    # Step size source：选择量，按文档取值分支
    _v = _get(values, "Step size source")
    if _v is None:
        parts.append("Method to specify the step size = Property")
    elif _same(_v, "Property"):
        parts.append("Method to specify the step size = Property")
    elif _same(_v, "Input port"):
        parts.append("Method to specify the step size = Input port")
    else:
        parts.append("Method to specify the step size = " + _one(_v))
    # Step size (mu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Step size (mu)")
    if _v in (None, ''):
        parts.append("Size of the adaptation step = 0.1")
    else:
        parts.append("Size of the adaptation step = " + _one(_v))
    # Leakage factor (0 to 1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Leakage factor (0 to 1)")
    if _v in (None, ''):
        parts.append("Leakage factor = 1.0")
    else:
        parts.append("Leakage factor = " + _one(_v))
    # Initial value of filter weights：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial value of filter weights")
    if _v in (None, ''):
        parts.append("Initial value of filter weights = 0")
    else:
        parts.append("Initial value of filter weights = " + _one(_v))
    # Adaptive filter mode：选择量，按文档取值分支
    _v = _get(values, "Adaptive filter mode")
    if _v is None:
        parts.append("Adaptive filter mode Tapped delay-line = FIR filter")
    elif _same(_v, "FIR filter"):
        parts.append("Adaptive filter mode Tapped delay-line = FIR filter")
    elif _same(_v, "Adaptive linear combiner"):
        parts.append("Adaptive filter mode Tapped delay-line = Adaptive linear combiner")
    else:
        parts.append("Adaptive filter mode Tapped delay-line = " + _one(_v))
    # Enable adapt input：开关量，if/else 分支
    _v = _get(values, "Enable adapt input")
    if _v is None:
        parts.append("Update the filter weights = off")
    elif _on(_v):
        parts.append("Update the filter weights = on")
    else:
        parts.append("Update the filter weights = off")
    # Enable reset input：开关量，if/else 分支
    _v = _get(values, "Enable reset input")
    if _v is None:
        parts.append("Reset the filter weights = off")
    elif _on(_v):
        parts.append("Reset the filter weights = on")
    else:
        parts.append("Reset the filter weights = off")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("Type of simulation to run = Code generation")
    else:
        parts.append("Type of simulation to run = " + _one(_v))

