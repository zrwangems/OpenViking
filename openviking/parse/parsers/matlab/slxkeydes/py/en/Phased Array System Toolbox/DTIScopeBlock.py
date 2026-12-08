# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Phased Array System Toolbox/Sinks/Doppler_Time_Intensity_Scope.md
"""块描述：DTIScopeBlock（Phased Array System Toolbox，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DTIScopeBlock"
TITLE = "Doppler-Time Intensity Scope"
TOOLBOX = "Phased Array System Toolbox"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Sinks/Doppler_Time_Intensity_Scope.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Doppler-time intensity scope"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Doppler-Time Intensity Scope block creates a scrolling display of Doppler response intensities as a function of time. The input consists of Doppler responses for a pulse or FMCW signal."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "Input data real-valued length- M vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Doppler Output", "Doppler Output", "Doppler output domain", "choice", "'Frequency'"),
    ("Propagation Speed (m/s)", "Propagation Speed (m/s)", "Signal propagation speed", "value", "physconst(\"LightSpeed\")"),
    ("Doppler Offset (Hz)", "Doppler Offset (Hz)", "Doppler axis offset", "value", "0.0"),
    ("Time Span (s)", "Time Span (s)", "Time span of display", "value", "0.100"),
    ("Operating Frequency (Hz)", "Operating Frequency (Hz)", "Operating frequency", "value", "300e6"),
    ("Doppler Resolution (Hz)", "Doppler Resolution (Hz)", "Doppler interval between samples", "value", "1.0"),
    ("Time Resolution (s)", "Time Resolution (s)", "Time difference between rows", "value", "0.001"),
    ("Show Grid", "Show Grid", "Show Cartesian grid overlay", "toggle", "on"),
    ("Show Ticks", "Show Ticks", "Show tick value labels", "toggle", "on"),
    ("Time Label", "Time Label", "Time axis label", "choice", "'Time (s)'"),
    ("Colorbar Label", "Colorbar Label", "Color bar label", "choice", "'dB'"),
    ("Title", "Title", "Window title", "choice", "'Doppler vs. Time'"),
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
    # Doppler Output：选择量，按文档取值分支
    _v = _get(values, "Doppler Output")
    if _v is None:
        parts.append("Doppler output domain = 'Frequency'")
    elif _same(_v, "'Frequency'"):
        parts.append("Doppler output domain = 'Frequency'")
    elif _same(_v, "'Speed'"):
        parts.append("Doppler output domain = 'Speed'")
    else:
        parts.append("Doppler output domain = " + _one(_v))
    # Propagation Speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Propagation Speed (m/s)")
    if _v in (None, ''):
        parts.append("Signal propagation speed = physconst(\"LightSpeed\")")
    else:
        parts.append("Signal propagation speed = " + _one(_v))
    # Doppler Offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Doppler Offset (Hz)")
    if _v in (None, ''):
        parts.append("Doppler axis offset = 0.0")
    else:
        parts.append("Doppler axis offset = " + _one(_v))
    # Time Span (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time Span (s)")
    if _v in (None, ''):
        parts.append("Time span of display = 0.100")
    else:
        parts.append("Time span of display = " + _one(_v))
    # Operating Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating Frequency (Hz)")
    if _v in (None, ''):
        parts.append("Operating frequency = 300e6")
    else:
        parts.append("Operating frequency = " + _one(_v))
    # Doppler Resolution (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Doppler Resolution (Hz)")
    if _v in (None, ''):
        parts.append("Doppler interval between samples = 1.0")
    else:
        parts.append("Doppler interval between samples = " + _one(_v))
    # Time Resolution (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time Resolution (s)")
    if _v in (None, ''):
        parts.append("Time difference between rows = 0.001")
    else:
        parts.append("Time difference between rows = " + _one(_v))
    # Show Grid：开关量，if/else 分支
    _v = _get(values, "Show Grid")
    if _v is None:
        parts.append("Show Cartesian grid overlay = on")
    elif _on(_v):
        parts.append("Show Cartesian grid overlay = on")
    else:
        parts.append("Show Cartesian grid overlay = off")
    # Show Ticks：开关量，if/else 分支
    _v = _get(values, "Show Ticks")
    if _v is None:
        parts.append("Show tick value labels = on")
    elif _on(_v):
        parts.append("Show tick value labels = on")
    else:
        parts.append("Show tick value labels = off")
    # Time Label：选择量，按文档取值分支
    _v = _get(values, "Time Label")
    if _v is None:
        parts.append("Time axis label = 'Time (s)'")
    elif _same(_v, "'Time (s)'"):
        parts.append("Time axis label = 'Time (s)'")
    elif _same(_v, "string"):
        parts.append("Time axis label = string")
    else:
        parts.append("Time axis label = " + _one(_v))
    # Colorbar Label：选择量，按文档取值分支
    _v = _get(values, "Colorbar Label")
    if _v is None:
        parts.append("Color bar label = 'dB'")
    elif _same(_v, "'dB'"):
        parts.append("Color bar label = 'dB'")
    elif _same(_v, "string"):
        parts.append("Color bar label = string")
    else:
        parts.append("Color bar label = " + _one(_v))
    # Title：选择量，按文档取值分支
    _v = _get(values, "Title")
    if _v is None:
        parts.append("Window title = 'Doppler vs. Time'")
    elif _same(_v, "'Doppler vs. Time'"):
        parts.append("Window title = 'Doppler vs. Time'")
    elif _same(_v, "string"):
        parts.append("Window title = string")
    else:
        parts.append("Window title = " + _one(_v))

