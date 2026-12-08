# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Deep Learning Toolbox/Deep Learning Layers/Input Layer Normalizations/Rescale_Symmetric_1D.md
"""块描述：Rescale-Symmetric 1D（Deep Learning Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Rescale-Symmetric 1D"
TITLE = "Rescale-Symmetric 1D"
TOOLBOX = "Deep Learning Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Deep Learning Toolbox/Deep Learning Layers/Input Layer Normalizations/Rescale_Symmetric_1D.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "带重缩放对称归一化的一维输入层"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Rescale-Symmetric 1D 模块将一维数据输入神经网络，并对输入进行重缩放，使其位于 [-1, 1] 范围内。 输入数据可以只有一维通道数据，也可以具有两个维度，按此顺序分别对应通道数据与时间步。 exportNetworkToSimulink 函数会生成此模块，以表示 Normalization 属性设置为 \"rescale-symmetric\" 的 featureInputLayer 或 sequenceInputLayer 对象。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入数据 2-dimensional array | 1-dimensional array"),
    ("Port_1", "output", "归一化后的输出数据 2-dimensional array | 1-dimensional array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Layer", "Layer", "对应的层对象", "choice", "layerObject"),
    ("Data format", "Data format", "输入数据的格式", "choice", "CT"),
    ("Output minimum", "Output minimum", "用于范围检查的最小输出值", "value", "[]"),
    ("Output maximum", "Output maximum", "用于范围检查的最大输出值", "value", "[]"),
    ("Output data type", "Output data type", "输出数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "用于防止定点工具覆盖输出数据类型的选项", "toggle", "off"),
    ("Output integer rounding mode", "Output integer rounding mode", "定点输出转换操作的舍入模式", "value", "Floor"),
    ("Output saturate on integer overflow", "Output saturate on integer overflow", "输出转换操作的溢出操作方式", "toggle", "off"),
    ("Min", "Min", "最小值的数据类型", "choice", "Inherit: Inherit via back propagation"),
    ("Max", "Max", "最大值的数据类型", "choice", "Inherit: Inherit via back propagation"),
    ("Divide output", "Divide output", "除法输出的数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Subtract Min Accumulator", "Subtract Min Accumulator", "SubtractMin 模块的累加器数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Subtract one Accumulator", "Subtract one Accumulator", "SubtractOne 模块的累加器数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Internal integer rounding mode", "Internal integer rounding mode", "内部定点运算的舍入模式", "value", "Floor"),
    ("Internal saturate on integer overflow", "Internal saturate on integer overflow", "内部模块操作的溢出操作方式", "toggle", "off"),
    ("Sample time", "Sample time", "用于指定采样时间的选项", "value", "-1"),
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
    # Layer：选择量，按文档取值分支
    _v = _get(values, "Layer")
    if _v is None:
        parts.append("对应的层对象 = layerObject")
    elif _same(_v, "layerObject"):
        parts.append("对应的层对象 = layerObject")
    elif _same(_v, "featureInputLayer object"):
        parts.append("对应的层对象 = featureInputLayer object")
    elif _same(_v, "sequenceInputLayer object"):
        parts.append("对应的层对象 = sequenceInputLayer object")
    else:
        parts.append("对应的层对象 = " + _one(_v))
    # Data format：选择量，按文档取值分支
    _v = _get(values, "Data format")
    if _v is None:
        parts.append("输入数据的格式 = CT")
    elif _same(_v, "CT"):
        parts.append("输入数据的格式 = CT")
    elif _same(_v, "C"):
        parts.append("输入数据的格式 = C")
    else:
        parts.append("输入数据的格式 = " + _one(_v))
    # Output minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的最小输出值 = []")
    else:
        parts.append("用于范围检查的最小输出值 = " + _one(_v))
    # Output maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的最大输出值 = []")
    else:
        parts.append("用于范围检查的最大输出值 = " + _one(_v))
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("输出数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("输出数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("输出数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("输出数据类型 = Inherit: Same as first input")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("用于防止定点工具覆盖输出数据类型的选项 = 关")
    elif _on(_v):
        parts.append("用于防止定点工具覆盖输出数据类型的选项 = 开")
    else:
        parts.append("用于防止定点工具覆盖输出数据类型的选项 = 关")
    # Output integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Output integer rounding mode")
    if _v in (None, ''):
        parts.append("定点输出转换操作的舍入模式 = Floor")
    else:
        parts.append("定点输出转换操作的舍入模式 = " + _one(_v))
    # Output saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Output saturate on integer overflow")
    if _v is None:
        parts.append("输出转换操作的溢出操作方式 = 关")
    elif _on(_v):
        parts.append("输出转换操作的溢出操作方式 = 开")
    else:
        parts.append("输出转换操作的溢出操作方式 = 关")
    # Min：选择量，按文档取值分支
    _v = _get(values, "Min")
    if _v is None:
        parts.append("最小值的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("最小值的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("最小值的数据类型 = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("最小值的数据类型 = " + _one(_v))
    # Max：选择量，按文档取值分支
    _v = _get(values, "Max")
    if _v is None:
        parts.append("最大值的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("最大值的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("最大值的数据类型 = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("最大值的数据类型 = " + _one(_v))
    # Divide output：选择量，按文档取值分支
    _v = _get(values, "Divide output")
    if _v is None:
        parts.append("除法输出的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("除法输出的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("除法输出的数据类型 = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Match scaling"):
        parts.append("除法输出的数据类型 = Inherit: Match scaling")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("除法输出的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("除法输出的数据类型 = Inherit: Same as first input")
    else:
        parts.append("除法输出的数据类型 = " + _one(_v))
    # Subtract Min Accumulator：选择量，按文档取值分支
    _v = _get(values, "Subtract Min Accumulator")
    if _v is None:
        parts.append("SubtractMin 模块的累加器数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("SubtractMin 模块的累加器数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("SubtractMin 模块的累加器数据类型 = Inherit: Same as first input")
    else:
        parts.append("SubtractMin 模块的累加器数据类型 = " + _one(_v))
    # Subtract one Accumulator：选择量，按文档取值分支
    _v = _get(values, "Subtract one Accumulator")
    if _v is None:
        parts.append("SubtractOne 模块的累加器数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("SubtractOne 模块的累加器数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("SubtractOne 模块的累加器数据类型 = Inherit: Same as first input")
    else:
        parts.append("SubtractOne 模块的累加器数据类型 = " + _one(_v))
    # Internal integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Internal integer rounding mode")
    if _v in (None, ''):
        parts.append("内部定点运算的舍入模式 = Floor")
    else:
        parts.append("内部定点运算的舍入模式 = " + _one(_v))
    # Internal saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Internal saturate on integer overflow")
    if _v is None:
        parts.append("内部模块操作的溢出操作方式 = 关")
    elif _on(_v):
        parts.append("内部模块操作的溢出操作方式 = 开")
    else:
        parts.append("内部模块操作的溢出操作方式 = 关")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("用于指定采样时间的选项 = -1")
    else:
        parts.append("用于指定采样时间的选项 = " + _one(_v))

