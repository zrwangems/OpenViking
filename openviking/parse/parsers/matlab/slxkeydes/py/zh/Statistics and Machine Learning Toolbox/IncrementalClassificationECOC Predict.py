# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Statistics and Machine Learning Toolbox/Incremental Learning/Classification/ECOC/IncrementalClassificationECOC_Predict.md
"""块描述：IncrementalClassificationECOC Predict（Statistics and Machine Learning Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "IncrementalClassificationECOC Predict"
TITLE = "IncrementalClassificationECOC Predict"
TOOLBOX = "Statistics and Machine Learning Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Statistics and Machine Learning Toolbox/Incremental Learning/Classification/ECOC/IncrementalClassificationECOC_Predict.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用增量 ECOC 分类模型对观测值进行分类"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "IncrementalClassificationECOC Predict 模块使用训练好的纠错输出码 (ECOC) 分类模型对观测值进行分类，该模型作为 IncrementalClassificationECOC Fit 模块的输出返回。 通过指定包含初始 ECOC 分类模型对象的工作区变量的名称，将该对象导入模块。输入端口 mdl 接收一个总线信号，该信号表示拟合到流式数据的增量学习模型。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("mdl", "input", "增量学习模型 bus signal"),
    ("x", "input", "预测变量数据块 numeric matrix"),
    ("label", "output", "预测类标签块 column vector"),
    ("score", "output", "预测类分数或后验概率 matrix"),
    ("pbscore", "output", "二分类学习器的正类分数 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Select initial machine learning model", "Select initial machine learning model", "初始增量分类", "choice", "ECOC model ecocMdl"),
    ("Add output port for predicted class scores", "Add output port for predicted class scores", "添加第二个输出端口", "toggle", "off"),
    ("Add output port for positive-class scores of binary learners", "Add output port for positive-class scores of binary learners", "添加第三个输出端口", "toggle", "off"),
    ("Binary learner loss function", "Binary learner loss function", "二分类学习器损失函数", "value", "hinge"),
    ("Decoding scheme", "Decoding scheme", "解码方案", "choice", "lossweighted"),
    ("Predictor data observation dimension", "Predictor data observation dimension", "预测变量数据的观测维度", "choice", "rows"),
    ("Sample time (–1 for inherited)", "Sample time (–1 for inherited)", "用于指定采样时间的选项", "value", "–1"),
    ("Integer rounding mode", "Integer rounding mode", "定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "溢出操作的方法", "toggle", "off"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("Label data type", "Label data type", "label 输出的数据类型", "value", "Inherit: Inherit via back propagation"),
    ("Label data type Minimum", "Label data type Minimum", "用于范围检查的标签输出最小值", "value", "[]"),
    ("Label data type Maximum", "Label data type Maximum", "用于范围检查的标签输出最大值", "value", "[]"),
    ("Score data type", "Score data type", "分数输出的数据类型", "value", "Inherit: auto"),
    ("Score data type Minimum", "Score data type Minimum", "用于范围检查的分数输出最小值", "value", "[]"),
    ("Score data type Maximum", "Score data type Maximum", "用于范围检查的分数输出最大值", "value", "[]"),
    ("Positive-class score data type", "Positive-class score data type", "正类分数数据类型", "value", "Inherit: auto"),
    ("Positive-class score data type Minimum", "Positive-class score data type Minimum", "用于范围检查的 pbscore 输出最小值", "value", "[]"),
    ("Positive-class score data type Maximum", "Positive-class score data type Maximum", "用于范围检查的 pbscore 输出最大值", "value", "[]"),
    ("Binary learner score data type", "Binary learner score data type", "二值学习器分数数据类型", "value", "Inherit: auto"),
    ("Binary learner score data type Minimum", "Binary learner score data type Minimum", "用于范围检查的二值学习器分数最小值", "value", "[]"),
    ("Binary learner score data type Maximum", "Binary learner score data type Maximum", "用于范围检查的二值学习器分数最大值", "value", "[]"),
    ("Binary learner kernel data type", "Binary learner kernel data type", "二分类学习器核计算数据类型", "value", "double"),
    ("Binary learner kernel data type Minimum", "Binary learner kernel data type Minimum", "用于范围检查的核计算最小值", "value", "[]"),
    ("Binary learner kernel data type Maximum", "Binary learner kernel data type Maximum", "用于范围检查的核计算最大值", "value", "[]"),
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
    # Select initial machine learning model：选择量，按文档取值分支
    _v = _get(values, "Select initial machine learning model")
    if _v is None:
        parts.append("初始增量分类 = ECOC 模型 ecocMdl")
    elif _same(_v, "ECOC model ecocMdl"):
        parts.append("初始增量分类 = ECOC 模型 ecocMdl")
    elif _same(_v, "incrementalClassificationECOC model object"):
        parts.append("初始增量分类 = incrementalClassificationECOC model object")
    else:
        parts.append("初始增量分类 = " + _one(_v))
    # Add output port for predicted class scores：开关量，if/else 分支
    _v = _get(values, "Add output port for predicted class scores")
    if _v is None:
        parts.append("添加第二个输出端口 = 关")
    elif _on(_v):
        parts.append("添加第二个输出端口 = 开")
    else:
        parts.append("添加第二个输出端口 = 关")
    # Add output port for positive-class scores of binary learners：开关量，if/else 分支
    _v = _get(values, "Add output port for positive-class scores of binary learners")
    if _v is None:
        parts.append("添加第三个输出端口 = 关")
    elif _on(_v):
        parts.append("添加第三个输出端口 = 开")
    else:
        parts.append("添加第三个输出端口 = 关")
    # Binary learner loss function：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary learner loss function")
    if _v in (None, ''):
        parts.append("二分类学习器损失函数 = hinge")
    else:
        parts.append("二分类学习器损失函数 = " + _one(_v))
    # Decoding scheme：选择量，按文档取值分支
    _v = _get(values, "Decoding scheme")
    if _v is None:
        parts.append("解码方案 = lossweighted")
    elif _same(_v, "lossweighted"):
        parts.append("解码方案 = lossweighted")
    elif _same(_v, "lossbased"):
        parts.append("解码方案 = lossbased")
    else:
        parts.append("解码方案 = " + _one(_v))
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
    # Label data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Label data type")
    if _v in (None, ''):
        parts.append("label 输出的数据类型 = Inherit: Inherit via back propagation")
    else:
        parts.append("label 输出的数据类型 = " + _one(_v))
    # Label data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Label data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的标签输出最小值 = []")
    else:
        parts.append("用于范围检查的标签输出最小值 = " + _one(_v))
    # Label data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Label data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的标签输出最大值 = []")
    else:
        parts.append("用于范围检查的标签输出最大值 = " + _one(_v))
    # Score data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Score data type")
    if _v in (None, ''):
        parts.append("分数输出的数据类型 = Inherit: auto")
    else:
        parts.append("分数输出的数据类型 = " + _one(_v))
    # Score data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Score data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的分数输出最小值 = []")
    else:
        parts.append("用于范围检查的分数输出最小值 = " + _one(_v))
    # Score data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Score data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的分数输出最大值 = []")
    else:
        parts.append("用于范围检查的分数输出最大值 = " + _one(_v))
    # Positive-class score data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Positive-class score data type")
    if _v in (None, ''):
        parts.append("正类分数数据类型 = Inherit: auto")
    else:
        parts.append("正类分数数据类型 = " + _one(_v))
    # Positive-class score data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Positive-class score data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的 pbscore 输出最小值 = []")
    else:
        parts.append("用于范围检查的 pbscore 输出最小值 = " + _one(_v))
    # Positive-class score data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Positive-class score data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的 pbscore 输出最大值 = []")
    else:
        parts.append("用于范围检查的 pbscore 输出最大值 = " + _one(_v))
    # Binary learner score data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary learner score data type")
    if _v in (None, ''):
        parts.append("二值学习器分数数据类型 = Inherit: auto")
    else:
        parts.append("二值学习器分数数据类型 = " + _one(_v))
    # Binary learner score data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary learner score data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的二值学习器分数最小值 = []")
    else:
        parts.append("用于范围检查的二值学习器分数最小值 = " + _one(_v))
    # Binary learner score data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary learner score data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的二值学习器分数最大值 = []")
    else:
        parts.append("用于范围检查的二值学习器分数最大值 = " + _one(_v))
    # Binary learner kernel data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary learner kernel data type")
    if _v in (None, ''):
        parts.append("二分类学习器核计算数据类型 = double")
    else:
        parts.append("二分类学习器核计算数据类型 = " + _one(_v))
    # Binary learner kernel data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary learner kernel data type Minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的核计算最小值 = []")
    else:
        parts.append("用于范围检查的核计算最小值 = " + _one(_v))
    # Binary learner kernel data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary learner kernel data type Maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的核计算最大值 = []")
    else:
        parts.append("用于范围检查的核计算最大值 = " + _one(_v))

