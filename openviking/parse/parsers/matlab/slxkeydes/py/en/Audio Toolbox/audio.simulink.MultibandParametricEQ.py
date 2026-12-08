# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Audio Toolbox/Filters/Multiband_Parametric_EQ.md
"""块描述：audio.simulink.MultibandParametricEQ（Audio Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "audio.simulink.MultibandParametricEQ"
TITLE = "Multiband Parametric EQ"
TOOLBOX = "Audio Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Audio Toolbox/Filters/Multiband_Parametric_EQ.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Multiband parametric equalizer"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Multiband Parametric EQ block performs multiband parametric equalization independently across each channel of input using specified center frequencies, gains, and quality factors. You can configure this block with up to 10 bands."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Audio input to equalizer matrix | vector"),
    ("Port_1", "output", "Audio output from equalizer matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("EQ order", "EQ order", "Order of individual equalizer bands", "value", "2"),
    ("Number of bands", "Number of bands", "Number of equalizer bands", "value", "3"),
    ("Specify frequencies from input port", "Specify frequencies from input port", "Specify frequencies from input port", "toggle", "off"),
    ("Frequencies (Hz)", "Frequencies (Hz)", "Center frequencies of equalizer bands", "value", "[100,181,325]"),
    ("Specify peak gains from input port", "Specify peak gains from input port", "Specify peak gains from input port", "toggle", "off"),
    ("Peak Gains (dB)", "Peak Gains (dB)", "Peak or dip filter gains", "value", "[0,0,0]"),
    ("Specify quality factors from input port", "Specify quality factors from input port", "Specify quality factors from input port", "toggle", "off"),
    ("Quality factors", "Quality factors", "Quality factors of equalizer bands", "value", "[1.6,1.6,1.6]"),
    ("Inherit sample rate from input", "Inherit sample rate from input", "Specify sample rate from input port", "toggle", "off"),
    ("Input sample rate (Hz)", "Input sample rate (Hz)", "Input sample rate", "value", "44100"),
    ("Visualize filter response", "Visualize filter response", "Visualize magnitude response of equalizer button", "action", None),
    ("Variable name", "Variable name", "Variable name of exported filter", "choice", "myFilt"),
    ("Overwrite variable if it already exists", "Overwrite variable if it already exists", "Overwrite variable if it already exists", "toggle", "on"),
    ("Export filter to workspace", "Export filter to workspace", "Export filter to workspace button", "action", None),
    ("Add low-shelf filter", "Add low-shelf filter", "Add low-shelf filter to equalizer", "toggle", "off"),
    ("Specify low-shelf cutoff from input port", "Specify low-shelf cutoff from input port", "Specify low-shelf cutoff frequency from input port", "toggle", "off"),
    ("Low-shelf cutoff frequency (Hz)", "Low-shelf cutoff frequency (Hz)", "Low-shelf cutoff frequency", "value", "200"),
    ("Specify low-shelf slope from input port", "Specify low-shelf slope from input port", "Specify low-shelf slope", "toggle", "off"),
    ("Low-shelf filter slope", "Low-shelf filter slope", "Low-shelf slope", "value", "1.5"),
    ("Specify low-shelf gain from input port", "Specify low-shelf gain from input port", "Specify low-shelf gain from input port", "toggle", "off"),
    ("Low-shelf filter gain (dB)", "Low-shelf filter gain (dB)", "Low-shelf gain", "value", "0"),
    ("Add high-shelf filter", "Add high-shelf filter", "Add high-shelf filter to equalizer", "toggle", "off"),
    ("Specify high-shelf cutoff from input port", "Specify high-shelf cutoff from input port", "Specify high-shelf cutoff frequency from input port", "toggle", "off"),
    ("High-shelf cutoff frequency (Hz)", "High-shelf cutoff frequency (Hz)", "High-shelf cutoff frequency", "value", "15e3"),
    ("Specify high-shelf slope from input port", "Specify high-shelf slope from input port", "Specify high-shelf slope from input port", "toggle", "off"),
    ("High-shelf filter slope", "High-shelf filter slope", "High-shelf slope", "value", "1.5"),
    ("Specify high-shelf gain from input port", "Specify high-shelf gain from input port", "Specify high-shelf gain from input port", "toggle", "off"),
    ("High-shelf filter gain (dB)", "High-shelf filter gain (dB)", "High-shelf gain", "value", "0"),
    ("Add lowpass filter", "Add lowpass filter", "Add lowpass filter to equalizer", "toggle", "off"),
    ("Specify lowpass cutoff from input port", "Specify lowpass cutoff from input port", "Specify lowpass cutoff frequency from input port", "toggle", "off"),
    ("Lowpass cutoff frequency (Hz)", "Lowpass cutoff frequency (Hz)", "Lowpass cutoff frequency", "value", "18e3"),
    ("Specify lowpass slope from input port", "Specify lowpass slope from input port", "Specify lowpass slope from input port", "toggle", "off"),
    ("Lowpass filter slope", "Lowpass filter slope", "Lowpass slope", "value", "12"),
    ("Add highpass filter", "Add highpass filter", "Add highpass filter to equalizer", "toggle", "off"),
    ("Specify highpass cutoff from input port", "Specify highpass cutoff from input port", "Specify highpass cutoff frequency from input port", "toggle", "off"),
    ("Highpass cutoff frequency (Hz)", "Highpass cutoff frequency (Hz)", "Highpass cutoff frequency", "value", "20"),
    ("Specify highpass slope from input port", "Specify highpass slope from input port", "Specify highpass slope from input port", "toggle", "off"),
    ("Highpass filter slope", "Highpass filter slope", "Highpass slope", "value", "30"),
    ("Oversample", "Oversample", "Oversample toggle", "toggle", "off"),
    ("Simulate using", "Simulate using", "Specify type of simulation to run", "choice", "Code generation"),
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
    # EQ order：要填值或数据，取实例值或占位符
    _v = _get(values, "EQ order")
    if _v in (None, ''):
        parts.append("Order of individual equalizer bands = 2")
    else:
        parts.append("Order of individual equalizer bands = " + _one(_v))
    # Number of bands：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bands")
    if _v in (None, ''):
        parts.append("Number of equalizer bands = 3")
    else:
        parts.append("Number of equalizer bands = " + _one(_v))
    # Specify frequencies from input port：开关量，if/else 分支
    _v = _get(values, "Specify frequencies from input port")
    if _v is None:
        parts.append("Specify frequencies from input port = off")
    elif _on(_v):
        parts.append("Specify frequencies from input port = on")
    else:
        parts.append("Specify frequencies from input port = off")
    # Frequencies (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequencies (Hz)")
    if _v in (None, ''):
        parts.append("Center frequencies of equalizer bands = [100,181,325]")
    else:
        parts.append("Center frequencies of equalizer bands = " + _one(_v))
    # Specify peak gains from input port：开关量，if/else 分支
    _v = _get(values, "Specify peak gains from input port")
    if _v is None:
        parts.append("Specify peak gains from input port = off")
    elif _on(_v):
        parts.append("Specify peak gains from input port = on")
    else:
        parts.append("Specify peak gains from input port = off")
    # Peak Gains (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Peak Gains (dB)")
    if _v in (None, ''):
        parts.append("Peak or dip filter gains = [0,0,0]")
    else:
        parts.append("Peak or dip filter gains = " + _one(_v))
    # Specify quality factors from input port：开关量，if/else 分支
    _v = _get(values, "Specify quality factors from input port")
    if _v is None:
        parts.append("Specify quality factors from input port = off")
    elif _on(_v):
        parts.append("Specify quality factors from input port = on")
    else:
        parts.append("Specify quality factors from input port = off")
    # Quality factors：要填值或数据，取实例值或占位符
    _v = _get(values, "Quality factors")
    if _v in (None, ''):
        parts.append("Quality factors of equalizer bands = [1.6,1.6,1.6]")
    else:
        parts.append("Quality factors of equalizer bands = " + _one(_v))
    # Inherit sample rate from input：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate from input")
    if _v is None:
        parts.append("Specify sample rate from input port = off")
    elif _on(_v):
        parts.append("Specify sample rate from input port = on")
    else:
        parts.append("Specify sample rate from input port = off")
    # Input sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Input sample rate = 44100")
    else:
        parts.append("Input sample rate = " + _one(_v))
    # Visualize filter response：按钮型，只有帮助说明
    parts.append("Visualize magnitude response of equalizer")
    # Variable name：选择量，按文档取值分支
    _v = _get(values, "Variable name")
    if _v is None:
        parts.append("Variable name of exported filter = myFilt")
    elif _same(_v, "myFilt"):
        parts.append("Variable name of exported filter = myFilt")
    elif _same(_v, "valid variable name"):
        parts.append("Variable name of exported filter = valid variable name")
    else:
        parts.append("Variable name of exported filter = " + _one(_v))
    # Overwrite variable if it already exists：开关量，if/else 分支
    _v = _get(values, "Overwrite variable if it already exists")
    if _v is None:
        parts.append("Overwrite variable if it already exists = on")
    elif _on(_v):
        parts.append("Overwrite variable if it already exists = on")
    else:
        parts.append("Overwrite variable if it already exists = off")
    # Export filter to workspace：按钮型，只有帮助说明
    parts.append("Export filter to workspace")
    # Add low-shelf filter：开关量，if/else 分支
    _v = _get(values, "Add low-shelf filter")
    if _v is None:
        parts.append("Add low-shelf filter to equalizer = off")
    elif _on(_v):
        parts.append("Add low-shelf filter to equalizer = on")
    else:
        parts.append("Add low-shelf filter to equalizer = off")
    # Specify low-shelf cutoff from input port：开关量，if/else 分支
    _v = _get(values, "Specify low-shelf cutoff from input port")
    if _v is None:
        parts.append("Specify low-shelf cutoff frequency from input port = off")
    elif _on(_v):
        parts.append("Specify low-shelf cutoff frequency from input port = on")
    else:
        parts.append("Specify low-shelf cutoff frequency from input port = off")
    # Low-shelf cutoff frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Low-shelf cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("Low-shelf cutoff frequency = 200")
    else:
        parts.append("Low-shelf cutoff frequency = " + _one(_v))
    # Specify low-shelf slope from input port：开关量，if/else 分支
    _v = _get(values, "Specify low-shelf slope from input port")
    if _v is None:
        parts.append("Specify low-shelf slope = off")
    elif _on(_v):
        parts.append("Specify low-shelf slope = on")
    else:
        parts.append("Specify low-shelf slope = off")
    # Low-shelf filter slope：要填值或数据，取实例值或占位符
    _v = _get(values, "Low-shelf filter slope")
    if _v in (None, ''):
        parts.append("Low-shelf slope = 1.5")
    else:
        parts.append("Low-shelf slope = " + _one(_v))
    # Specify low-shelf gain from input port：开关量，if/else 分支
    _v = _get(values, "Specify low-shelf gain from input port")
    if _v is None:
        parts.append("Specify low-shelf gain from input port = off")
    elif _on(_v):
        parts.append("Specify low-shelf gain from input port = on")
    else:
        parts.append("Specify low-shelf gain from input port = off")
    # Low-shelf filter gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Low-shelf filter gain (dB)")
    if _v in (None, ''):
        parts.append("Low-shelf gain = 0")
    else:
        parts.append("Low-shelf gain = " + _one(_v))
    # Add high-shelf filter：开关量，if/else 分支
    _v = _get(values, "Add high-shelf filter")
    if _v is None:
        parts.append("Add high-shelf filter to equalizer = off")
    elif _on(_v):
        parts.append("Add high-shelf filter to equalizer = on")
    else:
        parts.append("Add high-shelf filter to equalizer = off")
    # Specify high-shelf cutoff from input port：开关量，if/else 分支
    _v = _get(values, "Specify high-shelf cutoff from input port")
    if _v is None:
        parts.append("Specify high-shelf cutoff frequency from input port = off")
    elif _on(_v):
        parts.append("Specify high-shelf cutoff frequency from input port = on")
    else:
        parts.append("Specify high-shelf cutoff frequency from input port = off")
    # High-shelf cutoff frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "High-shelf cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("High-shelf cutoff frequency = 15e3")
    else:
        parts.append("High-shelf cutoff frequency = " + _one(_v))
    # Specify high-shelf slope from input port：开关量，if/else 分支
    _v = _get(values, "Specify high-shelf slope from input port")
    if _v is None:
        parts.append("Specify high-shelf slope from input port = off")
    elif _on(_v):
        parts.append("Specify high-shelf slope from input port = on")
    else:
        parts.append("Specify high-shelf slope from input port = off")
    # High-shelf filter slope：要填值或数据，取实例值或占位符
    _v = _get(values, "High-shelf filter slope")
    if _v in (None, ''):
        parts.append("High-shelf slope = 1.5")
    else:
        parts.append("High-shelf slope = " + _one(_v))
    # Specify high-shelf gain from input port：开关量，if/else 分支
    _v = _get(values, "Specify high-shelf gain from input port")
    if _v is None:
        parts.append("Specify high-shelf gain from input port = off")
    elif _on(_v):
        parts.append("Specify high-shelf gain from input port = on")
    else:
        parts.append("Specify high-shelf gain from input port = off")
    # High-shelf filter gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "High-shelf filter gain (dB)")
    if _v in (None, ''):
        parts.append("High-shelf gain = 0")
    else:
        parts.append("High-shelf gain = " + _one(_v))
    # Add lowpass filter：开关量，if/else 分支
    _v = _get(values, "Add lowpass filter")
    if _v is None:
        parts.append("Add lowpass filter to equalizer = off")
    elif _on(_v):
        parts.append("Add lowpass filter to equalizer = on")
    else:
        parts.append("Add lowpass filter to equalizer = off")
    # Specify lowpass cutoff from input port：开关量，if/else 分支
    _v = _get(values, "Specify lowpass cutoff from input port")
    if _v is None:
        parts.append("Specify lowpass cutoff frequency from input port = off")
    elif _on(_v):
        parts.append("Specify lowpass cutoff frequency from input port = on")
    else:
        parts.append("Specify lowpass cutoff frequency from input port = off")
    # Lowpass cutoff frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lowpass cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("Lowpass cutoff frequency = 18e3")
    else:
        parts.append("Lowpass cutoff frequency = " + _one(_v))
    # Specify lowpass slope from input port：开关量，if/else 分支
    _v = _get(values, "Specify lowpass slope from input port")
    if _v is None:
        parts.append("Specify lowpass slope from input port = off")
    elif _on(_v):
        parts.append("Specify lowpass slope from input port = on")
    else:
        parts.append("Specify lowpass slope from input port = off")
    # Lowpass filter slope：要填值或数据，取实例值或占位符
    _v = _get(values, "Lowpass filter slope")
    if _v in (None, ''):
        parts.append("Lowpass slope = 12")
    else:
        parts.append("Lowpass slope = " + _one(_v))
    # Add highpass filter：开关量，if/else 分支
    _v = _get(values, "Add highpass filter")
    if _v is None:
        parts.append("Add highpass filter to equalizer = off")
    elif _on(_v):
        parts.append("Add highpass filter to equalizer = on")
    else:
        parts.append("Add highpass filter to equalizer = off")
    # Specify highpass cutoff from input port：开关量，if/else 分支
    _v = _get(values, "Specify highpass cutoff from input port")
    if _v is None:
        parts.append("Specify highpass cutoff frequency from input port = off")
    elif _on(_v):
        parts.append("Specify highpass cutoff frequency from input port = on")
    else:
        parts.append("Specify highpass cutoff frequency from input port = off")
    # Highpass cutoff frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Highpass cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("Highpass cutoff frequency = 20")
    else:
        parts.append("Highpass cutoff frequency = " + _one(_v))
    # Specify highpass slope from input port：开关量，if/else 分支
    _v = _get(values, "Specify highpass slope from input port")
    if _v is None:
        parts.append("Specify highpass slope from input port = off")
    elif _on(_v):
        parts.append("Specify highpass slope from input port = on")
    else:
        parts.append("Specify highpass slope from input port = off")
    # Highpass filter slope：要填值或数据，取实例值或占位符
    _v = _get(values, "Highpass filter slope")
    if _v in (None, ''):
        parts.append("Highpass slope = 30")
    else:
        parts.append("Highpass slope = " + _one(_v))
    # Oversample：开关量，if/else 分支
    _v = _get(values, "Oversample")
    if _v is None:
        parts.append("Oversample toggle = off")
    elif _on(_v):
        parts.append("Oversample toggle = on")
    else:
        parts.append("Oversample toggle = off")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Specify type of simulation to run = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("Specify type of simulation to run = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("Specify type of simulation to run = Interpreted execution")
    else:
        parts.append("Specify type of simulation to run = " + _one(_v))

