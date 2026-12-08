# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Audio Toolbox/Filters/Graphic_EQ.md
"""块描述：audio.simulink.GraphicEQ（Audio Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "audio.simulink.GraphicEQ"
TITLE = "Graphic EQ"
TOOLBOX = "Audio Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Audio Toolbox/Filters/Graphic_EQ.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Standards-based graphic equalizer"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Graphic EQ block implements a graphic equalizer that can tune the gain on individual octave or fractional octave bands. The block filters the data independently across each input channel over time using the filter specifications."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal matrix | 1-D vector"),
    ("Port_1", "output", "Output signal matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("EQ Order", "EQ Order", "Order of individual equalizer bands", "value", "2"),
    ("Bandwidth", "Bandwidth", "Filter bandwidth", "choice", "(octaves) 1 octave"),
    ("Structure", "Structure", "Type of implementation", "choice", "Cascade"),
    ("Gains", "Gains", "Gain of each octave or fractional octave band", "value", "(dB) 0"),
    ("Variable name", "Variable name", "Variable name of exported filter", "choice", "myFilt"),
    ("Overwrite variable if it already exists", "Overwrite variable if it already exists", "Overwrite variable if it already exists", "toggle", "on"),
    ("Export filter to workspace", "Export filter to workspace", "Export filter to workspace button", "action", None),
    ("Inherit sample rate from input", "Inherit sample rate from input", "Specify source of input sample rate", "toggle", "off"),
    ("Input sample rate (Hz)", "Input sample rate (Hz)", "Sample rate of input", "value", "44100"),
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
    # EQ Order：要填值或数据，取实例值或占位符
    _v = _get(values, "EQ Order")
    if _v in (None, ''):
        parts.append("Order of individual equalizer bands = 2")
    else:
        parts.append("Order of individual equalizer bands = " + _one(_v))
    # Bandwidth：选择量，按文档取值分支
    _v = _get(values, "Bandwidth")
    if _v is None:
        parts.append("Filter bandwidth = (octaves) 1 octave")
    elif _same(_v, "(octaves) 1 octave"):
        parts.append("Filter bandwidth = (octaves) 1 octave")
    elif _same(_v, "2/3 octave"):
        parts.append("Filter bandwidth = 2/3 octave")
    elif _same(_v, "1/3 octave"):
        parts.append("Filter bandwidth = 1/3 octave")
    else:
        parts.append("Filter bandwidth = " + _one(_v))
    # Structure：选择量，按文档取值分支
    _v = _get(values, "Structure")
    if _v is None:
        parts.append("Type of implementation = Cascade")
    elif _same(_v, "Cascade"):
        parts.append("Type of implementation = Cascade")
    elif _same(_v, "Parallel"):
        parts.append("Type of implementation = Parallel")
    else:
        parts.append("Type of implementation = " + _one(_v))
    # Gains：要填值或数据，取实例值或占位符
    _v = _get(values, "Gains")
    if _v in (None, ''):
        parts.append("Gain of each octave or fractional octave band = (dB) 0")
    else:
        parts.append("Gain of each octave or fractional octave band = " + _one(_v))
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
    # Inherit sample rate from input：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate from input")
    if _v is None:
        parts.append("Specify source of input sample rate = off")
    elif _on(_v):
        parts.append("Specify source of input sample rate = on")
    else:
        parts.append("Specify source of input sample rate = off")
    # Input sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Sample rate of input = 44100")
    else:
        parts.append("Sample rate of input = " + _one(_v))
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

