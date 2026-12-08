# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Statistics and Machine Learning Toolbox/Incremental Learning/Drift Detection/Per_Observation_Loss.md
"""块描述：Per Observation Loss（Statistics and Machine Learning Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Per Observation Loss"
TITLE = "Per Observation Loss"
TOOLBOX = "Statistics and Machine Learning Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Statistics and Machine Learning Toolbox/Incremental Learning/Drift Detection/Per_Observation_Loss.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "增量模型的逐观测回归或分类误差"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Per Observation Loss 模块在给定预测变量数据 x 和真实响应（标签）y 的情况下，输出已配置增量模型的逐观测回归或分类误差。 通过指定包含已训练增量学习或增量漂移感知模型对象的工作区变量名称，将该对象导入模块。输入端口 mdl 接收一个总线信号，该信号表示拟合到流式数据的增量学习模型。输入端口 x 接收一块预测变量数据（观测），输入端口 y 接收一块响应或标签，用于测量模型损失。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("mdl", "input", "增量学习模型 bus signal"),
    ("x", "input", "预测变量数据块 numeric matrix"),
    ("y", "input", "响应（标签）数据块 numeric vector | logical vector | enumerated vector"),
    ("IsWarm", "output", "指示模型是否跟踪性能指标的标志 logical"),
    ("loss", "output", "逐观测误差 numeric matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Select initial machine learning model", "Select initial machine learning model", "初始增量学习模型 initMdl", "value", None),
    ("Loss function", "Loss function", "用于计算逐观测损失的损失函数", "value", "classiferror"),
    ("Predictor data observation dimension", "Predictor data observation dimension", "预测变量数据的观测维度", "choice", "rows"),
    ("Sample time (–1 for inherited)", "Sample time (–1 for inherited)", "用于指定采样时间的选项", "value", "–1"),
    ("Integer rounding mode", "Integer rounding mode", "定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "溢出操作的方法", "toggle", "off"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("Loss data type", "Loss data type", "损失输出的数据类型", "value", "double"),
    ("Loss data type Minimum", "Loss data type Minimum", "用于范围检查的损失输出最小值", "value", "[]"),
    ("Loss data type Maximum", "Loss data type Maximum", "用于范围检查的损失输出最大值", "value", "[]"),
    ("Predict response data type", "Predict response data type", "预测响应的数据类型", "value", "Inherit: auto"),
    ("Predict response data type Minimum", "Predict response data type Minimum", "用于范围检查的预测响应最小值", "value", "[]"),
    ("Predict response data type Maximum", "Predict response data type Maximum", "用于范围检查的预测响应最大值", "value", "[]"),
    ("Additional predict data type", "Additional predict data type", "附加预测数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Additional predict data type Minimum", "Additional predict data type Minimum", "用于范围检查的附加预测最小值", "value", "[]"),
    ("Additional predict data type Maximum", "Additional predict data type Maximum", "用于范围检查的附加预测最大值", "value", "[]"),
    ("Linear sum data type", "Linear sum data type", "线性求和的数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Linear sum data type Minimum", "Linear sum data type Minimum", "用于范围检查的线性求和最小值", "value", "[]"),
    ("Linear sum data type Maximum", "Linear sum data type Maximum", "用于范围检查的线性求和最大值", "value", "[]"),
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
    # Select initial machine learning model：要填值或数据，取实例值或占位符
    _v = _get(values, "Select initial machine learning model")
    if _v not in (None, ''):
        parts.append("初始增量学习模型 initMdl = " + _one(_v))
    # Loss function：要填值或数据，取实例值或占位符
    _v = _get(values, "Loss function")
    if _v in (None, ''):
        parts.append("用于计算逐观测损失的损失函数 = classiferror")
    else:
        parts.append("用于计算逐观测损失的损失函数 = " + _one(_v))
    # Predictor data observation dimension：选择量，按文档取值分支
    _v = _get(values, "Predictor data observation dimension")
    if _v is None:
        parts.append("预测变量数据的观测维度 = rows")
    elif _same(_v, "rows"):
        parts.append("预测变量数据的观测维度 = rows")
    elif _same(_v, "columns"):
        parts.append("预测变量数据的观测维度 = columns")
    else:
        parts.append("预测变量数据的观测维度 = " + _one(_v))
    # Sample time (–1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (–1 for inherited)")
    if _v in (None, ''):
        parts.append("用于指定采样时间的选项 = –1")
    else:
        parts.append("用于指定采样时间的选项 = " + _one(_v))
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
    # Loss data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Loss data type")
    if _v in (None, ''):
        parts.append("损失输出的数据类型 = double")
    else:
        parts.append("损失输出的数据类型 = " + _one(_v))
    # Loss data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Loss data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的损失输出最小值 = []")
    else:
        parts.append("用于范围检查的损失输出最小值 = " + _one(_v))
    # Loss data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Loss data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的损失输出最大值 = []")
    else:
        parts.append("用于范围检查的损失输出最大值 = " + _one(_v))
    # Predict response data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Predict response data type")
    if _v in (None, ''):
        parts.append("预测响应的数据类型 = Inherit: auto")
    else:
        parts.append("预测响应的数据类型 = " + _one(_v))
    # Predict response data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Predict response data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的预测响应最小值 = []")
    else:
        parts.append("用于范围检查的预测响应最小值 = " + _one(_v))
    # Predict response data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Predict response data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的预测响应最大值 = []")
    else:
        parts.append("用于范围检查的预测响应最大值 = " + _one(_v))
    # Additional predict data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Additional predict data type")
    if _v in (None, ''):
        parts.append("附加预测数据类型 = Inherit: Inherit via internal rule")
    else:
        parts.append("附加预测数据类型 = " + _one(_v))
    # Additional predict data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Additional predict data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的附加预测最小值 = []")
    else:
        parts.append("用于范围检查的附加预测最小值 = " + _one(_v))
    # Additional predict data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Additional predict data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的附加预测最大值 = []")
    else:
        parts.append("用于范围检查的附加预测最大值 = " + _one(_v))
    # Linear sum data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear sum data type")
    if _v in (None, ''):
        parts.append("线性求和的数据类型 = Inherit: Inherit via internal rule")
    else:
        parts.append("线性求和的数据类型 = " + _one(_v))
    # Linear sum data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear sum data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的线性求和最小值 = []")
    else:
        parts.append("用于范围检查的线性求和最小值 = " + _one(_v))
    # Linear sum data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear sum data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的线性求和最大值 = []")
    else:
        parts.append("用于范围检查的线性求和最大值 = " + _one(_v))

