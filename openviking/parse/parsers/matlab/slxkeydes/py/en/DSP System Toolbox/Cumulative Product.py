# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Math Functions/Math Operations/Cumulative_Product.md
"""块描述：Cumulative Product（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Cumulative Product"
TITLE = "Cumulative Product"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Math Functions/Math Operations/Cumulative_Product.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Cumulative product of channel, column, or row elements"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Cumulative Product block computes the cumulative product along the specified dimension of the input or across time (running product)."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "Input signal vector | matrix"),
    ("Rst", "input", "Reset port scalar"),
    ("Out", "output", "Cumulative product vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Multiply input along", "Multiply input along", "Dimension to multiply input along Channels", "choice", "(running product)"),
    ("Input processing", "Input processing", "Input processing Columns as channels", "choice", "(frame based)"),
    ("Reset port", "Reset port", "Reset type", "choice", "None"),
    ("Rounding mode", "Rounding mode", "Rounding mode", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Saturate on integer overflow", "toggle", "off"),
    ("Intermediate product", "Intermediate product", "Intermediate product", "choice", "Inherit: Same as input"),
    ("Product output", "Product output", "Product output", "choice", "Inherit: Same as input"),
    ("Accumulator", "Accumulator", "Accumulator", "choice", "Inherit: Same as input"),
    ("Output", "Output", "Output", "choice", "Inherit: Same as input"),
    ("Output Minimum", "Output Minimum", "Minimum []", "value", None),
    ("Output Maximum", "Output Maximum", "Maximum []", "value", None),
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
    # Multiply input along：选择量，按文档取值分支
    _v = _get(values, "Multiply input along")
    if _v is None:
        parts.append("Dimension to multiply input along Channels = (running product)")
    elif _same(_v, "(running product)"):
        parts.append("Dimension to multiply input along Channels = (running product)")
    elif _same(_v, "Columns"):
        parts.append("Dimension to multiply input along Channels = Columns")
    elif _same(_v, "Rows"):
        parts.append("Dimension to multiply input along Channels = Rows")
    else:
        parts.append("Dimension to multiply input along Channels = " + _one(_v))
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("Input processing Columns as channels = (frame based)")
    elif _same(_v, "(frame based)"):
        parts.append("Input processing Columns as channels = (frame based)")
    elif _same(_v, "Elements as channels (sample based)"):
        parts.append("Input processing Columns as channels = Elements as channels (sample based)")
    else:
        parts.append("Input processing Columns as channels = " + _one(_v))
    # Reset port：选择量，按文档取值分支
    _v = _get(values, "Reset port")
    if _v is None:
        parts.append("Reset type = None")
    elif _same(_v, "None"):
        parts.append("Reset type = None")
    elif _same(_v, "Rising edge"):
        parts.append("Reset type = Rising edge")
    elif _same(_v, "Falling edge"):
        parts.append("Reset type = Falling edge")
    elif _same(_v, "Either edge"):
        parts.append("Reset type = Either edge")
    elif _same(_v, "Non-zero sample"):
        parts.append("Reset type = Non-zero sample")
    else:
        parts.append("Reset type = " + _one(_v))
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
    # Intermediate product：选择量，按文档取值分支
    _v = _get(values, "Intermediate product")
    if _v is None:
        parts.append("Intermediate product = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Intermediate product = Inherit: Same as input")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("Intermediate product = fixdt([],16,0)")
    else:
        parts.append("Intermediate product = " + _one(_v))
    # Product output：选择量，按文档取值分支
    _v = _get(values, "Product output")
    if _v is None:
        parts.append("Product output = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Product output = Inherit: Same as input")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("Product output = fixdt([],16,0)")
    else:
        parts.append("Product output = " + _one(_v))
    # Accumulator：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("Accumulator = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Accumulator = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("Accumulator = Inherit: Same as product output")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("Accumulator = fixdt([],16,0)")
    else:
        parts.append("Accumulator = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("Output = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Output = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("Output = Inherit: Same as product output")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("Output = fixdt([],16,0)")
    else:
        parts.append("Output = " + _one(_v))
    # Output Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Minimum")
    if _v not in (None, ''):
        parts.append("Minimum [] = " + _one(_v))
    # Output Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Maximum")
    if _v not in (None, ''):
        parts.append("Maximum [] = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")

