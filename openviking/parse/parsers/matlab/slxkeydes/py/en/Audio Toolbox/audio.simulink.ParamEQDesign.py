# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Audio Toolbox/Filters/Parametric_EQ_Design.md
"""块描述：audio.simulink.ParamEQDesign（Audio Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "audio.simulink.ParamEQDesign"
TITLE = "Parametric EQ Design"
TOOLBOX = "Audio Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Audio Toolbox/Filters/Parametric_EQ_Design.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Design tunable parametric equalizer coefficients"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Parametric Equalizer Design block designs a parametric equalizer with the specified filter order, gain, center frequency, and bandwidth."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("N", "input", "Filter order positive even integer"),
    ("G", "input", "Gain (dB) real scalar"),
    ("Fc", "input", "Normalized center frequency scalar in range [0,1]"),
    ("BW", "input", "Normalized bandwidth scalar in range [0,1]"),
    ("Num", "output", "Numerator filter coefficients matrix"),
    ("Den", "output", "Denominator filter coefficients matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Smooth tuned filter parameters", "Smooth tuned filter parameters", "Smooth filter parameters when tuning", "toggle", "off"),
    ("Smoothing factor", "Smoothing factor", "Smoothing factor for tuned parameters", "value", "0.6"),
    ("Maximum filter order", "Maximum filter order", "Maximum filter order", "value", "2"),
    ("Specify filter order from input port", "Specify filter order from input port", "Use additional input port to specify filter order", "toggle", "off"),
    ("Filter order", "Filter order", "Filter order", "value", "2"),
    ("Specify gain from input port", "Specify gain from input port", "Use additional input port to specify gain", "toggle", "off"),
    ("Gain (dB)", "Gain (dB)", "Gain", "value", "(dB) 0"),
    ("Specify normalized center frequency from input port", "Specify normalized center frequency from input port", "Use additional input port to specify normalized center frequency", "toggle", "off"),
    ("Normalized center frequency", "Normalized center frequency", "Normalized center frequency", "value", "0.2"),
    ("Specify normalized bandwidth from input port", "Specify normalized bandwidth from input port", "Use additional input port to specify normalized bandwidth", "toggle", "off"),
    ("Normalized bandwidth", "Normalized bandwidth", "Normalized bandwidth", "value", "0.1"),
    ("Filter cascade sections form", "Filter cascade sections form", "Form of cascaded filter sections", "choice", "Second-order sections"),
    ("Output data type", "Output data type", "Data type of output coefficients", "choice", "double"),
    ("Sample time", "Sample time", "Sample time of block", "value", "-1"),
    ("Simulate using", "Simulate using", "Specify type of simulation to run", "choice", "Interpreted execution"),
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
    # Smooth tuned filter parameters：开关量，if/else 分支
    _v = _get(values, "Smooth tuned filter parameters")
    if _v is None:
        parts.append("Smooth filter parameters when tuning = off")
    elif _on(_v):
        parts.append("Smooth filter parameters when tuning = on")
    else:
        parts.append("Smooth filter parameters when tuning = off")
    # Smoothing factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Smoothing factor")
    if _v in (None, ''):
        parts.append("Smoothing factor for tuned parameters = 0.6")
    else:
        parts.append("Smoothing factor for tuned parameters = " + _one(_v))
    # Maximum filter order：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum filter order")
    if _v in (None, ''):
        parts.append("Maximum filter order = 2")
    else:
        parts.append("Maximum filter order = " + _one(_v))
    # Specify filter order from input port：开关量，if/else 分支
    _v = _get(values, "Specify filter order from input port")
    if _v is None:
        parts.append("Use additional input port to specify filter order = off")
    elif _on(_v):
        parts.append("Use additional input port to specify filter order = on")
    else:
        parts.append("Use additional input port to specify filter order = off")
    # Filter order：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter order")
    if _v in (None, ''):
        parts.append("Filter order = 2")
    else:
        parts.append("Filter order = " + _one(_v))
    # Specify gain from input port：开关量，if/else 分支
    _v = _get(values, "Specify gain from input port")
    if _v is None:
        parts.append("Use additional input port to specify gain = off")
    elif _on(_v):
        parts.append("Use additional input port to specify gain = on")
    else:
        parts.append("Use additional input port to specify gain = off")
    # Gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain (dB)")
    if _v in (None, ''):
        parts.append("Gain = (dB) 0")
    else:
        parts.append("Gain = " + _one(_v))
    # Specify normalized center frequency from input port：开关量，if/else 分支
    _v = _get(values, "Specify normalized center frequency from input port")
    if _v is None:
        parts.append("Use additional input port to specify normalized center frequency = off")
    elif _on(_v):
        parts.append("Use additional input port to specify normalized center frequency = on")
    else:
        parts.append("Use additional input port to specify normalized center frequency = off")
    # Normalized center frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Normalized center frequency")
    if _v in (None, ''):
        parts.append("Normalized center frequency = 0.2")
    else:
        parts.append("Normalized center frequency = " + _one(_v))
    # Specify normalized bandwidth from input port：开关量，if/else 分支
    _v = _get(values, "Specify normalized bandwidth from input port")
    if _v is None:
        parts.append("Use additional input port to specify normalized bandwidth = off")
    elif _on(_v):
        parts.append("Use additional input port to specify normalized bandwidth = on")
    else:
        parts.append("Use additional input port to specify normalized bandwidth = off")
    # Normalized bandwidth：要填值或数据，取实例值或占位符
    _v = _get(values, "Normalized bandwidth")
    if _v in (None, ''):
        parts.append("Normalized bandwidth = 0.1")
    else:
        parts.append("Normalized bandwidth = " + _one(_v))
    # Filter cascade sections form：选择量，按文档取值分支
    _v = _get(values, "Filter cascade sections form")
    if _v is None:
        parts.append("Form of cascaded filter sections = Second-order sections")
    elif _same(_v, "Second-order sections"):
        parts.append("Form of cascaded filter sections = Second-order sections")
    elif _same(_v, "Fourth-order sections"):
        parts.append("Form of cascaded filter sections = Fourth-order sections")
    else:
        parts.append("Form of cascaded filter sections = " + _one(_v))
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("Data type of output coefficients = double")
    elif _same(_v, "double"):
        parts.append("Data type of output coefficients = double")
    elif _same(_v, "single"):
        parts.append("Data type of output coefficients = single")
    else:
        parts.append("Data type of output coefficients = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time of block = -1")
    else:
        parts.append("Sample time of block = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Specify type of simulation to run = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Specify type of simulation to run = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("Specify type of simulation to run = Code generation")
    else:
        parts.append("Specify type of simulation to run = " + _one(_v))

