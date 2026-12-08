# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP HDL Toolbox/Signal Operations/Farrow_Rate_Converter.md
"""块描述：Farrow Rate Converter（DSP HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Farrow Rate Converter"
TITLE = "Farrow Rate Converter"
TOOLBOX = "DSP HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP HDL Toolbox/Signal Operations/Farrow_Rate_Converter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "多项式采样率转换器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Farrow Rate Converter 模块通过使用 FIR 滤波器实现多项式 sinc 近似来转换信号的采样率。当速率转换因子是大整数抽取因子和插值因子的比值时，Farrow 滤波器是一种高效的速率转换器。通过提供输入采样率和所需输出采样率来指定速率转换因子。您可以将速率转换因子提供为固定参数或时变输入信号。 对于大多数速率转换，您可以将此模块与默认系数一起使用。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "输入数据 real or complex scalar"),
    ("valid", "input", "指示有效的输入数据 scalar"),
    ("rate", "input", "速率变化因子 scalar"),
    ("reset", "input", "清除内部状态 scalar"),
    ("data", "output", "滤波后的输出数据 real or complex scalar"),
    ("valid", "output", "指示有效的输出数据 scalar"),
    ("ready", "output", "指示模块已准备好接收新输入数据 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Rate change source", "Rate change source", "速率变化的来源", "choice", "Property"),
    ("Rate change (fsin/fsout)", "Rate change (fsin/fsout)", "速率变化因子", "value", "147/160"),
    ("Coefficients matrix", "Coefficients matrix", "FIR 滤波器系数", "value", "[-1/6 1/2 -1/3 0;1/2 -1 -1/2 1;-1/2 1/2 1 0;1/6 0 -1/6 0]"),
    ("Filter structure", "Filter structure", "HDL 滤波器架构", "choice", "Direct form systolic"),
    ("Minimum number of cycles between valid input samples", "Minimum number of cycles between valid input samples", "输入时序的串行化要求", "value", "1"),
    ("Rounding mode", "Rounding mode", "对输出进行类型转换的舍入模式", "choice", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "对输出进行类型转换的溢出处理", "toggle", "off"),
    ("Coefficients", "Coefficients", "滤波器系数的数据类型", "choice", "Inherit: Same word length as input"),
    ("RateChange", "RateChange", "速率变化因子的数据类型", "choice", "fixdt(0,16)"),
    ("Multiplicand", "Multiplicand", "被乘数的数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Output", "Output", "滤波器输出的数据类型", "choice", "Inherit: Same as first input"),
    ("Enable reset input port", "Enable reset input port", "启用复位输入端口的选项", "toggle", "off"),
    ("Use HDL global reset", "Use HDL global reset", "将数据路径寄存器连接到生成的 HDL 全局复位信号的选项", "toggle", "off"),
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
    # Rate change source：选择量，按文档取值分支
    _v = _get(values, "Rate change source")
    if _v is None:
        parts.append("速率变化的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("速率变化的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("速率变化的来源 = Input port")
    else:
        parts.append("速率变化的来源 = " + _one(_v))
    # Rate change (fsin/fsout)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate change (fsin/fsout)")
    if _v in (None, ''):
        parts.append("速率变化因子 = 147/160")
    else:
        parts.append("速率变化因子 = " + _one(_v))
    # Coefficients matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients matrix")
    if _v in (None, ''):
        parts.append("FIR 滤波器系数 = [-1/6 1/2 -1/3 0;1/2 -1 -1/2 1;-1/2 1/2 1 0;1/6 0 -1/6 0]")
    else:
        parts.append("FIR 滤波器系数 = " + _one(_v))
    # Filter structure：选择量，按文档取值分支
    _v = _get(values, "Filter structure")
    if _v is None:
        parts.append("HDL 滤波器架构 = Direct form systolic")
    elif _same(_v, "Direct form systolic"):
        parts.append("HDL 滤波器架构 = Direct form systolic")
    elif _same(_v, "Direct form transposed"):
        parts.append("HDL 滤波器架构 = Direct form transposed")
    else:
        parts.append("HDL 滤波器架构 = " + _one(_v))
    # Minimum number of cycles between valid input samples：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum number of cycles between valid input samples")
    if _v in (None, ''):
        parts.append("输入时序的串行化要求 = 1")
    else:
        parts.append("输入时序的串行化要求 = " + _one(_v))
    # Rounding mode：选择量，按文档取值分支
    _v = _get(values, "Rounding mode")
    if _v is None:
        parts.append("对输出进行类型转换的舍入模式 = Floor")
    elif _same(_v, "Floor"):
        parts.append("对输出进行类型转换的舍入模式 = Floor")
    elif _same(_v, "Ceiling"):
        parts.append("对输出进行类型转换的舍入模式 = Ceiling")
    elif _same(_v, "Convergent"):
        parts.append("对输出进行类型转换的舍入模式 = Convergent")
    elif _same(_v, "Nearest"):
        parts.append("对输出进行类型转换的舍入模式 = Nearest")
    elif _same(_v, "Round"):
        parts.append("对输出进行类型转换的舍入模式 = Round")
    elif _same(_v, "Zero"):
        parts.append("对输出进行类型转换的舍入模式 = Zero")
    else:
        parts.append("对输出进行类型转换的舍入模式 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("对输出进行类型转换的溢出处理 = 关")
    elif _on(_v):
        parts.append("对输出进行类型转换的溢出处理 = 开")
    else:
        parts.append("对输出进行类型转换的溢出处理 = 关")
    # Coefficients：选择量，按文档取值分支
    _v = _get(values, "Coefficients")
    if _v is None:
        parts.append("滤波器系数的数据类型 = Inherit: Same word length as input")
    elif _same(_v, "Inherit: Same word length as input"):
        parts.append("滤波器系数的数据类型 = Inherit: Same word length as input")
    else:
        parts.append("滤波器系数的数据类型 = " + _one(_v))
    # RateChange：选择量，按文档取值分支
    _v = _get(values, "RateChange")
    if _v is None:
        parts.append("速率变化因子的数据类型 = fixdt(0,16)")
    elif _same(_v, "fixdt(0,16)"):
        parts.append("速率变化因子的数据类型 = fixdt(0,16)")
    else:
        parts.append("速率变化因子的数据类型 = " + _one(_v))
    # Multiplicand：选择量，按文档取值分支
    _v = _get(values, "Multiplicand")
    if _v is None:
        parts.append("被乘数的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("被乘数的数据类型 = Inherit: Inherit via internal rule")
    else:
        parts.append("被乘数的数据类型 = " + _one(_v))
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("滤波器输出的数据类型 = Inherit: Same as first input")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("滤波器输出的数据类型 = Inherit: Same as first input")
    else:
        parts.append("滤波器输出的数据类型 = " + _one(_v))
    # Enable reset input port：开关量，if/else 分支
    _v = _get(values, "Enable reset input port")
    if _v is None:
        parts.append("启用复位输入端口的选项 = 关")
    elif _on(_v):
        parts.append("启用复位输入端口的选项 = 开")
    else:
        parts.append("启用复位输入端口的选项 = 关")
    # Use HDL global reset：开关量，if/else 分支
    _v = _get(values, "Use HDL global reset")
    if _v is None:
        parts.append("将数据路径寄存器连接到生成的 HDL 全局复位信号的选项 = 关")
    elif _on(_v):
        parts.append("将数据路径寄存器连接到生成的 HDL 全局复位信号的选项 = 开")
    else:
        parts.append("将数据路径寄存器连接到生成的 HDL 全局复位信号的选项 = 关")

