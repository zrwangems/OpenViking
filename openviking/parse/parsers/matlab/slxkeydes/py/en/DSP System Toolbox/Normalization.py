# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Math Functions/Math Operations/Normalization.md
"""块描述：Normalization（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Normalization"
TITLE = "Normalization"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Math Functions/Math Operations/Normalization.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Perform vector normalization along rows, columns, or specified dimension"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Normalization block independently normalizes each row, column, or vector of the specified dimension of the input using the Squared 2-norm or the 2-norm methods."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "Input signal scalar | vector | matrix | N -D array"),
    ("Output", "output", "Normalization output scalar | vector | matrix | N -D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Norm", "Norm", "Normalization type", "choice", "Squared 2-norm"),
    ("Normalization bias", "Normalization bias", "Normalization bias", "value", "1e-10"),
    ("Normalize over", "Normalize over", "Dimension over which to normalize", "choice", "Each column"),
    ("Dimension", "Dimension", "Specify dimension", "value", "1"),
    ("Rounding mode", "Rounding mode", "Rounding mode", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Saturate on integer overflow", "toggle", "off"),
    ("Product output", "Product output", "Product output data type", "choice", "Inherit: Same as input"),
    ("Accumulator", "Accumulator", "Accumulator data type", "choice", "Inherit: Same as product output"),
    ("Output", "Output", "Output data type", "choice", "Inherit: Same as product output"),
    ("Output Minimum", "Output Minimum", "Output Minimum", "value", "[]"),
    ("Output Maximum", "Output Maximum", "Output Maximum", "value", "[]"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "Prevent fixed-point tools from overriding data types", "toggle", "off"),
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
    # Norm：选择量，按文档取值分支
    _v = _get(values, "Norm")
    if _v is None:
        parts.append("Normalization type = Squared 2-norm")
    elif _same(_v, "Squared 2-norm"):
        parts.append("Normalization type = Squared 2-norm")
    elif _same(_v, "2-norm"):
        parts.append("Normalization type = 2-norm")
    else:
        parts.append("Normalization type = " + _one(_v))
    # Normalization bias：要填值或数据，取实例值或占位符
    _v = _get(values, "Normalization bias")
    if _v in (None, ''):
        parts.append("Normalization bias = 1e-10")
    else:
        parts.append("Normalization bias = " + _one(_v))
    # Normalize over：选择量，按文档取值分支
    _v = _get(values, "Normalize over")
    if _v is None:
        parts.append("Dimension over which to normalize = Each column")
    elif _same(_v, "Each column"):
        parts.append("Dimension over which to normalize = Each column")
    elif _same(_v, "Each row"):
        parts.append("Dimension over which to normalize = Each row")
    elif _same(_v, "Specified dimension"):
        parts.append("Dimension over which to normalize = Specified dimension")
    else:
        parts.append("Dimension over which to normalize = " + _one(_v))
    # Dimension：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimension")
    if _v in (None, ''):
        parts.append("Specify dimension = 1")
    else:
        parts.append("Specify dimension = " + _one(_v))
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode = Floor")
    else:
        parts.append("Rounding mode = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Saturate on integer overflow = off")
    elif _on(_v):
        parts.append("Saturate on integer overflow = on")
    else:
        parts.append("Saturate on integer overflow = off")
    # Product output：选择量，按文档取值分支
    _v = _get(values, "Product output")
    if _v is None:
        parts.append("Product output data type = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Product output data type = Inherit: Same as input")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("Product output data type = fixdt([],16,0)")
    else:
        parts.append("Product output data type = " + _one(_v))
    # Accumulator：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("Accumulator data type = Inherit: Same as product output")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("Accumulator data type = Inherit: Same as product output")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Accumulator data type = Inherit: Same as input")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("Accumulator data type = fixdt([],16,0)")
    else:
        parts.append("Accumulator data type = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("Output data type = Inherit: Same as product output")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("Output data type = Inherit: Same as product output")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Output data type = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("Output data type = Inherit: Same as accumulator")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("Output data type = fixdt([],16,0)")
    else:
        parts.append("Output data type = " + _one(_v))
    # Output Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Minimum")
    if _v in (None, ''):
        parts.append("Output Minimum = []")
    else:
        parts.append("Output Minimum = " + _one(_v))
    # Output Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Maximum")
    if _v in (None, ''):
        parts.append("Output Maximum = []")
    else:
        parts.append("Output Maximum = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")

