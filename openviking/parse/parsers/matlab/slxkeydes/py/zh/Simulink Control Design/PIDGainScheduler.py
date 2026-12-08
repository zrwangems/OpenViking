# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Control Design/Autotuning/PID_Gain_Scheduler.md
"""块描述：PIDGainScheduler（Simulink Control Design，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PIDGainScheduler"
TITLE = "PID Gain Scheduler"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Control Design/Autotuning/PID_Gain_Scheduler.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用 PID 数组的基于查找表的增益调度"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "PID Gain Scheduler 模块允许您从增益数组、对应的断点数据以及调度变量中，查找系统当前状态对应的 PID 增益。该模块使用查找表将特定 PID 增益与对应的断点值关联起来，并根据当前工作点（调度变量）提供动态调整的 PID 增益。您可以将这些增益用作 PID 控制器或模型中其他相关模块的输入。查找方法可以使用插值、外插或输入增益的原始值。 通常，整定增益调度控制器是一个复杂的过程。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("scheduling Variable", "input", "调度变量 scalar"),
    ("Breakpoints", "input", "断点数据 vector"),
    ("PID Gains", "input", "PID 增益数组 bus"),
    ("P", "output", "比例增益 vector"),
    ("I", "output", "积分增益 vector"),
    ("D", "output", "微分增益 vector"),
    ("N", "output", "微分滤波增益 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Controller type", "Controller type", "PID 控制器类型", "value", "P"),
    ("Breakpoints saved in gain array", "Breakpoints saved in gain array", "读取增益数组中保存的断点", "toggle", "off"),
    ("Breakpoints", "Breakpoints", "Gain scheduling breakpoints", "value", "[1 2 3]"),
    ("Use external signal", "Use external signal", "Specify breakpoints from input port", "toggle", "off"),
    ("Method of obtaining gains", "Method of obtaining gains", "获取增益的方法", "choice", "Data store memory"),
    ("P Gain Parameter Name", "P Gain Parameter Name", "比例增益数据名称", "choice", "PGain"),
    ("I Gain Parameter Name", "I Gain Parameter Name", "积分增益数据名称", "choice", "IGain"),
    ("D Gain Parameter Name", "D Gain Parameter Name", "微分增益数据名称", "choice", "DGain"),
    ("N Gain Parameter Name", "N Gain Parameter Name", "滤波器增益数据名称", "choice", "NGain"),
    ("Data type", "Data type", "浮点精度", "choice", "Double"),
    ("P gain lookup method", "P gain lookup method", "比例增益查找方法 Interpolation-Use End", "choice", "Values"),
    ("I gain lookup method", "I gain lookup method", "积分增益查找方法 Interpolation-Use End", "choice", "Values"),
    ("D gain lookup method", "D gain lookup method", "微分增益查找方法 Interpolation-Use End", "choice", "Values"),
    ("N gain lookup method", "N gain lookup method", "微分滤波器增益查找方法 Interpolation-Use End", "choice", "Values"),
    ("Saturate to max or min when overflows occur", "Saturate to max or min when overflows occur", "溢出操作的方法", "toggle", "off"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "用于防止定点工具覆盖输出数据类型的选项", "toggle", "off"),
    ("Integer rounding mode", "Integer rounding mode", "定点运算的舍入模式", "value", "Floor"),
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
    # Controller type：要填值或数据，取实例值或占位符
    _v = _get(values, "Controller type")
    if _v in (None, ''):
        parts.append("PID 控制器类型 = P")
    else:
        parts.append("PID 控制器类型 = " + _one(_v))
    # Breakpoints saved in gain array：开关量，if/else 分支
    _v = _get(values, "Breakpoints saved in gain array")
    if _v is None:
        parts.append("读取增益数组中保存的断点 = 关")
    elif _on(_v):
        parts.append("读取增益数组中保存的断点 = 开")
    else:
        parts.append("读取增益数组中保存的断点 = 关")
    # Breakpoints：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints")
    if _v in (None, ''):
        parts.append("Gain scheduling breakpoints = [1 2 3]")
    else:
        parts.append("Gain scheduling breakpoints = " + _one(_v))
    # Use external signal：开关量，if/else 分支
    _v = _get(values, "Use external signal")
    if _v is None:
        parts.append("Specify breakpoints from input port = 关")
    elif _on(_v):
        parts.append("Specify breakpoints from input port = 开")
    else:
        parts.append("Specify breakpoints from input port = 关")
    # Method of obtaining gains：选择量，按文档取值分支
    _v = _get(values, "Method of obtaining gains")
    if _v is None:
        parts.append("获取增益的方法 = Data store memory")
    elif _same(_v, "Data store memory"):
        parts.append("获取增益的方法 = Data store memory")
    elif _same(_v, "Goto/from"):
        parts.append("获取增益的方法 = Goto/from")
    elif _same(_v, "Input to block"):
        parts.append("获取增益的方法 = Input to block")
    else:
        parts.append("获取增益的方法 = " + _one(_v))
    # P Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "P Gain Parameter Name")
    if _v is None:
        parts.append("比例增益数据名称 = PGain")
    elif _same(_v, "PGain"):
        parts.append("比例增益数据名称 = PGain")
    elif _same(_v, "string"):
        parts.append("比例增益数据名称 = string")
    else:
        parts.append("比例增益数据名称 = " + _one(_v))
    # I Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "I Gain Parameter Name")
    if _v is None:
        parts.append("积分增益数据名称 = IGain")
    elif _same(_v, "IGain"):
        parts.append("积分增益数据名称 = IGain")
    elif _same(_v, "string"):
        parts.append("积分增益数据名称 = string")
    else:
        parts.append("积分增益数据名称 = " + _one(_v))
    # D Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "D Gain Parameter Name")
    if _v is None:
        parts.append("微分增益数据名称 = DGain")
    elif _same(_v, "DGain"):
        parts.append("微分增益数据名称 = DGain")
    elif _same(_v, "string"):
        parts.append("微分增益数据名称 = string")
    else:
        parts.append("微分增益数据名称 = " + _one(_v))
    # N Gain Parameter Name：选择量，按文档取值分支
    _v = _get(values, "N Gain Parameter Name")
    if _v is None:
        parts.append("滤波器增益数据名称 = NGain")
    elif _same(_v, "NGain"):
        parts.append("滤波器增益数据名称 = NGain")
    elif _same(_v, "string"):
        parts.append("滤波器增益数据名称 = string")
    else:
        parts.append("滤波器增益数据名称 = " + _one(_v))
    # Data type：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("浮点精度 = Double")
    elif _same(_v, "Double"):
        parts.append("浮点精度 = Double")
    elif _same(_v, "Single"):
        parts.append("浮点精度 = Single")
    else:
        parts.append("浮点精度 = " + _one(_v))
    # P gain lookup method：选择量，按文档取值分支
    _v = _get(values, "P gain lookup method")
    if _v is None:
        parts.append("比例增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Values"):
        parts.append("比例增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Interpolation-Extrapolation"):
        parts.append("比例增益查找方法 Interpolation-Use End = Interpolation-Extrapolation")
    elif _same(_v, "Use Input Nearest"):
        parts.append("比例增益查找方法 Interpolation-Use End = Use Input Nearest")
    elif _same(_v, "Use Input Below"):
        parts.append("比例增益查找方法 Interpolation-Use End = Use Input Below")
    elif _same(_v, "Use Input Above"):
        parts.append("比例增益查找方法 Interpolation-Use End = Use Input Above")
    else:
        parts.append("比例增益查找方法 Interpolation-Use End = " + _one(_v))
    # I gain lookup method：选择量，按文档取值分支
    _v = _get(values, "I gain lookup method")
    if _v is None:
        parts.append("积分增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Values"):
        parts.append("积分增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Interpolation-Extrapolation"):
        parts.append("积分增益查找方法 Interpolation-Use End = Interpolation-Extrapolation")
    elif _same(_v, "Use Input Nearest"):
        parts.append("积分增益查找方法 Interpolation-Use End = Use Input Nearest")
    elif _same(_v, "Use Input Below"):
        parts.append("积分增益查找方法 Interpolation-Use End = Use Input Below")
    elif _same(_v, "Use Input Above"):
        parts.append("积分增益查找方法 Interpolation-Use End = Use Input Above")
    else:
        parts.append("积分增益查找方法 Interpolation-Use End = " + _one(_v))
    # D gain lookup method：选择量，按文档取值分支
    _v = _get(values, "D gain lookup method")
    if _v is None:
        parts.append("微分增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Values"):
        parts.append("微分增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Interpolation-Extrapolation"):
        parts.append("微分增益查找方法 Interpolation-Use End = Interpolation-Extrapolation")
    elif _same(_v, "Use Input Nearest"):
        parts.append("微分增益查找方法 Interpolation-Use End = Use Input Nearest")
    elif _same(_v, "Use Input Below"):
        parts.append("微分增益查找方法 Interpolation-Use End = Use Input Below")
    elif _same(_v, "Use Input Above"):
        parts.append("微分增益查找方法 Interpolation-Use End = Use Input Above")
    else:
        parts.append("微分增益查找方法 Interpolation-Use End = " + _one(_v))
    # N gain lookup method：选择量，按文档取值分支
    _v = _get(values, "N gain lookup method")
    if _v is None:
        parts.append("微分滤波器增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Values"):
        parts.append("微分滤波器增益查找方法 Interpolation-Use End = Values")
    elif _same(_v, "Interpolation-Extrapolation"):
        parts.append("微分滤波器增益查找方法 Interpolation-Use End = Interpolation-Extrapolation")
    elif _same(_v, "Use Input Nearest"):
        parts.append("微分滤波器增益查找方法 Interpolation-Use End = Use Input Nearest")
    elif _same(_v, "Use Input Below"):
        parts.append("微分滤波器增益查找方法 Interpolation-Use End = Use Input Below")
    elif _same(_v, "Use Input Above"):
        parts.append("微分滤波器增益查找方法 Interpolation-Use End = Use Input Above")
    else:
        parts.append("微分滤波器增益查找方法 Interpolation-Use End = " + _one(_v))
    # Saturate to max or min when overflows occur：开关量，if/else 分支
    _v = _get(values, "Saturate to max or min when overflows occur")
    if _v is None:
        parts.append("溢出操作的方法 = 关")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("用于防止定点工具覆盖输出数据类型的选项 = 关")
    elif _on(_v):
        parts.append("用于防止定点工具覆盖输出数据类型的选项 = 开")
    else:
        parts.append("用于防止定点工具覆盖输出数据类型的选项 = 关")
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("定点运算的舍入模式 = Floor")
    else:
        parts.append("定点运算的舍入模式 = " + _one(_v))

