# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/DAC/Architectures/Binary_Weighted_DAC.md
"""块描述：Binary Weighted DAC（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Binary Weighted DAC"
TITLE = "Binary Weighted DAC"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/DAC/Architectures/Binary_Weighted_DAC.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "基于 R-2R 加权电阻架构的 N 位 DAC"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "R-2R DAC 是最常见的二进制加权 DAC 类型之一。它由并联的二进制加权电阻组构成。每个数字电平由该电阻组转换为等效的模拟信号。 二进制加权 DAC 的输入/输出传输曲线可能是非单调的，这意味着传输曲线可能反转其方向。 R-2R DAC 架构分辨率低，且由于实现该架构需要大量电阻，因此功耗更高。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("digital", "input", "DAC 的数字输入信号 integer"),
    ("start", "input", "用于启动转换的外部时钟 scalar"),
    ("analog", "output", "转换后的模拟输出信号 scalar"),
    ("ready", "output", "指示数模转换是否完成 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of bits", "Number of bits", "输入字的位数", "value", "5"),
    ("Input polarity", "Input polarity", "DAC 输入信号的极性", "choice", "Bipolar"),
    ("Use external start clock", "Use external start clock", "连接到外部启动转换时钟", "toggle", "on"),
    ("Conversion start frequency (Hz)", "Conversion start frequency (Hz)", "内部启动转换时钟的频率", "value", "1e6"),
    ("Reference (V)", "Reference (V)", "参考电压", "value", "2"),
    ("Bias (V)", "Bias (V)", "添加到输出的偏置电压", "value", "0"),
    ("Show ready port", "Show ready port", "启用模块上的 ready 端口", "toggle", "off"),
    ("Enable linearity impairments", "Enable linearity impairments", "在 DAC 仿真中启用偏移误差和增益误差", "toggle", "on"),
    ("Offset error", "Offset error", "按特定值移动量化步长 0", "value", "LSB"),
    ("Gain error", "Gain error", "DAC 传输曲线斜率的误差 0", "value", "LSB"),
    ("Enable timing impairments", "Enable timing impairments", "在 DAC 仿真中启用时序损伤", "toggle", "on"),
    ("Specify switch timing using", "Specify switch timing using", "指定 DAC 如何计算开关时序", "choice", "Settling time"),
    ("Settling time (s)", "Settling time (s)", "输出稳定所需的时间", "value", "2e-7"),
    ("Settling time tolerance (LSB)", "Settling time tolerance (LSB)", "计算稳定时间的容差", "value", "0.5"),
    ("Rising slew rate", "Rising slew rate", "DAC 开关的上升压摆率", "value", "DAC 5015625"),
    ("Falling slew rate", "Falling slew rate", "DAC 开关的下降压摆率", "value", "DAC -5015625"),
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
    # Number of bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bits")
    if _v in (None, ''):
        parts.append("输入字的位数 = 5")
    else:
        parts.append("输入字的位数 = " + _one(_v))
    # Input polarity：选择量，按文档取值分支
    _v = _get(values, "Input polarity")
    if _v is None:
        parts.append("DAC 输入信号的极性 = Bipolar")
    elif _same(_v, "Bipolar"):
        parts.append("DAC 输入信号的极性 = Bipolar")
    elif _same(_v, "Unipolar"):
        parts.append("DAC 输入信号的极性 = Unipolar")
    else:
        parts.append("DAC 输入信号的极性 = " + _one(_v))
    # Use external start clock：开关量，if/else 分支
    _v = _get(values, "Use external start clock")
    if _v is None:
        parts.append("连接到外部启动转换时钟 = 开")
    elif _on(_v):
        parts.append("连接到外部启动转换时钟 = 开")
    else:
        parts.append("连接到外部启动转换时钟 = 关")
    # Conversion start frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Conversion start frequency (Hz)")
    if _v in (None, ''):
        parts.append("内部启动转换时钟的频率 = 1e6")
    else:
        parts.append("内部启动转换时钟的频率 = " + _one(_v))
    # Reference (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference (V)")
    if _v in (None, ''):
        parts.append("参考电压 = 2")
    else:
        parts.append("参考电压 = " + _one(_v))
    # Bias (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias (V)")
    if _v in (None, ''):
        parts.append("添加到输出的偏置电压 = 0")
    else:
        parts.append("添加到输出的偏置电压 = " + _one(_v))
    # Show ready port：开关量，if/else 分支
    _v = _get(values, "Show ready port")
    if _v is None:
        parts.append("启用模块上的 ready 端口 = 关")
    elif _on(_v):
        parts.append("启用模块上的 ready 端口 = 开")
    else:
        parts.append("启用模块上的 ready 端口 = 关")
    # Enable linearity impairments：开关量，if/else 分支
    _v = _get(values, "Enable linearity impairments")
    if _v is None:
        parts.append("在 DAC 仿真中启用偏移误差和增益误差 = 开")
    elif _on(_v):
        parts.append("在 DAC 仿真中启用偏移误差和增益误差 = 开")
    else:
        parts.append("在 DAC 仿真中启用偏移误差和增益误差 = 关")
    # Offset error：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset error")
    if _v in (None, ''):
        parts.append("按特定值移动量化步长 0 = LSB")
    else:
        parts.append("按特定值移动量化步长 0 = " + _one(_v))
    # Gain error：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain error")
    if _v in (None, ''):
        parts.append("DAC 传输曲线斜率的误差 0 = LSB")
    else:
        parts.append("DAC 传输曲线斜率的误差 0 = " + _one(_v))
    # Enable timing impairments：开关量，if/else 分支
    _v = _get(values, "Enable timing impairments")
    if _v is None:
        parts.append("在 DAC 仿真中启用时序损伤 = 开")
    elif _on(_v):
        parts.append("在 DAC 仿真中启用时序损伤 = 开")
    else:
        parts.append("在 DAC 仿真中启用时序损伤 = 关")
    # Specify switch timing using：选择量，按文档取值分支
    _v = _get(values, "Specify switch timing using")
    if _v is None:
        parts.append("指定 DAC 如何计算开关时序 = Settling time")
    elif _same(_v, "Settling time"):
        parts.append("指定 DAC 如何计算开关时序 = Settling time")
    elif _same(_v, "Slew rate"):
        parts.append("指定 DAC 如何计算开关时序 = Slew rate")
    else:
        parts.append("指定 DAC 如何计算开关时序 = " + _one(_v))
    # Settling time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time (s)")
    if _v in (None, ''):
        parts.append("输出稳定所需的时间 = 2e-7")
    else:
        parts.append("输出稳定所需的时间 = " + _one(_v))
    # Settling time tolerance (LSB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time tolerance (LSB)")
    if _v in (None, ''):
        parts.append("计算稳定时间的容差 = 0.5")
    else:
        parts.append("计算稳定时间的容差 = " + _one(_v))
    # Rising slew rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Rising slew rate")
    if _v in (None, ''):
        parts.append("DAC 开关的上升压摆率 = 5015625")
    else:
        parts.append("DAC 开关的上升压摆率 = " + _one(_v))
    # Falling slew rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Falling slew rate")
    if _v in (None, ''):
        parts.append("DAC 开关的下降压摆率 = -5015625")
    else:
        parts.append("DAC 开关的下降压摆率 = " + _one(_v))

