# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP HDL Toolbox/Filtering/Channelizer.md
"""块描述：Channelizer（DSP HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Channelizer"
TITLE = "Channelizer"
TOOLBOX = "DSP HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP HDL Toolbox/Filtering/Channelizer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "多相滤波器组和快速傅里叶变换"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Channelizer 模块将宽带输入信号分离为多个窄带输出信号。它为流式数据应用提供硬件速度和面积优化。该模块接受实数或复数数据的标量或向量输入，提供硬件友好的控制信号，并具有可选的输出帧控制信号。使用向量输入，可以实现每秒千兆采样 (GSPS) 吞吐量，也称为超采样率。该模块实现多相滤波器，每个输入向量元素对应一个子滤波器。硬件实现将这些子滤波器交织，从而使每个滤波器乘法器共享 (FFT Length / Input Size) 次。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "输入数据 scalar or column vector of real or complex values"),
    ("valid", "input", "指示有效的输入数据 scalar"),
    ("reset", "input", "清除内部状态 scalar"),
    ("data", "output", "频率通道输出数据 vector"),
    ("valid", "output", "指示有效的输出数据 scalar"),
    ("start", "output", "指示输出帧的首个有效周期 scalar"),
    ("end", "output", "指示输出帧的最后一个有效周期 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Filter coefficients", "Filter coefficients", "多相滤波器系数", "value", "[ -0.032, 0.121, 0.318, 0.482, 0.546, 0.482, 0.318, 0.121, -0.032 ]"),
    ("Filter structure", "Filter structure", "HDL 滤波器架构", "choice", "Direct form transposed"),
    ("Number of frequency bands (FFT length)", "Number of frequency bands (FFT length)", "FFT 长度", "value", "8"),
    ("Complex multiplication", "Complex multiplication", "复数乘法器的 HDL 实现", "choice", "Use 4 multipliers and 2 adders"),
    ("Output vector size", "Output vector size", "输出数据的大小", "choice", "Same as number of frequency bands"),
    ("Divide butterfly outputs by two", "Divide butterfly outputs by two", "FFT 缩放", "toggle", "on"),
    ("Rounding mode", "Rounding mode", "用于内部定点计算的舍入方法", "choice", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "内部定点计算的溢出处理", "toggle", "off"),
    ("Coefficients", "Coefficients", "滤波器系数的数据类型", "value", "Inherit: Same word length as input"),
    ("Filter output", "Filter output", "多相滤波器输出的数据类型", "value", "Inherit: Same word length as input"),
    ("Enable reset input port", "Enable reset input port", "可选复位信号", "toggle", "off"),
    ("Enable start output port", "Enable start output port", "指示数据开始的可选控制信号", "toggle", "off"),
    ("Enable end output port", "Enable end output port", "指示数据结束的可选控制信号", "toggle", "off"),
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
    # Filter coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter coefficients")
    if _v in (None, ''):
        parts.append("多相滤波器系数 = [ -0.032, 0.121, 0.318, 0.482, 0.546, 0.482, 0.318, 0.121, -0.032 ]")
    else:
        parts.append("多相滤波器系数 = " + _one(_v))
    # Filter structure：选择量，按文档取值分支
    _v = _get(values, "Filter structure")
    if _v is None:
        parts.append("HDL 滤波器架构 = Direct form transposed")
    elif _same(_v, "Direct form transposed"):
        parts.append("HDL 滤波器架构 = Direct form transposed")
    elif _same(_v, "Direct form systolic"):
        parts.append("HDL 滤波器架构 = Direct form systolic")
    else:
        parts.append("HDL 滤波器架构 = " + _one(_v))
    # Number of frequency bands (FFT length)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of frequency bands (FFT length)")
    if _v in (None, ''):
        parts.append("FFT 长度 = 8")
    else:
        parts.append("FFT 长度 = " + _one(_v))
    # Complex multiplication：选择量，按文档取值分支
    _v = _get(values, "Complex multiplication")
    if _v is None:
        parts.append("复数乘法器的 HDL 实现 = Use 4 multipliers and 2 adders")
    elif _same(_v, "Use 4 multipliers and 2 adders"):
        parts.append("复数乘法器的 HDL 实现 = Use 4 multipliers and 2 adders")
    elif _same(_v, "Use 3 multipliers and 5 adders"):
        parts.append("复数乘法器的 HDL 实现 = Use 3 multipliers and 5 adders")
    else:
        parts.append("复数乘法器的 HDL 实现 = " + _one(_v))
    # Output vector size：选择量，按文档取值分支
    _v = _get(values, "Output vector size")
    if _v is None:
        parts.append("输出数据的大小 = Same as number of frequency bands")
    elif _same(_v, "Same as number of frequency bands"):
        parts.append("输出数据的大小 = Same as number of frequency bands")
    elif _same(_v, "Same as input size"):
        parts.append("输出数据的大小 = Same as input size")
    else:
        parts.append("输出数据的大小 = " + _one(_v))
    # Divide butterfly outputs by two：开关量，if/else 分支
    _v = _get(values, "Divide butterfly outputs by two")
    if _v is None:
        parts.append("FFT 缩放 = 开")
    elif _on(_v):
        parts.append("FFT 缩放 = 开")
    else:
        parts.append("FFT 缩放 = 关")
    # Rounding mode：选择量，按文档取值分支
    _v = _get(values, "Rounding mode")
    if _v is None:
        parts.append("用于内部定点计算的舍入方法 = Floor")
    elif _same(_v, "Floor"):
        parts.append("用于内部定点计算的舍入方法 = Floor")
    elif _same(_v, "Ceiling"):
        parts.append("用于内部定点计算的舍入方法 = Ceiling")
    elif _same(_v, "Convergent"):
        parts.append("用于内部定点计算的舍入方法 = Convergent")
    elif _same(_v, "Nearest"):
        parts.append("用于内部定点计算的舍入方法 = Nearest")
    elif _same(_v, "Round"):
        parts.append("用于内部定点计算的舍入方法 = Round")
    elif _same(_v, "Zero"):
        parts.append("用于内部定点计算的舍入方法 = Zero")
    else:
        parts.append("用于内部定点计算的舍入方法 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("内部定点计算的溢出处理 = 关")
    elif _on(_v):
        parts.append("内部定点计算的溢出处理 = 开")
    else:
        parts.append("内部定点计算的溢出处理 = 关")
    # Coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients")
    if _v in (None, ''):
        parts.append("滤波器系数的数据类型 = Inherit: Same word length as input")
    else:
        parts.append("滤波器系数的数据类型 = " + _one(_v))
    # Filter output：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter output")
    if _v in (None, ''):
        parts.append("多相滤波器输出的数据类型 = Inherit: Same word length as input")
    else:
        parts.append("多相滤波器输出的数据类型 = " + _one(_v))
    # Enable reset input port：开关量，if/else 分支
    _v = _get(values, "Enable reset input port")
    if _v is None:
        parts.append("可选复位信号 = 关")
    elif _on(_v):
        parts.append("可选复位信号 = 开")
    else:
        parts.append("可选复位信号 = 关")
    # Enable start output port：开关量，if/else 分支
    _v = _get(values, "Enable start output port")
    if _v is None:
        parts.append("指示数据开始的可选控制信号 = 关")
    elif _on(_v):
        parts.append("指示数据开始的可选控制信号 = 开")
    else:
        parts.append("指示数据开始的可选控制信号 = 关")
    # Enable end output port：开关量，if/else 分支
    _v = _get(values, "Enable end output port")
    if _v is None:
        parts.append("指示数据结束的可选控制信号 = 关")
    elif _on(_v):
        parts.append("指示数据结束的可选控制信号 = 开")
    else:
        parts.append("指示数据结束的可选控制信号 = 关")

