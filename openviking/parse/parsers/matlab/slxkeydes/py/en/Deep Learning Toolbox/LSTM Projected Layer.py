# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Deep Learning Toolbox/Deep Learning Layers/Sequence Layers/LSTM_Projected_Layer.md
"""块描述：LSTM Projected Layer（Deep Learning Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "LSTM Projected Layer"
TITLE = "LSTM Projected Layer"
TOOLBOX = "Deep Learning Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Deep Learning Toolbox/Deep Learning Layers/Sequence Layers/LSTM_Projected_Layer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Long short-term memory (LSTM) projected layer for recurrent neural network (RNN)"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The LSTM Projected Layer block represents a recurrent neural network (RNN) layer that learns long-term dependencies between time steps in time-series and sequence data in the CT format (two dimensions corresponding to channels and time st…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input data 2-dimensional array"),
    ("Port_1", "output", "Output data 2-dimensional array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Layer", "Layer", "Corresponding layer object", "choice", "layerObject"),
    ("Data format", "Data format", "Format of input data CT", "value", None),
    ("Stateful prediction", "Stateful prediction", "Whether to use stateful prediction", "toggle", "on"),
    ("Activation approximation method", "Activation approximation method", "Approximation method for computing activation function output", "choice", "None"),
    ("Output minimum", "Output minimum", "Minimum output value for range checking", "value", "[]"),
    ("Output maximum", "Output maximum", "Maximum output value for range checking", "value", "[]"),
    ("Output data type", "Output data type", "Data type of output", "choice", "Inherit: Inherit via internal rule"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "Option to prevent fixed-point tools from overriding Output data type", "toggle", "off"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
    ("Input weights", "Input weights", "Data type of input weights", "choice", "Inherit: Inherit via back propagation"),
    ("Recurrent weights", "Recurrent weights", "Data type of recurrent weights", "choice", "Inherit: Inherit via back propagation"),
    ("Bias", "Bias", "Data type of bias", "choice", "Inherit: Inherit via back propagation"),
    ("Input projector weights", "Input projector weights", "Data type of input projector weights", "choice", "Inherit: Inherit via back propagation"),
    ("Output projector weights", "Output projector weights", "Data type of output projector weights", "choice", "Inherit: Inherit via back propagation"),
    ("Initial cell state", "Initial cell state", "Data type of initial cell state", "choice", "Inherit: Inherit via back propagation"),
    ("Cell state", "Cell state", "Data type of cell state", "choice", "Inherit: Inherit via internal rule"),
    ("Initial hidden state", "Initial hidden state", "Data type of initial hidden state", "choice", "Inherit: Inherit via back propagation"),
    ("Hidden state", "Hidden state", "Data type of hidden state", "choice", "Inherit: Inherit via internal rule"),
    ("Input weights matrix multiply output", "Input weights matrix multiply output", "Data type of input weights matrix multiply output", "choice", "Inherit: Inherit via internal rule"),
    ("Recurrent weights matrix multiply output", "Recurrent weights matrix multiply output", "Data type of recurrent weights matrix multiply output", "choice", "Inherit: Inherit via internal rule"),
    ("Input projector weights matrix multiply output", "Input projector weights matrix multiply output", "Data type of input projector weights matrix multiply output", "choice", "Inherit: Inherit via internal rule"),
    ("Output projector weights matrix multiply output", "Output projector weights matrix multiply output", "Data type of output projector weights matrix multiply output", "choice", "Inherit: Inherit via internal rule"),
    ("Linear gate accumulator", "Linear gate accumulator", "Data type of linear gate accumulator", "choice", "Inherit: Inherit via internal rule"),
    ("Linear gate add output", "Linear gate add output", "Data type of linear gate sum", "choice", "Inherit: Same as first input"),
    ("Gate activation output", "Gate activation output", "Data type of gate activation output", "choice", "Inherit: Inherit via internal rule"),
    ("State activation output", "State activation output", "Data type of state activation output", "choice", "'Inherit: Inherit via internal rule'"),
    ("Cell state product output", "Cell state product output", "Data type of cell state product", "choice", "Inherit: Inherit via internal rule"),
    ("Cell state accumulator", "Cell state accumulator", "Data type of cell state accumulator", "choice", "Inherit: Inherit via internal rule"),
    ("Sample time", "Sample time", "Option to specify sample time", "value", "-1"),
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
        parts.append("Corresponding layer object = layerObject")
    elif _same(_v, "layerObject"):
        parts.append("Corresponding layer object = layerObject")
    elif _same(_v, "lstmProjectedLayer object"):
        parts.append("Corresponding layer object = lstmProjectedLayer object")
    else:
        parts.append("Corresponding layer object = " + _one(_v))
    # Data format：要填值或数据，取实例值或占位符
    _v = _get(values, "Data format")
    if _v not in (None, ''):
        parts.append("Format of input data CT = " + _one(_v))
    # Stateful prediction：开关量，if/else 分支
    _v = _get(values, "Stateful prediction")
    if _v is None:
        parts.append("Whether to use stateful prediction = on")
    elif _on(_v):
        parts.append("Whether to use stateful prediction = on")
    else:
        parts.append("Whether to use stateful prediction = off")
    # Activation approximation method：选择量，按文档取值分支
    _v = _get(values, "Activation approximation method")
    if _v is None:
        parts.append("Approximation method for computing activation function output = None")
    elif _same(_v, "None"):
        parts.append("Approximation method for computing activation function output = None")
    elif _same(_v, "CORDIC"):
        parts.append("Approximation method for computing activation function output = CORDIC")
    elif _same(_v, "Lookup"):
        parts.append("Approximation method for computing activation function output = Lookup")
    else:
        parts.append("Approximation method for computing activation function output = " + _one(_v))
    # Output minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output minimum")
    if _v in (None, ''):
        parts.append("Minimum output value for range checking = []")
    else:
        parts.append("Minimum output value for range checking = " + _one(_v))
    # Output maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output maximum")
    if _v in (None, ''):
        parts.append("Maximum output value for range checking = []")
    else:
        parts.append("Maximum output value for range checking = " + _one(_v))
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("Data type of output = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Data type of output = Inherit: Inherit via internal rule")
    else:
        parts.append("Data type of output = " + _one(_v))
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("Option to prevent fixed-point tools from overriding Output data type = off")
    elif _on(_v):
        parts.append("Option to prevent fixed-point tools from overriding Output data type = on")
    else:
        parts.append("Option to prevent fixed-point tools from overriding Output data type = off")
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode for fixed-point operations = Floor")
    else:
        parts.append("Rounding mode for fixed-point operations = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Method of overflow action = off")
    elif _on(_v):
        parts.append("Method of overflow action = on")
    else:
        parts.append("Method of overflow action = off")
    # Input weights：选择量，按文档取值分支
    _v = _get(values, "Input weights")
    if _v is None:
        parts.append("Data type of input weights = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("Data type of input weights = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("Data type of input weights = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("Data type of input weights = " + _one(_v))
    # Recurrent weights：选择量，按文档取值分支
    _v = _get(values, "Recurrent weights")
    if _v is None:
        parts.append("Data type of recurrent weights = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("Data type of recurrent weights = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("Data type of recurrent weights = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("Data type of recurrent weights = " + _one(_v))
    # Bias：选择量，按文档取值分支
    _v = _get(values, "Bias")
    if _v is None:
        parts.append("Data type of bias = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("Data type of bias = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("Data type of bias = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("Data type of bias = " + _one(_v))
    # Input projector weights：选择量，按文档取值分支
    _v = _get(values, "Input projector weights")
    if _v is None:
        parts.append("Data type of input projector weights = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("Data type of input projector weights = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("Data type of input projector weights = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("Data type of input projector weights = " + _one(_v))
    # Output projector weights：选择量，按文档取值分支
    _v = _get(values, "Output projector weights")
    if _v is None:
        parts.append("Data type of output projector weights = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("Data type of output projector weights = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("Data type of output projector weights = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("Data type of output projector weights = " + _one(_v))
    # Initial cell state：选择量，按文档取值分支
    _v = _get(values, "Initial cell state")
    if _v is None:
        parts.append("Data type of initial cell state = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("Data type of initial cell state = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("Data type of initial cell state = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("Data type of initial cell state = " + _one(_v))
    # Cell state：选择量，按文档取值分支
    _v = _get(values, "Cell state")
    if _v is None:
        parts.append("Data type of cell state = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Data type of cell state = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("Data type of cell state = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Keep LSB"):
        parts.append("Data type of cell state = Inherit: Keep LSB")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("Data type of cell state = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("Data type of cell state = Inherit: Same as first input")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("Data type of cell state = Inherit: Same as accumulator")
    else:
        parts.append("Data type of cell state = " + _one(_v))
    # Initial hidden state：选择量，按文档取值分支
    _v = _get(values, "Initial hidden state")
    if _v is None:
        parts.append("Data type of initial hidden state = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("Data type of initial hidden state = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit from 'Constant value'"):
        parts.append("Data type of initial hidden state = Inherit: Inherit from 'Constant value'")
    else:
        parts.append("Data type of initial hidden state = " + _one(_v))
    # Hidden state：选择量，按文档取值分支
    _v = _get(values, "Hidden state")
    if _v is None:
        parts.append("Data type of hidden state = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Data type of hidden state = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("Data type of hidden state = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Match scaling"):
        parts.append("Data type of hidden state = Inherit: Match scaling")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("Data type of hidden state = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("Data type of hidden state = Inherit: Same as first input")
    else:
        parts.append("Data type of hidden state = " + _one(_v))
    # Input weights matrix multiply output：选择量，按文档取值分支
    _v = _get(values, "Input weights matrix multiply output")
    if _v is None:
        parts.append("Data type of input weights matrix multiply output = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Data type of input weights matrix multiply output = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("Data type of input weights matrix multiply output = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Match scaling"):
        parts.append("Data type of input weights matrix multiply output = Inherit: Match scaling")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("Data type of input weights matrix multiply output = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("Data type of input weights matrix multiply output = Inherit: Same as first input")
    else:
        parts.append("Data type of input weights matrix multiply output = " + _one(_v))
    # Recurrent weights matrix multiply output：选择量，按文档取值分支
    _v = _get(values, "Recurrent weights matrix multiply output")
    if _v is None:
        parts.append("Data type of recurrent weights matrix multiply output = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Data type of recurrent weights matrix multiply output = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("Data type of recurrent weights matrix multiply output = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Match scaling"):
        parts.append("Data type of recurrent weights matrix multiply output = Inherit: Match scaling")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("Data type of recurrent weights matrix multiply output = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("Data type of recurrent weights matrix multiply output = Inherit: Same as first input")
    else:
        parts.append("Data type of recurrent weights matrix multiply output = " + _one(_v))
    # Input projector weights matrix multiply output：选择量，按文档取值分支
    _v = _get(values, "Input projector weights matrix multiply output")
    if _v is None:
        parts.append("Data type of input projector weights matrix multiply output = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Data type of input projector weights matrix multiply output = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("Data type of input projector weights matrix multiply output = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Match scaling"):
        parts.append("Data type of input projector weights matrix multiply output = Inherit: Match scaling")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("Data type of input projector weights matrix multiply output = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("Data type of input projector weights matrix multiply output = Inherit: Same as first input")
    else:
        parts.append("Data type of input projector weights matrix multiply output = " + _one(_v))
    # Output projector weights matrix multiply output：选择量，按文档取值分支
    _v = _get(values, "Output projector weights matrix multiply output")
    if _v is None:
        parts.append("Data type of output projector weights matrix multiply output = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Data type of output projector weights matrix multiply output = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("Data type of output projector weights matrix multiply output = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Match scaling"):
        parts.append("Data type of output projector weights matrix multiply output = Inherit: Match scaling")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("Data type of output projector weights matrix multiply output = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("Data type of output projector weights matrix multiply output = Inherit: Same as first input")
    else:
        parts.append("Data type of output projector weights matrix multiply output = " + _one(_v))
    # Linear gate accumulator：选择量，按文档取值分支
    _v = _get(values, "Linear gate accumulator")
    if _v is None:
        parts.append("Data type of linear gate accumulator = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Data type of linear gate accumulator = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("Data type of linear gate accumulator = Inherit: Same as first input")
    else:
        parts.append("Data type of linear gate accumulator = " + _one(_v))
    # Linear gate add output：选择量，按文档取值分支
    _v = _get(values, "Linear gate add output")
    if _v is None:
        parts.append("Data type of linear gate sum = Inherit: Same as first input")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("Data type of linear gate sum = Inherit: Same as first input")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("Data type of linear gate sum = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Keep LSB"):
        parts.append("Data type of linear gate sum = Inherit: Keep LSB")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("Data type of linear gate sum = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Data type of linear gate sum = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as accumulator"):
        parts.append("Data type of linear gate sum = Inherit: Same as accumulator")
    else:
        parts.append("Data type of linear gate sum = " + _one(_v))
    # Gate activation output：选择量，按文档取值分支
    _v = _get(values, "Gate activation output")
    if _v is None:
        parts.append("Data type of gate activation output = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Data type of gate activation output = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("Data type of gate activation output = Inherit: Same as first input")
    else:
        parts.append("Data type of gate activation output = " + _one(_v))
    # State activation output：选择量，按文档取值分支
    _v = _get(values, "State activation output")
    if _v is None:
        parts.append("Data type of state activation output = 'Inherit: Inherit via internal rule'")
    elif _same(_v, "'Inherit: Inherit via internal rule'"):
        parts.append("Data type of state activation output = 'Inherit: Inherit via internal rule'")
    elif _same(_v, "'Inherit: Same as first input'"):
        parts.append("Data type of state activation output = 'Inherit: Same as first input'")
    else:
        parts.append("Data type of state activation output = " + _one(_v))
    # Cell state product output：选择量，按文档取值分支
    _v = _get(values, "Cell state product output")
    if _v is None:
        parts.append("Data type of cell state product = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Data type of cell state product = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Keep MSB"):
        parts.append("Data type of cell state product = Inherit: Keep MSB")
    elif _same(_v, "Inherit: Inherit via back propagation"):
        parts.append("Data type of cell state product = Inherit: Inherit via back propagation")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("Data type of cell state product = Inherit: Same as first input")
    else:
        parts.append("Data type of cell state product = " + _one(_v))
    # Cell state accumulator：选择量，按文档取值分支
    _v = _get(values, "Cell state accumulator")
    if _v is None:
        parts.append("Data type of cell state accumulator = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Data type of cell state accumulator = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as first input"):
        parts.append("Data type of cell state accumulator = Inherit: Same as first input")
    else:
        parts.append("Data type of cell state accumulator = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Option to specify sample time = -1")
    else:
        parts.append("Option to specify sample time = " + _one(_v))

