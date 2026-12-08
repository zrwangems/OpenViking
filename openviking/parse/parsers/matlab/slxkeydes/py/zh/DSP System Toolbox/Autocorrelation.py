# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Statistics/Autocorrelation.md
"""块描述：Autocorrelation（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Autocorrelation"
TITLE = "Autocorrelation"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Statistics/Autocorrelation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "N 维数组的自相关"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Autocorrelation 模块沿 N 维输入数组的第一个维度计算自相关。计算可以在时域或频域中完成。您可以通过 Computation domain 参数指定域。在时域中，输入信号与其时间反转的复共轭进行卷积。在频域中，该模块通过对输入信号进行傅里叶变换、将傅里叶变换与其共轭相乘，并计算乘积的逆傅里叶变换来计算自相关。在此域中，根据输入长度，该模块可能需要更少的计算量。有关这两种计算方法的信息，请参阅算法。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "数据输入 vector | matrix | N -D array"),
    ("Port_1", "output", "自相关输出 vector | matrix | N -D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Compute all non-negative lags", "Compute all non-negative lags", "在所有非负滞后上计算自相关", "toggle", "on"),
    ("Maximum non-negative lag (less than input length)", "Maximum non-negative lag (less than input length)", "最大正滞后", "value", "1"),
    ("Scaling", "Scaling", "输出的缩放", "choice", "None"),
    ("Computation domain", "Computation domain", "模块计算自相关的域", "choice", "Time"),
    ("Rounding mode", "Rounding mode", "舍入运算的方法", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "溢出操作的方法", "toggle", "off"),
    ("Product output", "Product output", "乘积输出数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Accumulator", "Accumulator", "累加器数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Output", "Output", "输出数据类型", "choice", "Inherit: Same as accumulator"),
    ("Output Minimum", "Output Minimum", "模块可以输出的最小值", "value", "[]"),
    ("Output Maximum", "Output Maximum", "模块可以输出的最大值", "value", "[]"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "防止定点工具覆盖数据类型", "toggle", "off"),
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
        parts.append("在所有非负滞后上计算自相关 = 开")
    elif _on(_v):
        parts.append("在所有非负滞后上计算自相关 = 开")
    else:
        parts.append("在所有非负滞后上计算自相关 = 关")
    # Maximum non-negative lag (less than input length)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum non-negative lag (less than input length)")
    if _v in (None, ''):
        parts.append("最大正滞后 = 1")
    else:
        parts.append("最大正滞后 = " + _one(_v))
    # Scaling：选择量，按文档取值分支
    _v = _get(values, "Scaling")
    if _v is None:
        parts.append("输出的缩放 = None")
    elif _same(_v, "None"):
        parts.append("输出的缩放 = None")
    elif _same(_v, "Biased"):
        parts.append("输出的缩放 = Biased")
    elif _same(_v, "Unbiased"):
        parts.append("输出的缩放 = Unbiased")
    elif _same(_v, "Unity at zero-lag"):
        parts.append("输出的缩放 = Unity at zero-lag")
    else:
        parts.append("输出的缩放 = " + _one(_v))
    # Computation domain：选择量，按文档取值分支
    _v = _get(values, "Computation domain")
    if _v is None:
        parts.append("模块计算自相关的域 = Time")
    elif _same(_v, "Time"):
        parts.append("模块计算自相关的域 = Time")
    elif _same(_v, "Frequency"):
        parts.append("模块计算自相关的域 = Frequency")
    else:
        parts.append("模块计算自相关的域 = " + _one(_v))
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("舍入运算的方法 = Floor")
    else:
        parts.append("舍入运算的方法 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("溢出操作的方法 = 关")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")
    # Product output：选择量，按文档取值分支
    _v = _get(values, "Product output")
    if _v is None:
        parts.append("乘积输出数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("乘积输出数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("乘积输出数据类型 = Inherit: Same as input")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("乘积输出数据类型 = fixdt([],16,0)")
    else:
        parts.append("乘积输出数据类型 = " + _one(_v))
    # Accumulator：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("累加器数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("累加器数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("累加器数据类型 = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("累加器数据类型 = Inherit: Same as product output")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("累加器数据类型 = fixdt([],16,0)")
    else:
        parts.append("累加器数据类型 = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("输出数据类型 = Inherit: Same as accumulator")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("输出数据类型 = Inherit: Same as accumulator")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("输出数据类型 = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("输出数据类型 = Inherit: Same as product output")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("输出数据类型 = fixdt([],16,0)")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # Output Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Minimum")
    if _v in (None, ''):
        parts.append("模块可以输出的最小值 = []")
    else:
        parts.append("模块可以输出的最小值 = " + _one(_v))
    # Output Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Maximum")
    if _v in (None, ''):
        parts.append("模块可以输出的最大值 = []")
    else:
        parts.append("模块可以输出的最大值 = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型 = 关")

