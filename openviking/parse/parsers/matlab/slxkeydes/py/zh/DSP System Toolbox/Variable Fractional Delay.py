# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Signal Operations/Variable_Fractional_Delay.md
"""块描述：Variable Fractional Delay（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Variable Fractional Delay"
TITLE = "Variable Fractional Delay"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Operations/Variable_Fractional_Delay.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "按随时间变化的分数采样周期数延迟输入"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Variable Fractional Delay 模块沿输入的每个通道将输入信号延迟指定数量的分数采样。该模块还可以同时计算同一信号的多个延迟版本（抽头）。有关示例，请参阅 Delay Signal Using Multitap Fractional Delay。 当延迟为分数值时，模块对输入信号进行插值，以在非整数采样间隔处获得新样本。您可以将 Interpolation mode 参数设置为 Linear、FIR 或 Farrow 之一。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "数据输入 vector | matrix"),
    ("Delay", "input", "延迟输入 scalar | vector | matrix | N -D array"),
    ("Port_1", "output", "延迟输出 vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Interpolation mode", "Interpolation mode", "插值方法", "choice", "Linear"),
    ("Interpolation filter half-length (P)", "Interpolation filter half-length (P)", "插值滤波器的半长", "value", "4"),
    ("Interpolation points per input sample", "Interpolation points per input sample", "每个输入采样的插值点数", "value", "10"),
    ("Normalized input bandwidth (0 to 1)", "Normalized input bandwidth (0 to 1)", "归一化输入带宽", "value", "1"),
    ("Farrow filter length (N)", "Farrow filter length (N)", "Farrow 滤波器长度", "value", "Farrow filter 4"),
    ("Maximum delay (Dmax) in samples", "Maximum delay (Dmax) in samples", "最大延迟", "value", "100"),
    ("Input processing", "Input processing", "处理输入的方法 Columns as channels", "choice", "(frame based)"),
    ("InitialConditions", "InitialConditions", "内存中的初始值", "value", "0"),
    ("Disable direct feedthrough by increasing minimum possible delay by one", "Disable direct feedthrough by increasing minimum possible delay by one", "禁用直接馈通", "toggle", "off"),
    ("For small input delay values", "For small input delay values", "输入延迟值较小时要采取的操作", "value", "Clip to the minimum value necessary for centered kernel"),
    ("Valid delay range (in samples)", "Valid delay range (in samples)", "有效延迟值的范围 Read-only", "choice", "[0 100]"),
    ("Rounding mode", "Rounding mode", "定点运算的舍入方法", "value", "Zero"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "溢出操作的方法", "toggle", "off"),
    ("Coefficients", "Coefficients", "系数的数据类型", "choice", "Same word length as input"),
    ("Product output", "Product output", "乘积输出的数据类型", "choice", "Same as first input"),
    ("Accumulator", "Accumulator", "累加运算的数据类型", "choice", "Same as product output"),
    ("Product output polyval", "Product output polyval", "乘积多项式值的数据类型", "choice", "Same as first input"),
    ("Accumulator polyval", "Accumulator polyval", "累加器多项式值的数据类型", "choice", "Same as first input"),
    ("Multiplicand polyval", "Multiplicand polyval", "被乘数多项式值的数据类型", "choice", "Same as first input"),
    ("Output", "Output", "模块输出的数据类型", "choice", "Same as accumulator"),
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
    # Interpolation mode：选择量，按文档取值分支
    _v = _get(values, "Interpolation mode")
    if _v is None:
        parts.append("插值方法 = Linear")
    elif _same(_v, "Linear"):
        parts.append("插值方法 = Linear")
    elif _same(_v, "FIR"):
        parts.append("插值方法 = FIR")
    elif _same(_v, "Farrow"):
        parts.append("插值方法 = Farrow")
    else:
        parts.append("插值方法 = " + _one(_v))
    # Interpolation filter half-length (P)：要填值或数据，取实例值或占位符
    _v = _get(values, "Interpolation filter half-length (P)")
    if _v in (None, ''):
        parts.append("插值滤波器的半长 = 4")
    else:
        parts.append("插值滤波器的半长 = " + _one(_v))
    # Interpolation points per input sample：要填值或数据，取实例值或占位符
    _v = _get(values, "Interpolation points per input sample")
    if _v in (None, ''):
        parts.append("每个输入采样的插值点数 = 10")
    else:
        parts.append("每个输入采样的插值点数 = " + _one(_v))
    # Normalized input bandwidth (0 to 1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Normalized input bandwidth (0 to 1)")
    if _v in (None, ''):
        parts.append("归一化输入带宽 = 1")
    else:
        parts.append("归一化输入带宽 = " + _one(_v))
    # Farrow filter length (N)：要填值或数据，取实例值或占位符
    _v = _get(values, "Farrow filter length (N)")
    if _v in (None, ''):
        parts.append("Farrow 滤波器长度 = 4")
    else:
        parts.append("Farrow 滤波器长度 = " + _one(_v))
    # Maximum delay (Dmax) in samples：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum delay (Dmax) in samples")
    if _v in (None, ''):
        parts.append("最大延迟 = 100")
    else:
        parts.append("最大延迟 = " + _one(_v))
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("处理输入的方法 Columns as channels = (frame based)")
    elif _same(_v, "(frame based)"):
        parts.append("处理输入的方法 Columns as channels = (frame based)")
    elif _same(_v, "Elements as channels (sample based)"):
        parts.append("处理输入的方法 Columns as channels = Elements as channels (sample based)")
    else:
        parts.append("处理输入的方法 Columns as channels = " + _one(_v))
    # InitialConditions：要填值或数据，取实例值或占位符
    _v = _get(values, "InitialConditions")
    if _v in (None, ''):
        parts.append("内存中的初始值 = 0")
    else:
        parts.append("内存中的初始值 = " + _one(_v))
    # Disable direct feedthrough by increasing minimum possible delay by one：开关量，if/else 分支
    _v = _get(values, "Disable direct feedthrough by increasing minimum possible delay by one")
    if _v is None:
        parts.append("禁用直接馈通 = 关")
    elif _on(_v):
        parts.append("禁用直接馈通 = 开")
    else:
        parts.append("禁用直接馈通 = 关")
    # For small input delay values：要填值或数据，取实例值或占位符
    _v = _get(values, "For small input delay values")
    if _v in (None, ''):
        parts.append("输入延迟值较小时要采取的操作 = Clip to the minimum value necessary for centered kernel")
    else:
        parts.append("输入延迟值较小时要采取的操作 = " + _one(_v))
    # Valid delay range (in samples)：选择量，按文档取值分支
    _v = _get(values, "Valid delay range (in samples)")
    if _v is None:
        parts.append("有效延迟值的范围 Read-only = [0 100]")
    elif _same(_v, "[0 100]"):
        parts.append("有效延迟值的范围 Read-only = [0 100]")
    elif _same(_v, "[ D min D max ]"):
        parts.append("有效延迟值的范围 Read-only = [ D min D max ]")
    else:
        parts.append("有效延迟值的范围 Read-only = " + _one(_v))
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("定点运算的舍入方法 = Zero")
    else:
        parts.append("定点运算的舍入方法 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("溢出操作的方法 = 关")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")
    # Coefficients：选择量，按文档取值分支
    _v = _get(values, "Coefficients")
    if _v is None:
        parts.append("系数的数据类型 = Same word length as input")
    elif _same(_v, "Same word length as input"):
        parts.append("系数的数据类型 = Same word length as input")
    elif _same(_v, "Specify word length"):
        parts.append("系数的数据类型 = Specify word length")
    else:
        parts.append("系数的数据类型 = " + _one(_v))
    # Product output：选择量，按文档取值分支
    _v = _get(values, "Product output")
    if _v is None:
        parts.append("乘积输出的数据类型 = Same as first input")
    elif _same(_v, "Same as first input"):
        parts.append("乘积输出的数据类型 = Same as first input")
    elif _same(_v, "Binary point scaling"):
        parts.append("乘积输出的数据类型 = Binary point scaling")
    else:
        parts.append("乘积输出的数据类型 = " + _one(_v))
    # Accumulator：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("累加运算的数据类型 = Same as product output")
    elif _same(_v, "Same as product output"):
        parts.append("累加运算的数据类型 = Same as product output")
    elif _same(_v, "Same as first input"):
        parts.append("累加运算的数据类型 = Same as first input")
    elif _same(_v, "Binary point scaling"):
        parts.append("累加运算的数据类型 = Binary point scaling")
    else:
        parts.append("累加运算的数据类型 = " + _one(_v))
    # Product output polyval：选择量，按文档取值分支
    _v = _get(values, "Product output polyval")
    if _v is None:
        parts.append("乘积多项式值的数据类型 = Same as first input")
    elif _same(_v, "Same as first input"):
        parts.append("乘积多项式值的数据类型 = Same as first input")
    elif _same(_v, "Binary point scaling"):
        parts.append("乘积多项式值的数据类型 = Binary point scaling")
    else:
        parts.append("乘积多项式值的数据类型 = " + _one(_v))
    # Accumulator polyval：选择量，按文档取值分支
    _v = _get(values, "Accumulator polyval")
    if _v is None:
        parts.append("累加器多项式值的数据类型 = Same as first input")
    elif _same(_v, "Same as first input"):
        parts.append("累加器多项式值的数据类型 = Same as first input")
    elif _same(_v, "Binary point scaling"):
        parts.append("累加器多项式值的数据类型 = Binary point scaling")
    else:
        parts.append("累加器多项式值的数据类型 = " + _one(_v))
    # Multiplicand polyval：选择量，按文档取值分支
    _v = _get(values, "Multiplicand polyval")
    if _v is None:
        parts.append("被乘数多项式值的数据类型 = Same as first input")
    elif _same(_v, "Same as first input"):
        parts.append("被乘数多项式值的数据类型 = Same as first input")
    elif _same(_v, "Binary point scaling"):
        parts.append("被乘数多项式值的数据类型 = Binary point scaling")
    else:
        parts.append("被乘数多项式值的数据类型 = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("模块输出的数据类型 = Same as accumulator")
    elif _same(_v, "Same as accumulator"):
        parts.append("模块输出的数据类型 = Same as accumulator")
    elif _same(_v, "Same as first input"):
        parts.append("模块输出的数据类型 = Same as first input")
    elif _same(_v, "Binary point scaling"):
        parts.append("模块输出的数据类型 = Binary point scaling")
    else:
        parts.append("模块输出的数据类型 = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型 = 关")

