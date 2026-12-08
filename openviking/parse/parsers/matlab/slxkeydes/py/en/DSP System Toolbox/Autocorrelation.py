# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Statistics/Autocorrelation.md
"""块描述：Autocorrelation（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Autocorrelation"
TITLE = "Autocorrelation"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Statistics/Autocorrelation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Autocorrelation of N -D array"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Autocorrelation block computes the autocorrelation along the first dimension of an N-D input array. The computation can be done in the time domain or frequency domain."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Data input vector | matrix | N -D array"),
    ("Port_1", "output", "Autocorrelated output vector | matrix | N -D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Compute all non-negative lags", "Compute all non-negative lags", "Compute autocorrelation over all nonnegative lags", "toggle", "on"),
    ("Maximum non-negative lag (less than input length)", "Maximum non-negative lag (less than input length)", "Maximum positive lag", "value", "1"),
    ("Scaling", "Scaling", "Scaling of the output", "choice", "None"),
    ("Computation domain", "Computation domain", "Domain in which the block computes the autocorrelation", "choice", "Time"),
    ("Rounding mode", "Rounding mode", "Method of rounding operation", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
    ("Product output", "Product output", "Product output data type", "choice", "Inherit: Inherit via internal rule"),
    ("Accumulator", "Accumulator", "Accumulator data type", "choice", "Inherit: Inherit via internal rule"),
    ("Output", "Output", "Output data type", "choice", "Inherit: Same as accumulator"),
    ("Output Minimum", "Output Minimum", "Minimum value the block can output", "value", "[]"),
    ("Output Maximum", "Output Maximum", "Maximum value block can output", "value", "[]"),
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
    # Compute all non-negative lags：开关量，if/else 分支
    _v = _get(values, "Compute all non-negative lags")
    if _v is None:
        parts.append("Compute autocorrelation over all nonnegative lags = on")
    elif _on(_v):
        parts.append("Compute autocorrelation over all nonnegative lags = on")
    else:
        parts.append("Compute autocorrelation over all nonnegative lags = off")
    # Maximum non-negative lag (less than input length)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum non-negative lag (less than input length)")
    if _v in (None, ''):
        parts.append("Maximum positive lag = 1")
    else:
        parts.append("Maximum positive lag = " + _one(_v))
    # Scaling：选择量，按文档取值分支
    _v = _get(values, "Scaling")
    if _v is None:
        parts.append("Scaling of the output = None")
    elif _same(_v, "None"):
        parts.append("Scaling of the output = None")
    elif _same(_v, "Biased"):
        parts.append("Scaling of the output = Biased")
    elif _same(_v, "Unbiased"):
        parts.append("Scaling of the output = Unbiased")
    elif _same(_v, "Unity at zero-lag"):
        parts.append("Scaling of the output = Unity at zero-lag")
    else:
        parts.append("Scaling of the output = " + _one(_v))
    # Computation domain：选择量，按文档取值分支
    _v = _get(values, "Computation domain")
    if _v is None:
        parts.append("Domain in which the block computes the autocorrelation = Time")
    elif _same(_v, "Time"):
        parts.append("Domain in which the block computes the autocorrelation = Time")
    elif _same(_v, "Frequency"):
        parts.append("Domain in which the block computes the autocorrelation = Frequency")
    else:
        parts.append("Domain in which the block computes the autocorrelation = " + _one(_v))
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("Method of rounding operation = Floor")
    else:
        parts.append("Method of rounding operation = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Method of overflow action = off")
    elif _on(_v):
        parts.append("Method of overflow action = on")
    else:
        parts.append("Method of overflow action = off")
    # Product output：选择量，按文档取值分支
    _v = _get(values, "Product output")
    if _v is None:
        parts.append("Product output data type = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Product output data type = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Product output data type = Inherit: Same as input")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("Product output data type = fixdt([],16,0)")
    else:
        parts.append("Product output data type = " + _one(_v))
    # Accumulator：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("Accumulator data type = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Accumulator data type = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Accumulator data type = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("Accumulator data type = Inherit: Same as product output")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("Accumulator data type = fixdt([],16,0)")
    else:
        parts.append("Accumulator data type = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("Output data type = Inherit: Same as accumulator")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("Output data type = Inherit: Same as accumulator")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Output data type = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("Output data type = Inherit: Same as product output")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("Output data type = fixdt([],16,0)")
    else:
        parts.append("Output data type = " + _one(_v))
    # Output Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Minimum")
    if _v in (None, ''):
        parts.append("Minimum value the block can output = []")
    else:
        parts.append("Minimum value the block can output = " + _one(_v))
    # Output Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Maximum")
    if _v in (None, ''):
        parts.append("Maximum value block can output = []")
    else:
        parts.append("Maximum value block can output = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")

