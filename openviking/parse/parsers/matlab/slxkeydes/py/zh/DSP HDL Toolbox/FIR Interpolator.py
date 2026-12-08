# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP HDL Toolbox/Filtering/FIR_Interpolator.md
"""块描述：FIR Interpolator（DSP HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FIR Interpolator"
TITLE = "FIR Interpolator"
TOOLBOX = "DSP HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP HDL Toolbox/Filtering/FIR_Interpolator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "有限脉冲响应 (FIR) 插值滤波器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "FIR Interpolator 模块实现针对 HDL 代码生成优化的单速率多相 FIR 插值滤波器。该模块提供带有输入和输出控制信号的硬件友好接口。为了对生成的 HDL 代码进行周期精确仿真，该模块会对架构延迟（包括流水线寄存器和资源共享）进行建模。 该模块接受标量或向量输入，并根据插值因子和输入样本之间的周期数输出标量或向量。该模块使用 InterpolationFactor 个子滤波器实现多相分解。如果输入样本之间存在规则间隔，则滤波器可以实现串行架构。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "输入数据 real or complex scalar or vector"),
    ("valid", "input", "指示有效的输入数据 scalar"),
    ("coeff", "input", "滤波器系数 real or complex row vector"),
    ("reset", "input", "清除内部状态 scalar"),
    ("data", "output", "插值输出数据 real or complex scalar or vector"),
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
    ("Coefficients", "Coefficients", "FIR 滤波器系数", "value", "fir1(35,0.4)"),
    ("Coefficients prototype", "Coefficients prototype", "原型滤波器系数", "value", "[]"),
    ("Filter structure", "Filter structure", "HDL 滤波器架构", "choice", "Direct form systolic"),
    ("Interpolation factor", "Interpolation factor", "插值因子", "value", "2"),
    ("Minimum number of cycles between valid input samples", "Minimum number of cycles between valid input samples", "输入时序的串行化要求", "value", "1"),
    ("Optimize symmetric coefficients", "Optimize symmetric coefficients", "共享对称系数的乘法器", "toggle", "on"),
    ("Rounding mode", "Rounding mode", "对输出进行类型转换的舍入模式", "choice", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "对输出进行类型转换的溢出处理", "toggle", "off"),
    ("Output", "Output", "滤波器输出的数据类型", "choice", "Inherit: Inherit via internal rule"),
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
    # Coefficient source：选择量，按文档取值分支
    _v = _get(values, "Coefficient source")
    if _v is None:
        parts.append("滤波器系数的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("滤波器系数的来源 = Property")
    elif _same(_v, "Input port (Parallel interface)"):
        parts.append("滤波器系数的来源 = Input port (Parallel interface)")
    else:
        parts.append("滤波器系数的来源 = " + _one(_v))
    # Coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients")
    if _v in (None, ''):
        parts.append("FIR 滤波器系数 = fir1(35,0.4)")
    else:
        parts.append("FIR 滤波器系数 = " + _one(_v))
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
    else:
        parts.append("HDL 滤波器架构 = " + _one(_v))
    # Interpolation factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Interpolation factor")
    if _v in (None, ''):
        parts.append("插值因子 = 2")
    else:
        parts.append("插值因子 = " + _one(_v))
    # Minimum number of cycles between valid input samples：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum number of cycles between valid input samples")
    if _v in (None, ''):
        parts.append("输入时序的串行化要求 = 1")
    else:
        parts.append("输入时序的串行化要求 = " + _one(_v))
    # Optimize symmetric coefficients：开关量，if/else 分支
    _v = _get(values, "Optimize symmetric coefficients")
    if _v is None:
        parts.append("共享对称系数的乘法器 = 开")
    elif _on(_v):
        parts.append("共享对称系数的乘法器 = 开")
    else:
        parts.append("共享对称系数的乘法器 = 关")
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

