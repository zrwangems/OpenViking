# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox/Equalizers/OFDM_Equalizer.md
"""块描述：OFDM Equalizer（Communications Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "OFDM Equalizer"
TITLE = "OFDM Equalizer"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox/Equalizers/OFDM_Equalizer.md",
    "Wireless HDL Toolbox/Modulation/OFDM_Equalizer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Equalize OFDM modulated signals"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The OFDM Equalizer block performs frequency-domain equalization to recover OFDM modulated symbols transmitted through a channel. This icon shows the block with all ports enabled."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("in", "input", "Input signal 3-D array | 2-D array"),
    ("hEst", "input", "Channel estimate 3-D array"),
    ("noiseVar", "input", "Noise variance 0 | nonnegative scalar"),
    ("out", "output", "Equalized symbols 3-D array | 2-D array"),
    ("csi", "output", "Soft channel state information matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Multidimensional Signals", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Data format", "Data format", "Format of signals", "choice", "3-D"),
    ("Algorithm", "Algorithm", "Equalization algorithm", "choice", "Minimum mean squared error"),
    ("Noise variance source", "Noise variance source", "Source of noise variance", "choice", "Input port"),
    ("Noise variance", "Noise variance", "Noise variance", "value", "0"),
    ("Output soft channel state information", "Output soft channel state information", "Enable soft channel state information output", "toggle", "off"),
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
    # Data format：选择量，按文档取值分支
    _v = _get(values, "Data format")
    if _v is None:
        parts.append("Format of signals = 3-D")
    elif _same(_v, "3-D"):
        parts.append("Format of signals = 3-D")
    elif _same(_v, "2-D"):
        parts.append("Format of signals = 2-D")
    else:
        parts.append("Format of signals = " + _one(_v))
    # Algorithm：选择量，按文档取值分支
    _v = _get(values, "Algorithm")
    if _v is None:
        parts.append("Equalization algorithm = Minimum mean squared error")
    elif _same(_v, "Minimum mean squared error"):
        parts.append("Equalization algorithm = Minimum mean squared error")
    elif _same(_v, "Zero-forcing"):
        parts.append("Equalization algorithm = Zero-forcing")
    else:
        parts.append("Equalization algorithm = " + _one(_v))
    # Noise variance source：选择量，按文档取值分支
    _v = _get(values, "Noise variance source")
    if _v is None:
        parts.append("Source of noise variance = Input port")
    elif _same(_v, "Input port"):
        parts.append("Source of noise variance = Input port")
    elif _same(_v, "Property"):
        parts.append("Source of noise variance = Property")
    else:
        parts.append("Source of noise variance = " + _one(_v))
    # Noise variance：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise variance")
    if _v in (None, ''):
        parts.append("Noise variance = 0")
    else:
        parts.append("Noise variance = " + _one(_v))
    # Output soft channel state information：开关量，if/else 分支
    _v = _get(values, "Output soft channel state information")
    if _v is None:
        parts.append("Enable soft channel state information output = off")
    elif _on(_v):
        parts.append("Enable soft channel state information output = on")
    else:
        parts.append("Enable soft channel state information output = off")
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

