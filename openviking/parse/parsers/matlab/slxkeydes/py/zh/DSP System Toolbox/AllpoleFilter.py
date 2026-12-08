# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Filtering/Filter Implementations/Allpole_Filter.md
"""块描述：AllpoleFilter（DSP System Toolbox，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "AllpoleFilter"
TITLE = "Allpole Filter"
TOOLBOX = "DSP System Toolbox"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Filter Implementations/Allpole_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "全极点滤波器建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Allpole Filter 模块使用指定的全极点滤波器独立地对输入信号的每个通道进行滤波。该模块可以实现具有固定系数的静态滤波器和系数随时间变化的时变滤波器。您可以在仿真期间调整静态滤波器的系数。 该模块随时间独立地对输入信号的每个通道进行滤波。Input processing 参数允许您指定该模块是将输入的每个元素视为独立通道（基于采样的处理），还是将输入的每一列视为独立通道（基于帧的处理）。 该模块支持 Simulink® 状态记录功能。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "数据输入 vector | matrix"),
    ("Den", "input", "滤波器分母系数 scalar | row vector"),
    ("Out", "output", "滤波后输出 vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Coefficient source", "Coefficient source", "系数来源", "choice", "Dialog parameters"),
    ("Filter structure", "Filter structure", "指定滤波器结构", "choice", "Direct form"),
    ("Coefficients", "Coefficients", "滤波器分母系数", "value", "[1 0.1]"),
    ("Input processing", "Input processing", "输入处理 Columns as channels", "choice", "(frame based)"),
    ("Initial states", "Initial states", "滤波器状态的初始条件", "value", "0"),
    ("Coefficients Minimum", "Coefficients Minimum", "滤波器系数的最小值", "value", "[]"),
    ("Coefficients Maximum", "Coefficients Maximum", "滤波器系数的最大值", "value", "[]"),
    ("Product output", "Product output", "乘积输出数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Accumulator", "Accumulator", "累加器数据类型", "value", "Inherit: Inherit via internal rule"),
    ("State", "State", "状态数据类型", "value", "Inherit: Same as accumulator"),
    ("Output", "Output", "输出数据类型", "value", "Inherit: Same as input"),
    ("Output Minimum", "Output Minimum", "输出最小值", "value", "[]"),
    ("Output Maximum", "Output Maximum", "输出最大值", "value", "[]"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("Integer rounding mode", "Integer rounding mode", "整数舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "对整数溢出进行饱和", "toggle", "off"),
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
    # Coefficient source：选择量，按文档取值分支
    _v = _get(values, "Coefficient source")
    if _v is None:
        parts.append("系数来源 = Dialog parameters")
    elif _same(_v, "Dialog parameters"):
        parts.append("系数来源 = Dialog parameters")
    elif _same(_v, "Input port"):
        parts.append("系数来源 = Input port")
    else:
        parts.append("系数来源 = " + _one(_v))
    # Filter structure：选择量，按文档取值分支
    _v = _get(values, "Filter structure")
    if _v is None:
        parts.append("指定滤波器结构 = Direct form")
    elif _same(_v, "Direct form"):
        parts.append("指定滤波器结构 = Direct form")
    elif _same(_v, "Direct form transposed"):
        parts.append("指定滤波器结构 = Direct form transposed")
    elif _same(_v, "Lattice AR"):
        parts.append("指定滤波器结构 = Lattice AR")
    else:
        parts.append("指定滤波器结构 = " + _one(_v))
    # Coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients")
    if _v in (None, ''):
        parts.append("滤波器分母系数 = [1 0.1]")
    else:
        parts.append("滤波器分母系数 = " + _one(_v))
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("输入处理 Columns as channels = (frame based)")
    elif _same(_v, "(frame based)"):
        parts.append("输入处理 Columns as channels = (frame based)")
    elif _same(_v, "Elements as channels (sample based)"):
        parts.append("输入处理 Columns as channels = Elements as channels (sample based)")
    else:
        parts.append("输入处理 Columns as channels = " + _one(_v))
    # Initial states：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial states")
    if _v in (None, ''):
        parts.append("滤波器状态的初始条件 = 0")
    else:
        parts.append("滤波器状态的初始条件 = " + _one(_v))
    # Coefficients Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients Minimum")
    if _v in (None, ''):
        parts.append("滤波器系数的最小值 = []")
    else:
        parts.append("滤波器系数的最小值 = " + _one(_v))
    # Coefficients Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients Maximum")
    if _v in (None, ''):
        parts.append("滤波器系数的最大值 = []")
    else:
        parts.append("滤波器系数的最大值 = " + _one(_v))
    # Product output：要填值或数据，取实例值或占位符
    _v = _get(values, "Product output")
    if _v in (None, ''):
        parts.append("乘积输出数据类型 = Inherit: Inherit via internal rule")
    else:
        parts.append("乘积输出数据类型 = " + _one(_v))
    # Accumulator：要填值或数据，取实例值或占位符
    _v = _get(values, "Accumulator")
    if _v in (None, ''):
        parts.append("累加器数据类型 = Inherit: Inherit via internal rule")
    else:
        parts.append("累加器数据类型 = " + _one(_v))
    # State：要填值或数据，取实例值或占位符
    _v = _get(values, "State")
    if _v in (None, ''):
        parts.append("状态数据类型 = Inherit: Same as accumulator")
    else:
        parts.append("状态数据类型 = " + _one(_v))
    # Output：要填值或数据，取实例值或占位符
    _v = _get(values, "Output")
    if _v in (None, ''):
        parts.append("输出数据类型 = Inherit: Same as input")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # Output Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Minimum")
    if _v in (None, ''):
        parts.append("输出最小值 = []")
    else:
        parts.append("输出最小值 = " + _one(_v))
    # Output Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Maximum")
    if _v in (None, ''):
        parts.append("输出最大值 = []")
    else:
        parts.append("输出最大值 = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型 = 关")
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("整数舍入模式 = Floor")
    else:
        parts.append("整数舍入模式 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("对整数溢出进行饱和 = 关")
    elif _on(_v):
        parts.append("对整数溢出进行饱和 = 开")
    else:
        parts.append("对整数溢出进行饱和 = 关")

