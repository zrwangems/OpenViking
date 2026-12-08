# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Statistics and Machine Learning Toolbox/Regression/RegressionGP_Predict.md
"""块描述：RegressionGP Predict（Statistics and Machine Learning Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "RegressionGP Predict"
TITLE = "RegressionGP Predict"
TOOLBOX = "Statistics and Machine Learning Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Statistics and Machine Learning Toolbox/Regression/RegressionGP_Predict.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用高斯过程 (GP) 回归模型预测响应"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "RegressionGP Predict 模块使用高斯过程 (GP) 回归对象（RegressionGP 或 CompactRegressionGP）预测响应。 通过指定包含训练后回归对象的工作区变量名称，将该对象导入模块。输入端口 x 接收一个观测值（预测变量数据），输出端口 yfit 返回该观测值的预测响应。可选输出 ysd 和 yint 分别返回响应的标准差和预测区间。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "预测变量数据 row vector | column vector"),
    ("yfit", "output", "预测响应 scalar"),
    ("ysd", "output", "响应的标准差 scalar"),
    ("yint", "output", "响应的预测区间 1-by-2 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Select trained machine learning model", "Select trained machine learning model", "高斯过程回归模型", "choice", "gpMdl"),
    ("Add output port for estimated standard deviation", "Add output port for estimated standard deviation", "用于标准差的可选输出端口", "toggle", "off"),
    ("Add output port for prediction intervals", "Add output port for prediction intervals", "用于预测区间的可选输出端口", "toggle", "off"),
    ("Alpha", "Alpha", "显著性水平", "value", "0.05"),
    ("Integer rounding mode", "Integer rounding mode", "定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "溢出操作的方法", "toggle", "off"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("Output data type", "Output data type", "yfit 输出的数据类型", "value", "Inherit: auto"),
    ("Output data type Minimum", "Output data type Minimum", "用于范围检查的 yfit 输出最小值", "value", "[]"),
    ("Output data type Maximum", "Output data type Maximum", "用于范围检查的 yfit 输出最大值", "value", "[]"),
    ("Output standard deviation data type", "Output standard deviation data type", "ysd 输出的数据类型", "value", "Inherit: auto"),
    ("Output standard deviation data type Minimum", "Output standard deviation data type Minimum", "用于范围检查的 ysd 输出最小值", "value", "[]"),
    ("Output standard deviation data type Maximum", "Output standard deviation data type Maximum", "用于范围检查的 ysd 输出最大值", "value", "[]"),
    ("Output prediction intervals data type", "Output prediction intervals data type", "yint 输出的数据类型", "value", "Inherit: auto"),
    ("Output prediction intervals data type Minimum", "Output prediction intervals data type Minimum", "用于范围检查的 yint 输出最小值", "value", "[]"),
    ("Output prediction intervals data type Maximum", "Output prediction intervals data type Maximum", "用于范围检查的 yint 输出最大值", "value", "[]"),
    ("Kernel data type", "Kernel data type", "核函数的数据类型", "value", "Inherit: auto"),
    ("Kernel data type Minimum", "Kernel data type Minimum", "核函数的最小值", "value", "[]"),
    ("Kernel data type Maximum", "Kernel data type Maximum", "核函数的最大值", "value", "[]"),
    ("Distance data type", "Distance data type", "计算核距离的方法的数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Distance data type Minimum", "Distance data type Minimum", "核距离的最小值", "value", "[]"),
    ("Distance data type Maximum", "Distance data type Maximum", "核距离的最大值", "value", "[]"),
    ("Basis data type", "Basis data type", "基函数的数据类型", "value", "Inherit: auto"),
    ("Basis data type Minimum", "Basis data type Minimum", "基函数的最小值", "value", "[]"),
    ("Basis data type Maximum", "Basis data type Maximum", "基函数的最大值", "value", "[]"),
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
    # Select trained machine learning model：选择量，按文档取值分支
    _v = _get(values, "Select trained machine learning model")
    if _v is None:
        parts.append("高斯过程回归模型 = gpMdl")
    elif _same(_v, "gpMdl"):
        parts.append("高斯过程回归模型 = gpMdl")
    elif _same(_v, "RegressionGP"):
        parts.append("高斯过程回归模型 = RegressionGP")
    elif _same(_v, "CompactRegressionGP"):
        parts.append("高斯过程回归模型 = CompactRegressionGP")
    else:
        parts.append("高斯过程回归模型 = " + _one(_v))
    # Add output port for estimated standard deviation：开关量，if/else 分支
    _v = _get(values, "Add output port for estimated standard deviation")
    if _v is None:
        parts.append("用于标准差的可选输出端口 = 关")
    elif _on(_v):
        parts.append("用于标准差的可选输出端口 = 开")
    else:
        parts.append("用于标准差的可选输出端口 = 关")
    # Add output port for prediction intervals：开关量，if/else 分支
    _v = _get(values, "Add output port for prediction intervals")
    if _v is None:
        parts.append("用于预测区间的可选输出端口 = 关")
    elif _on(_v):
        parts.append("用于预测区间的可选输出端口 = 开")
    else:
        parts.append("用于预测区间的可选输出端口 = 关")
    # Alpha：要填值或数据，取实例值或占位符
    _v = _get(values, "Alpha")
    if _v in (None, ''):
        parts.append("显著性水平 = 0.05")
    else:
        parts.append("显著性水平 = " + _one(_v))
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
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型 = 关")
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("yfit 输出的数据类型 = Inherit: auto")
    else:
        parts.append("yfit 输出的数据类型 = " + _one(_v))
    # Output data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的 yfit 输出最小值 = []")
    else:
        parts.append("用于范围检查的 yfit 输出最小值 = " + _one(_v))
    # Output data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的 yfit 输出最大值 = []")
    else:
        parts.append("用于范围检查的 yfit 输出最大值 = " + _one(_v))
    # Output standard deviation data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output standard deviation data type")
    if _v in (None, ''):
        parts.append("ysd 输出的数据类型 = Inherit: auto")
    else:
        parts.append("ysd 输出的数据类型 = " + _one(_v))
    # Output standard deviation data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output standard deviation data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的 ysd 输出最小值 = []")
    else:
        parts.append("用于范围检查的 ysd 输出最小值 = " + _one(_v))
    # Output standard deviation data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output standard deviation data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的 ysd 输出最大值 = []")
    else:
        parts.append("用于范围检查的 ysd 输出最大值 = " + _one(_v))
    # Output prediction intervals data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output prediction intervals data type")
    if _v in (None, ''):
        parts.append("yint 输出的数据类型 = Inherit: auto")
    else:
        parts.append("yint 输出的数据类型 = " + _one(_v))
    # Output prediction intervals data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output prediction intervals data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的 yint 输出最小值 = []")
    else:
        parts.append("用于范围检查的 yint 输出最小值 = " + _one(_v))
    # Output prediction intervals data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output prediction intervals data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的 yint 输出最大值 = []")
    else:
        parts.append("用于范围检查的 yint 输出最大值 = " + _one(_v))
    # Kernel data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Kernel data type")
    if _v in (None, ''):
        parts.append("核函数的数据类型 = Inherit: auto")
    else:
        parts.append("核函数的数据类型 = " + _one(_v))
    # Kernel data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Kernel data type Minimum")
    if _v in (None, ''):
        parts.append("核函数的最小值 = []")
    else:
        parts.append("核函数的最小值 = " + _one(_v))
    # Kernel data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Kernel data type Maximum")
    if _v in (None, ''):
        parts.append("核函数的最大值 = []")
    else:
        parts.append("核函数的最大值 = " + _one(_v))
    # Distance data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance data type")
    if _v in (None, ''):
        parts.append("计算核距离的方法的数据类型 = Inherit: Inherit via internal rule")
    else:
        parts.append("计算核距离的方法的数据类型 = " + _one(_v))
    # Distance data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance data type Minimum")
    if _v in (None, ''):
        parts.append("核距离的最小值 = []")
    else:
        parts.append("核距离的最小值 = " + _one(_v))
    # Distance data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance data type Maximum")
    if _v in (None, ''):
        parts.append("核距离的最大值 = []")
    else:
        parts.append("核距离的最大值 = " + _one(_v))
    # Basis data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Basis data type")
    if _v in (None, ''):
        parts.append("基函数的数据类型 = Inherit: auto")
    else:
        parts.append("基函数的数据类型 = " + _one(_v))
    # Basis data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Basis data type Minimum")
    if _v in (None, ''):
        parts.append("基函数的最小值 = []")
    else:
        parts.append("基函数的最小值 = " + _one(_v))
    # Basis data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Basis data type Maximum")
    if _v in (None, ''):
        parts.append("基函数的最大值 = []")
    else:
        parts.append("基函数的最大值 = " + _one(_v))

