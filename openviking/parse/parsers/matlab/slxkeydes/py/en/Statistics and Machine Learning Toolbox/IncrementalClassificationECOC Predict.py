# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Statistics and Machine Learning Toolbox/Incremental Learning/Classification/ECOC/IncrementalClassificationECOC_Predict.md
"""块描述：IncrementalClassificationECOC Predict（Statistics and Machine Learning Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "IncrementalClassificationECOC Predict"
TITLE = "IncrementalClassificationECOC Predict"
TOOLBOX = "Statistics and Machine Learning Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Statistics and Machine Learning Toolbox/Incremental Learning/Classification/ECOC/IncrementalClassificationECOC_Predict.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Classify observations using incremental ECOC classification model"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The IncrementalClassificationECOC Predict block classifies observations using a trained error-correcting output codes (ECOC) classification model returned as the output of an IncrementalClassificationECOC Fit block."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("mdl", "input", "Incremental learning model bus signal"),
    ("x", "input", "Chunk of predictor data numeric matrix"),
    ("label", "output", "Chunk of predicted class labels column vector"),
    ("score", "output", "Predicted class scores or posterior probabilities matrix"),
    ("pbscore", "output", "Positive-class scores of binary learners matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Select initial machine learning model", "Select initial machine learning model", "Initial incremental classification", "choice", "ECOC model ecocMdl"),
    ("Add output port for predicted class scores", "Add output port for predicted class scores", "Add second output port", "toggle", "off"),
    ("Add output port for positive-class scores of binary learners", "Add output port for positive-class scores of binary learners", "Add third output port", "toggle", "off"),
    ("Binary learner loss function", "Binary learner loss function", "Binary learner loss function", "value", "hinge"),
    ("Decoding scheme", "Decoding scheme", "Decoding scheme", "choice", "lossweighted"),
    ("Predictor data observation dimension", "Predictor data observation dimension", "Observation dimension of predictor data", "choice", "rows"),
    ("Sample time (–1 for inherited)", "Sample time (–1 for inherited)", "Option to specify sample time", "value", "–1"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "Prevention of fixed-point tools from overriding data type", "toggle", "off"),
    ("Label data type", "Label data type", "Data type of label output", "value", "Inherit: Inherit via back propagation"),
    ("Label data type Minimum", "Label data type Minimum", "Minimum value of label output for range checking", "value", "[]"),
    ("Label data type Maximum", "Label data type Maximum", "Maximum value of label output for range checking", "value", "[]"),
    ("Score data type", "Score data type", "Data type of score output", "value", "Inherit: auto"),
    ("Score data type Minimum", "Score data type Minimum", "Minimum value of score output for range checking", "value", "[]"),
    ("Score data type Maximum", "Score data type Maximum", "Maximum value of score output for range checking", "value", "[]"),
    ("Positive-class score data type", "Positive-class score data type", "Positive-class score data type", "value", "Inherit: auto"),
    ("Positive-class score data type Minimum", "Positive-class score data type Minimum", "Minimum value of pbscore output for range checking", "value", "[]"),
    ("Positive-class score data type Maximum", "Positive-class score data type Maximum", "Maximum value of pbscore output for range checking", "value", "[]"),
    ("Binary learner score data type", "Binary learner score data type", "Binary learner score data type", "value", "Inherit: auto"),
    ("Binary learner score data type Minimum", "Binary learner score data type Minimum", "Minimum value of binary learner score for range checking", "value", "[]"),
    ("Binary learner score data type Maximum", "Binary learner score data type Maximum", "Maximum value of binary learner score for range checking", "value", "[]"),
    ("Binary learner kernel data type", "Binary learner kernel data type", "Binary learner kernel computation data type", "value", "double"),
    ("Binary learner kernel data type Minimum", "Binary learner kernel data type Minimum", "Minimum kernel computation value for range checking", "value", "[]"),
    ("Binary learner kernel data type Maximum", "Binary learner kernel data type Maximum", "Maximum kernel computation value for range checking", "value", "[]"),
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
        parts.append("Initial incremental classification = ECOC model ecocMdl")
    elif _same(_v, "ECOC model ecocMdl"):
        parts.append("Initial incremental classification = ECOC model ecocMdl")
    elif _same(_v, "incrementalClassificationECOC model object"):
        parts.append("Initial incremental classification = incrementalClassificationECOC model object")
    else:
        parts.append("Initial incremental classification = " + _one(_v))
    # Add output port for predicted class scores：开关量，if/else 分支
    _v = _get(values, "Add output port for predicted class scores")
    if _v is None:
        parts.append("Add second output port = off")
    elif _on(_v):
        parts.append("Add second output port = on")
    else:
        parts.append("Add second output port = off")
    # Add output port for positive-class scores of binary learners：开关量，if/else 分支
    _v = _get(values, "Add output port for positive-class scores of binary learners")
    if _v is None:
        parts.append("Add third output port = off")
    elif _on(_v):
        parts.append("Add third output port = on")
    else:
        parts.append("Add third output port = off")
    # Binary learner loss function：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary learner loss function")
    if _v in (None, ''):
        parts.append("Binary learner loss function = hinge")
    else:
        parts.append("Binary learner loss function = " + _one(_v))
    # Decoding scheme：选择量，按文档取值分支
    _v = _get(values, "Decoding scheme")
    if _v is None:
        parts.append("Decoding scheme = lossweighted")
    elif _same(_v, "lossweighted"):
        parts.append("Decoding scheme = lossweighted")
    elif _same(_v, "lossbased"):
        parts.append("Decoding scheme = lossbased")
    else:
        parts.append("Decoding scheme = " + _one(_v))
    # Predictor data observation dimension：选择量，按文档取值分支
    _v = _get(values, "Predictor data observation dimension")
    if _v is None:
        parts.append("Observation dimension of predictor data = rows")
    elif _same(_v, "rows"):
        parts.append("Observation dimension of predictor data = rows")
    elif _same(_v, "columns"):
        parts.append("Observation dimension of predictor data = columns")
    else:
        parts.append("Observation dimension of predictor data = " + _one(_v))
    # Sample time (–1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (–1 for inherited)")
    if _v in (None, ''):
        parts.append("Option to specify sample time = –1")
    else:
        parts.append("Option to specify sample time = " + _one(_v))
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
    # Lock output data type setting against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock output data type setting against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevention of fixed-point tools from overriding data type = off")
    elif _on(_v):
        parts.append("Prevention of fixed-point tools from overriding data type = on")
    else:
        parts.append("Prevention of fixed-point tools from overriding data type = off")
    # Label data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Label data type")
    if _v in (None, ''):
        parts.append("Data type of label output = Inherit: Inherit via back propagation")
    else:
        parts.append("Data type of label output = " + _one(_v))
    # Label data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Label data type Minimum")
    if _v in (None, ''):
        parts.append("Minimum value of label output for range checking = []")
    else:
        parts.append("Minimum value of label output for range checking = " + _one(_v))
    # Label data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Label data type Maximum")
    if _v in (None, ''):
        parts.append("Maximum value of label output for range checking = []")
    else:
        parts.append("Maximum value of label output for range checking = " + _one(_v))
    # Score data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Score data type")
    if _v in (None, ''):
        parts.append("Data type of score output = Inherit: auto")
    else:
        parts.append("Data type of score output = " + _one(_v))
    # Score data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Score data type Minimum")
    if _v in (None, ''):
        parts.append("Minimum value of score output for range checking = []")
    else:
        parts.append("Minimum value of score output for range checking = " + _one(_v))
    # Score data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Score data type Maximum")
    if _v in (None, ''):
        parts.append("Maximum value of score output for range checking = []")
    else:
        parts.append("Maximum value of score output for range checking = " + _one(_v))
    # Positive-class score data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Positive-class score data type")
    if _v in (None, ''):
        parts.append("Positive-class score data type = Inherit: auto")
    else:
        parts.append("Positive-class score data type = " + _one(_v))
    # Positive-class score data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Positive-class score data type Minimum")
    if _v in (None, ''):
        parts.append("Minimum value of pbscore output for range checking = []")
    else:
        parts.append("Minimum value of pbscore output for range checking = " + _one(_v))
    # Positive-class score data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Positive-class score data type Maximum")
    if _v in (None, ''):
        parts.append("Maximum value of pbscore output for range checking = []")
    else:
        parts.append("Maximum value of pbscore output for range checking = " + _one(_v))
    # Binary learner score data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary learner score data type")
    if _v in (None, ''):
        parts.append("Binary learner score data type = Inherit: auto")
    else:
        parts.append("Binary learner score data type = " + _one(_v))
    # Binary learner score data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary learner score data type Minimum")
    if _v in (None, ''):
        parts.append("Minimum value of binary learner score for range checking = []")
    else:
        parts.append("Minimum value of binary learner score for range checking = " + _one(_v))
    # Binary learner score data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary learner score data type Maximum")
    if _v in (None, ''):
        parts.append("Maximum value of binary learner score for range checking = []")
    else:
        parts.append("Maximum value of binary learner score for range checking = " + _one(_v))
    # Binary learner kernel data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary learner kernel data type")
    if _v in (None, ''):
        parts.append("Binary learner kernel computation data type = double")
    else:
        parts.append("Binary learner kernel computation data type = " + _one(_v))
    # Binary learner kernel data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary learner kernel data type Minimum")
    if _v in (None, ''):
        parts.append("Minimum kernel computation value for range checking = []")
    else:
        parts.append("Minimum kernel computation value for range checking = " + _one(_v))
    # Binary learner kernel data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary learner kernel data type Maximum")
    if _v in (None, ''):
        parts.append("Maximum kernel computation value for range checking = []")
    else:
        parts.append("Maximum kernel computation value for range checking = " + _one(_v))

