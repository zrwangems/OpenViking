# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Signal Operations/Farrow_Rate_Converter.md
"""块描述：dsp.simulink.FarrowRateConverter（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.FarrowRateConverter"
TITLE = "Farrow Rate Converter"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Signal Operations/Farrow_Rate_Converter.md",
    "DSP System Toolbox/Filtering/Multirate Filters/Farrow_Rate_Converter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "具有任意转换因子的多项式采样率转换器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Farrow Rate Converter 模块使用多项式拟合采样率转换来转换输入信号的采样率。基于多项式的滤波器在实现分数采样率转换方面很高效。Farrow 结构是基于多项式的滤波器的一种实现。此模块使用 Farrow 结构来高效实现任意速率变化因子。速率变化因子可以是无理数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 scalar | vector | matrix"),
    ("Port_1", "output", "速率转换后的信号 scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sample rate of input signal (Hz)", "Sample rate of input signal (Hz)", "输入信号的采样率（Hz）", "value", "Hz 48e3"),
    ("Sample rate of output signal (Hz)", "Sample rate of output signal (Hz)", "输出信号的采样率，单位为", "value", "Hz 96e3"),
    ("Tolerance for output sample rate", "Tolerance for output sample rate", "输出采样率的最大容差", "value", "0"),
    ("Filter Specification method", "Filter Specification method", "指定滤波器系数的方法", "choice", "Polynomial order"),
    ("Coefficients", "Coefficients", "滤波器多项式系数", "value", "[-1 1; 1 0]"),
    ("Polynomial order", "Polynomial order", "Lagrange 插值滤波器多项式的阶数", "value", "Lagrange-interpolation-filter polynomial 3"),
    ("Allow arbitrary frame length for fixed-size input signals", "Allow arbitrary frame length for fixed-size input signals", "允许固定大小输入信号的任意帧长度", "toggle", "on"),
    ("View Filter Response", "View Filter Response", "查看滤波器响应 button", "action", None),
    ("View Info", "View Info", "查看信息 button", "action", None),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
    ("Rounding mode", "Rounding mode", "舍入模式", "choice", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "溢出操作的方法", "toggle", "off"),
    ("Fractional Delay", "Fractional Delay", "分数延迟的数据类型", "choice", "fixdt(0,8)"),
    ("Multiplicand", "Multiplicand", "被乘数的数据类型", "choice", "fixdt(1,16,13)"),
    ("Output", "Output", "输出数据类型", "choice", "Inherit: Same word length as input"),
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
    # Sample rate of input signal (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate of input signal (Hz)")
    if _v in (None, ''):
        parts.append("输入信号的采样率（Hz） = 48e3")
    else:
        parts.append("输入信号的采样率（Hz） = " + _one(_v))
    # Sample rate of output signal (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate of output signal (Hz)")
    if _v in (None, ''):
        parts.append("输出信号的采样率，单位为 = Hz 96e3")
    else:
        parts.append("输出信号的采样率，单位为 = " + _one(_v))
    # Tolerance for output sample rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Tolerance for output sample rate")
    if _v in (None, ''):
        parts.append("输出采样率的最大容差 = 0")
    else:
        parts.append("输出采样率的最大容差 = " + _one(_v))
    # Filter Specification method：选择量，按文档取值分支
    _v = _get(values, "Filter Specification method")
    if _v is None:
        parts.append("指定滤波器系数的方法 = Polynomial order")
    elif _same(_v, "Polynomial order"):
        parts.append("指定滤波器系数的方法 = Polynomial order")
    elif _same(_v, "Coefficients"):
        parts.append("指定滤波器系数的方法 = Coefficients")
    else:
        parts.append("指定滤波器系数的方法 = " + _one(_v))
    # Coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients")
    if _v in (None, ''):
        parts.append("滤波器多项式系数 = [-1 1; 1 0]")
    else:
        parts.append("滤波器多项式系数 = " + _one(_v))
    # Polynomial order：要填值或数据，取实例值或占位符
    _v = _get(values, "Polynomial order")
    if _v in (None, ''):
        parts.append("Lagrange 插值滤波器多项式的阶数 = 3")
    else:
        parts.append("Lagrange 插值滤波器多项式的阶数 = " + _one(_v))
    # Allow arbitrary frame length for fixed-size input signals：开关量，if/else 分支
    _v = _get(values, "Allow arbitrary frame length for fixed-size input signals")
    if _v is None:
        parts.append("允许固定大小输入信号的任意帧长度 = 开")
    elif _on(_v):
        parts.append("允许固定大小输入信号的任意帧长度 = 开")
    else:
        parts.append("允许固定大小输入信号的任意帧长度 = 关")
    # View Filter Response：按钮型，只有帮助说明
    parts.append("查看滤波器响应")
    # View Info：按钮型，只有帮助说明
    parts.append("查看信息")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真类型 = Code generation")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))
    # Rounding mode：选择量，按文档取值分支
    _v = _get(values, "Rounding mode")
    if _v is None:
        parts.append("舍入模式 = Floor")
    elif _same(_v, "Floor"):
        parts.append("舍入模式 = Floor")
    elif _same(_v, "Ceiling"):
        parts.append("舍入模式 = Ceiling")
    elif _same(_v, "Convergent"):
        parts.append("舍入模式 = Convergent")
    elif _same(_v, "Nearest"):
        parts.append("舍入模式 = Nearest")
    elif _same(_v, "Round"):
        parts.append("舍入模式 = Round")
    elif _same(_v, "Zero"):
        parts.append("舍入模式 = Zero")
    else:
        parts.append("舍入模式 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("溢出操作的方法 = 关")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")
    # Fractional Delay：选择量，按文档取值分支
    _v = _get(values, "Fractional Delay")
    if _v is None:
        parts.append("分数延迟的数据类型 = fixdt(0,8)")
    elif _same(_v, "fixdt(0,8)"):
        parts.append("分数延迟的数据类型 = fixdt(0,8)")
    elif _same(_v, "fixdt(0,16)"):
        parts.append("分数延迟的数据类型 = fixdt(0,16)")
    else:
        parts.append("分数延迟的数据类型 = " + _one(_v))
    # Multiplicand：选择量，按文档取值分支
    _v = _get(values, "Multiplicand")
    if _v is None:
        parts.append("被乘数的数据类型 = fixdt(1,16,13)")
    elif _same(_v, "fixdt(1,16,13)"):
        parts.append("被乘数的数据类型 = fixdt(1,16,13)")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("被乘数的数据类型 = fixdt(1,16,0)")
    else:
        parts.append("被乘数的数据类型 = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("输出数据类型 = Inherit: Same word length as input")
    elif _same(_v, "Inherit: Same word length as input"):
        parts.append("输出数据类型 = Inherit: Same word length as input")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("输出数据类型 = Inherit: Same as accumulator")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("输出数据类型 = fixdt(1,16)")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("输出数据类型 = fixdt(1,16,0)")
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

