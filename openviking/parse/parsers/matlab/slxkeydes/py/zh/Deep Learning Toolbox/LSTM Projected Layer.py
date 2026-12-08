# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Deep Learning Toolbox/Deep Learning Layers/Sequence Layers/LSTM_Projected_Layer.md
"""块描述：LSTM Projected Layer（Deep Learning Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "LSTM Projected Layer"
TITLE = "LSTM Projected Layer"
TOOLBOX = "Deep Learning Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Deep Learning Toolbox/Deep Learning Layers/Sequence Layers/LSTM_Projected_Layer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "用于循环神经网络 (RNN) 的长短期记忆 (LSTM) 投影层"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "LSTM Projected Layer 模块表示一个循环神经网络 (RNN) 层，该层使用投影可学习权重来学习时间序列和序列数据中时间步之间的长期依赖关系，数据格式为 CT（两个维度按顺序分别对应通道和时间步）。 要压缩深度学习网络，您可以使用*投影层*。投影层是一种深度学习层，可通过减少存储的可学习参数数量来实现压缩。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入数据 2-dimensional array"),
    ("Port_1", "output", "输出数据 2-dimensional array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Layer", "Layer", "对应的层对象", "choice", "layerObject"),
    ("Data format", "Data format", "输入数据的格式 CT", "value", None),
    ("Stateful prediction", "Stateful prediction", "是否使用有状态预测", "toggle", "on"),
    ("Activation approximation method", "Activation approximation method", "计算激活函数输出的近似方法", "choice", "None"),
    ("Output minimum", "Output minimum", "用于范围检查的最小输出值", "value", "[]"),
    ("Output maximum", "Output maximum", "用于范围检查的最大输出值", "value", "[]"),
    ("Output data type", "Output data type", "输出数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "用于防止定点工具覆盖输出数据类型的选项", "toggle", "off"),
    ("Integer rounding mode", "Integer rounding mode", "定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "溢出操作的方法", "toggle", "off"),
    ("Input weights", "Input weights", "输入权重的数据类型", "choice", "Inherit: Inherit via back propagation"),
    ("Recurrent weights", "Recurrent weights", "循环权重的数据类型", "choice", "Inherit: Inherit via back propagation"),
    ("Bias", "Bias", "偏置的数据类型", "choice", "Inherit: Inherit via back propagation"),
    ("Input projector weights", "Input projector weights", "输入投影权重的数据类型", "choice", "Inherit: Inherit via back propagation"),
    ("Output projector weights", "Output projector weights", "输出投影权重的数据类型", "choice", "Inherit: Inherit via back propagation"),
    ("Initial cell state", "Initial cell state", "初始单元状态的数据类型", "choice", "Inherit: Inherit via back propagation"),
    ("Cell state", "Cell state", "单元状态的数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Initial hidden state", "Initial hidden state", "初始隐藏状态的数据类型", "choice", "Inherit: Inherit via back propagation"),
    ("Hidden state", "Hidden state", "隐藏状态的数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Input weights matrix multiply output", "Input weights matrix multiply output", "输入权重矩阵乘法输出的数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Recurrent weights matrix multiply output", "Recurrent weights matrix multiply output", "循环权重矩阵乘法输出的数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Input projector weights matrix multiply output", "Input projector weights matrix multiply output", "输入投影权重矩阵乘法输出的数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Output projector weights matrix multiply output", "Output projector weights matrix multiply output", "输出投影权重矩阵乘法输出的数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Linear gate accumulator", "Linear gate accumulator", "线性门累加器的数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Linear gate add output", "Linear gate add output", "线性门求和的数据类型", "choice", "Inherit: Same as first input"),
    ("Gate activation output", "Gate activation output", "门激活输出的数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("State activation output", "State activation output", "状态激活输出的数据类型", "choice", "'Inherit: Inherit via internal rule'"),
    ("Cell state product output", "Cell state product output", "细胞状态乘积的数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Cell state accumulator", "Cell state accumulator", "细胞状态累加器的数据类型", "choice", "Inherit: Inherit via internal rule"),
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
    elif _same(_v, "lstmProjectedLayer object"):
        parts.append("对应的层对象 = lstmProjectedLayer object")
    else:
        parts.append("对应的层对象 = " + _one(_v))
    # Data format：要填值或数据，取实例值或占位符
    _v = _get(values, "Data format")
    if _v not in (None, ''):
        parts.append("输入数据的格式 CT = " + _one(_v))
    # Stateful prediction：开关量，if/else 分支
    _v = _get(values, "Stateful prediction")
    if _v is None:
        parts.append("是否使用有状态预测 = 开")
    elif _on(_v):
        parts.append("是否使用有状态预测 = 开")
    else:
        parts.append("是否使用有状态预测 = 关")
    # Activation approximation method：选择量，按文档取值分支
    _v = _get(values, "Activation approximation method")
    if _v is None:
        parts.append("计算激活函数输出的近似方法 = None")
    elif _same(_v, "None"):
        parts.append("计算激活函数输出的近似方法 = None")
    elif _same(_v, "CORDIC"):
        parts.append("计算激活函数输出的近似方法 = CORDIC")
    elif _same(_v, "Lookup"):
        parts.append("计算激活函数输出的近似方法 = Lookup")
    else:
        parts.append("计算激活函数输出的近似方法 = " + _one(_v))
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
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("定点运算的舍入模式 = Floor")
    else:
        parts.append("定点运算的舍入模式 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("溢出操作的方法 = 关")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")
    # Input weights：选择量，按文档取值分支
    _v = _get(values, "Input weights")
    if _v is None:
        parts.append("输入权重的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("输入权重的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("输入权重的数据类型 = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("输入权重的数据类型 = " + _one(_v))
    # Recurrent weights：选择量，按文档取值分支
    _v = _get(values, "Recurrent weights")
    if _v is None:
        parts.append("循环权重的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("循环权重的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("循环权重的数据类型 = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("循环权重的数据类型 = " + _one(_v))
    # Bias：选择量，按文档取值分支
    _v = _get(values, "Bias")
    if _v is None:
        parts.append("偏置的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("偏置的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("偏置的数据类型 = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("偏置的数据类型 = " + _one(_v))
    # Input projector weights：选择量，按文档取值分支
    _v = _get(values, "Input projector weights")
    if _v is None:
        parts.append("输入投影权重的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("输入投影权重的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("输入投影权重的数据类型 = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("输入投影权重的数据类型 = " + _one(_v))
    # Output projector weights：选择量，按文档取值分支
    _v = _get(values, "Output projector weights")
    if _v is None:
        parts.append("输出投影权重的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("输出投影权重的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("输出投影权重的数据类型 = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("输出投影权重的数据类型 = " + _one(_v))
    # Initial cell state：选择量，按文档取值分支
    _v = _get(values, "Initial cell state")
    if _v is None:
        parts.append("初始单元状态的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("初始单元状态的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("初始单元状态的数据类型 = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("初始单元状态的数据类型 = " + _one(_v))
    # Cell state：选择量，按文档取值分支
    _v = _get(values, "Cell state")
    if _v is None:
        parts.append("单元状态的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("单元状态的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("单元状态的数据类型 = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Keep LSB"):
        parts.append("单元状态的数据类型 = Inherit: Keep LSB")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("单元状态的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("单元状态的数据类型 = Inherit: Same as first input")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("单元状态的数据类型 = Inherit: Same as accumulator")
    else:
        parts.append("单元状态的数据类型 = " + _one(_v))
    # Initial hidden state：选择量，按文档取值分支
    _v = _get(values, "Initial hidden state")
    if _v is None:
        parts.append("初始隐藏状态的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("初始隐藏状态的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("初始隐藏状态的数据类型 = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("初始隐藏状态的数据类型 = " + _one(_v))
    # Hidden state：选择量，按文档取值分支
    _v = _get(values, "Hidden state")
    if _v is None:
        parts.append("隐藏状态的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("隐藏状态的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("隐藏状态的数据类型 = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Match scaling"):
        parts.append("隐藏状态的数据类型 = Inherit: Match scaling")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("隐藏状态的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("隐藏状态的数据类型 = Inherit: Same as first input")
    else:
        parts.append("隐藏状态的数据类型 = " + _one(_v))
    # Input weights matrix multiply output：选择量，按文档取值分支
    _v = _get(values, "Input weights matrix multiply output")
    if _v is None:
        parts.append("输入权重矩阵乘法输出的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("输入权重矩阵乘法输出的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("输入权重矩阵乘法输出的数据类型 = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Match scaling"):
        parts.append("输入权重矩阵乘法输出的数据类型 = Inherit: Match scaling")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("输入权重矩阵乘法输出的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("输入权重矩阵乘法输出的数据类型 = Inherit: Same as first input")
    else:
        parts.append("输入权重矩阵乘法输出的数据类型 = " + _one(_v))
    # Recurrent weights matrix multiply output：选择量，按文档取值分支
    _v = _get(values, "Recurrent weights matrix multiply output")
    if _v is None:
        parts.append("循环权重矩阵乘法输出的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("循环权重矩阵乘法输出的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("循环权重矩阵乘法输出的数据类型 = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Match scaling"):
        parts.append("循环权重矩阵乘法输出的数据类型 = Inherit: Match scaling")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("循环权重矩阵乘法输出的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("循环权重矩阵乘法输出的数据类型 = Inherit: Same as first input")
    else:
        parts.append("循环权重矩阵乘法输出的数据类型 = " + _one(_v))
    # Input projector weights matrix multiply output：选择量，按文档取值分支
    _v = _get(values, "Input projector weights matrix multiply output")
    if _v is None:
        parts.append("输入投影权重矩阵乘法输出的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("输入投影权重矩阵乘法输出的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("输入投影权重矩阵乘法输出的数据类型 = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Match scaling"):
        parts.append("输入投影权重矩阵乘法输出的数据类型 = Inherit: Match scaling")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("输入投影权重矩阵乘法输出的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("输入投影权重矩阵乘法输出的数据类型 = Inherit: Same as first input")
    else:
        parts.append("输入投影权重矩阵乘法输出的数据类型 = " + _one(_v))
    # Output projector weights matrix multiply output：选择量，按文档取值分支
    _v = _get(values, "Output projector weights matrix multiply output")
    if _v is None:
        parts.append("输出投影权重矩阵乘法输出的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("输出投影权重矩阵乘法输出的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("输出投影权重矩阵乘法输出的数据类型 = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Match scaling"):
        parts.append("输出投影权重矩阵乘法输出的数据类型 = Inherit: Match scaling")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("输出投影权重矩阵乘法输出的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("输出投影权重矩阵乘法输出的数据类型 = Inherit: Same as first input")
    else:
        parts.append("输出投影权重矩阵乘法输出的数据类型 = " + _one(_v))
    # Linear gate accumulator：选择量，按文档取值分支
    _v = _get(values, "Linear gate accumulator")
    if _v is None:
        parts.append("线性门累加器的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("线性门累加器的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("线性门累加器的数据类型 = Inherit: Same as first input")
    else:
        parts.append("线性门累加器的数据类型 = " + _one(_v))
    # Linear gate add output：选择量，按文档取值分支
    _v = _get(values, "Linear gate add output")
    if _v is None:
        parts.append("线性门求和的数据类型 = Inherit: Same as first input")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("线性门求和的数据类型 = Inherit: Same as first input")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("线性门求和的数据类型 = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Keep LSB"):
        parts.append("线性门求和的数据类型 = Inherit: Keep LSB")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("线性门求和的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("线性门求和的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("线性门求和的数据类型 = Inherit: Same as accumulator")
    else:
        parts.append("线性门求和的数据类型 = " + _one(_v))
    # Gate activation output：选择量，按文档取值分支
    _v = _get(values, "Gate activation output")
    if _v is None:
        parts.append("门激活输出的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("门激活输出的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("门激活输出的数据类型 = Inherit: Same as first input")
    else:
        parts.append("门激活输出的数据类型 = " + _one(_v))
    # State activation output：选择量，按文档取值分支
    _v = _get(values, "State activation output")
    if _v is None:
        parts.append("状态激活输出的数据类型 = 'Inherit: Inherit via internal rule'")
    elif _same(_v, "'Inherit: Inherit via internal rule'"):
        parts.append("状态激活输出的数据类型 = 'Inherit: Inherit via internal rule'")
    elif _same(_v, "'Inherit: Same as first input'"):
        parts.append("状态激活输出的数据类型 = 'Inherit: Same as first input'")
    else:
        parts.append("状态激活输出的数据类型 = " + _one(_v))
    # Cell state product output：选择量，按文档取值分支
    _v = _get(values, "Cell state product output")
    if _v is None:
        parts.append("细胞状态乘积的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("细胞状态乘积的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("细胞状态乘积的数据类型 = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("细胞状态乘积的数据类型 = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("细胞状态乘积的数据类型 = Inherit: Same as first input")
    else:
        parts.append("细胞状态乘积的数据类型 = " + _one(_v))
    # Cell state accumulator：选择量，按文档取值分支
    _v = _get(values, "Cell state accumulator")
    if _v is None:
        parts.append("细胞状态累加器的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("细胞状态累加器的数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("细胞状态累加器的数据类型 = Inherit: Same as first input")
    else:
        parts.append("细胞状态累加器的数据类型 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("用于指定采样时间的选项 = -1")
    else:
        parts.append("用于指定采样时间的选项 = " + _one(_v))

