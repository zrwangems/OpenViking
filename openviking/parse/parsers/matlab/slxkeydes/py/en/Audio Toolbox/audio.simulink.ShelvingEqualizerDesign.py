# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Audio Toolbox/Filters/Shelving_EQ_Design.md
"""块描述：audio.simulink.ShelvingEqualizerDesign（Audio Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "audio.simulink.ShelvingEqualizerDesign"
TITLE = "Shelving EQ Design"
TOOLBOX = "Audio Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Audio Toolbox/Filters/Shelving_EQ_Design.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Design tunable shelving equalizer coefficients"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Shelving Equalizer Design block designs a shelving equalizer with the specified gain, slope, and cutoff frequency. You can choose to design a low-shelf or a high-shelf equalizer."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("G", "input", "Peak gain (dB) real scalar"),
    ("S", "input", "Slope coefficient positive scalar"),
    ("Fc", "input", "Normalized cutoff frequency scalar in range [0,1]"),
    ("T", "input", "Filter type 0 (low-shelf) | 1 (high-shelf)"),
    ("Num", "output", "Numerator filter coefficients three-element row vector"),
    ("Den", "output", "Denominator filter coefficients three-element row vector"),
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
    ("Specify peak gain from input port", "Specify peak gain from input port", "Use additional input port to specify gain", "toggle", "off"),
    ("Peak gain (dB)", "Peak gain (dB)", "Peak gain", "value", "(dB) 0"),
    ("Specify slope coefficient from input port", "Specify slope coefficient from input port", "Use additional input port to specify slope coefficient", "toggle", "off"),
    ("Slope coefficient", "Slope coefficient", "Slope coefficient", "value", "1.5"),
    ("Specify normalized cutoff frequency from input port", "Specify normalized cutoff frequency from input port", "Use additional input port to specify normalized cutoff frequency", "toggle", "off"),
    ("Normalized cutoff frequency", "Normalized cutoff frequency", "Normalized cutoff frequency", "value", "0.1"),
    ("Specify filter type from input port", "Specify filter type from input port", "Use additional input port to specify filter type", "toggle", "off"),
    ("Filter type", "Filter type", "Type of shelving equalizer", "choice", "low"),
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
    # Specify peak gain from input port：开关量，if/else 分支
    _v = _get(values, "Specify peak gain from input port")
    if _v is None:
        parts.append("Use additional input port to specify gain = off")
    elif _on(_v):
        parts.append("Use additional input port to specify gain = on")
    else:
        parts.append("Use additional input port to specify gain = off")
    # Peak gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Peak gain (dB)")
    if _v in (None, ''):
        parts.append("Peak gain = (dB) 0")
    else:
        parts.append("Peak gain = " + _one(_v))
    # Specify slope coefficient from input port：开关量，if/else 分支
    _v = _get(values, "Specify slope coefficient from input port")
    if _v is None:
        parts.append("Use additional input port to specify slope coefficient = off")
    elif _on(_v):
        parts.append("Use additional input port to specify slope coefficient = on")
    else:
        parts.append("Use additional input port to specify slope coefficient = off")
    # Slope coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Slope coefficient")
    if _v in (None, ''):
        parts.append("Slope coefficient = 1.5")
    else:
        parts.append("Slope coefficient = " + _one(_v))
    # Specify normalized cutoff frequency from input port：开关量，if/else 分支
    _v = _get(values, "Specify normalized cutoff frequency from input port")
    if _v is None:
        parts.append("Use additional input port to specify normalized cutoff frequency = off")
    elif _on(_v):
        parts.append("Use additional input port to specify normalized cutoff frequency = on")
    else:
        parts.append("Use additional input port to specify normalized cutoff frequency = off")
    # Normalized cutoff frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Normalized cutoff frequency")
    if _v in (None, ''):
        parts.append("Normalized cutoff frequency = 0.1")
    else:
        parts.append("Normalized cutoff frequency = " + _one(_v))
    # Specify filter type from input port：开关量，if/else 分支
    _v = _get(values, "Specify filter type from input port")
    if _v is None:
        parts.append("Use additional input port to specify filter type = off")
    elif _on(_v):
        parts.append("Use additional input port to specify filter type = on")
    else:
        parts.append("Use additional input port to specify filter type = off")
    # Filter type：选择量，按文档取值分支
    _v = _get(values, "Filter type")
    if _v is None:
        parts.append("Type of shelving equalizer = low")
    elif _same(_v, "low"):
        parts.append("Type of shelving equalizer = low")
    elif _same(_v, "high"):
        parts.append("Type of shelving equalizer = high")
    else:
        parts.append("Type of shelving equalizer = " + _one(_v))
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

