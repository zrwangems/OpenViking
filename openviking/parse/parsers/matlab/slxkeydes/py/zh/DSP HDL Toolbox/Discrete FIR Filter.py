# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP HDL Toolbox/Filtering/Discrete_FIR_Filter.md
"""块描述：Discrete FIR Filter（DSP HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Discrete FIR Filter"
TITLE = "Discrete FIR Filter"
TOOLBOX = "DSP HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP HDL Toolbox/Filtering/Discrete_FIR_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "有限脉冲响应滤波器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Discrete FIR Filter 模块对针对 HDL 代码生成优化的有限脉冲响应滤波器架构进行建模。该模块接受标量或基于帧的输入，支持多通道输入，并提供使用并行接口或存储器接口实现可编程系数的选项。该模块提供对硬件友好的接口，带有输入和输出控制信号。为了对生成的 HDL 代码进行周期精确仿真，该模块对架构延迟进行建模，包括流水线寄存器和资源共享。 该模块提供三种滤波器结构。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "输入数据 scalar | column vector | row vector"),
    ("valid", "input", "指示有效的输入数据 scalar"),
    ("coeff", "input", "滤波器系数（并行接口） real or complex row vector"),
    ("coeff", "input", "滤波器系数（Memory interface） real or complex scalar"),
    ("caddr", "input", "滤波器系数地址（Memory interface） scalar"),
    ("cwren", "input", "滤波器系数写使能（Memory interface） scalar"),
    ("cdone", "input", "滤波器系数写入完成（Memory interface） scalar"),
    ("reset", "input", "清除内部状态 scalar"),
    ("data", "output", "滤波后的输出数据 scalar | column vector | row vector"),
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
    ("Coefficient source", "Coefficient source", "滤波器系数的来源", "choice", "Property"),
    ("Coefficients", "Coefficients", "离散 FIR 滤波器系数", "value", "[0.5, 0.5]"),
    ("Coefficients prototype", "Coefficients prototype", "原型滤波器系数", "value", "[]"),
    ("Filter structure", "Filter structure", "HDL 滤波器架构", "choice", "Direct form systolic"),
    ("Specify serialization factor as", "Specify serialization factor as", "定义串行实现的规则", "value", "Minimum number of cycles between valid input samples"),
    ("Number of cycles", "Number of cycles", "输入时序的串行化要求", "value", "2"),
    ("Number of multipliers", "Number of multipliers", "资源使用的串行化要求", "value", "2"),
    ("Optimize symmetric coefficients", "Optimize symmetric coefficients", "使用基于帧的输入时共享对称系数的乘法器", "toggle", "on"),
    ("Rounding mode", "Rounding mode", "对输出进行类型转换的舍入模式", "choice", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "对输出进行类型转换的溢出处理", "toggle", "off"),
    ("Output", "Output", "滤波器输出的数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Enable reset input port", "Enable reset input port", "启用复位输入端口的选项", "toggle", "off"),
    ("Use HDL global reset", "Use HDL global reset", "将数据路径寄存器连接到生成的 HDL 全局复位信号的选项", "toggle", "off"),
    ("Coefficient multiplication", "Coefficient multiplication", "硬件中的系数乘法器实现", "choice", "Multiplier"),
    ("Use multiplier for +/- 1 and power of 2 coefficients", "Use multiplier for +/- 1 and power of 2 coefficients", "硬件中的特殊值系数乘法器实现", "toggle", "on"),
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
        parts.append("滤波器系数的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("滤波器系数的来源 = Property")
    elif _same(_v, "Input port (Parallel interface)"):
        parts.append("滤波器系数的来源 = Input port (Parallel interface)")
    elif _same(_v, "Input port (Memory interface)"):
        parts.append("滤波器系数的来源 = Input port (Memory interface)")
    else:
        parts.append("滤波器系数的来源 = " + _one(_v))
    # Coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients")
    if _v in (None, ''):
        parts.append("离散 FIR 滤波器系数 = [0.5, 0.5]")
    else:
        parts.append("离散 FIR 滤波器系数 = " + _one(_v))
    # Coefficients prototype：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients prototype")
    if _v in (None, ''):
        parts.append("原型滤波器系数 = []")
    else:
        parts.append("原型滤波器系数 = " + _one(_v))
    # Filter structure：选择量，按文档取值分支
    _v = _get(values, "Filter structure")
    if _v is None:
        parts.append("HDL 滤波器架构 = Direct form systolic")
    elif _same(_v, "Direct form systolic"):
        parts.append("HDL 滤波器架构 = Direct form systolic")
    elif _same(_v, "Direct form transposed"):
        parts.append("HDL 滤波器架构 = Direct form transposed")
    elif _same(_v, "Partly serial systolic"):
        parts.append("HDL 滤波器架构 = Partly serial systolic")
    else:
        parts.append("HDL 滤波器架构 = " + _one(_v))
    # Specify serialization factor as：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify serialization factor as")
    if _v in (None, ''):
        parts.append("定义串行实现的规则 = Minimum number of cycles between valid input samples")
    else:
        parts.append("定义串行实现的规则 = " + _one(_v))
    # Number of cycles：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of cycles")
    if _v in (None, ''):
        parts.append("输入时序的串行化要求 = 2")
    else:
        parts.append("输入时序的串行化要求 = " + _one(_v))
    # Number of multipliers：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of multipliers")
    if _v in (None, ''):
        parts.append("资源使用的串行化要求 = 2")
    else:
        parts.append("资源使用的串行化要求 = " + _one(_v))
    # Optimize symmetric coefficients：开关量，if/else 分支
    _v = _get(values, "Optimize symmetric coefficients")
    if _v is None:
        parts.append("使用基于帧的输入时共享对称系数的乘法器 = 开")
    elif _on(_v):
        parts.append("使用基于帧的输入时共享对称系数的乘法器 = 开")
    else:
        parts.append("使用基于帧的输入时共享对称系数的乘法器 = 关")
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
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("滤波器输出的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("滤波器输出的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same word length as input"):
        parts.append("滤波器输出的数据类型 = Inherit: Same word length as input")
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
    # Coefficient multiplication：选择量，按文档取值分支
    _v = _get(values, "Coefficient multiplication")
    if _v is None:
        parts.append("硬件中的系数乘法器实现 = Multiplier")
    elif _same(_v, "Multiplier"):
        parts.append("硬件中的系数乘法器实现 = Multiplier")
    elif _same(_v, "CSD/Factored-CSD"):
        parts.append("硬件中的系数乘法器实现 = CSD/Factored-CSD")
    else:
        parts.append("硬件中的系数乘法器实现 = " + _one(_v))
    # Use multiplier for +/- 1 and power of 2 coefficients：开关量，if/else 分支
    _v = _get(values, "Use multiplier for +/- 1 and power of 2 coefficients")
    if _v is None:
        parts.append("硬件中的特殊值系数乘法器实现 = 开")
    elif _on(_v):
        parts.append("硬件中的特殊值系数乘法器实现 = 开")
    else:
        parts.append("硬件中的特殊值系数乘法器实现 = 关")

