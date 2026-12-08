# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Statistics and Machine Learning Toolbox/Incremental Learning/Update_Metrics.md
"""块描述：Update Metrics（Statistics and Machine Learning Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Update Metrics"
TITLE = "Update Metrics"
TOOLBOX = "Statistics and Machine Learning Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Statistics and Machine Learning Toolbox/Incremental Learning/Update_Metrics.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Update performance metrics in incremental learning model given new data"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Update Metrics block outputs the performance metrics of a configured incremental model for binary classification (incrementalClassificationLinear), multiclass classification (incrementalClassificationECOC), or linear regression (in…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("mdl", "input", "Incremental learning model bus signal"),
    ("x", "input", "Chunk of predictor data numeric matrix"),
    ("y", "input", "Chunk of responses (labels) numeric vector | logical vector | enumerated vector"),
    ("w", "input", "Chunk of observation weights vector of positive values"),
    ("reset", "input", "Reset signal 0 ( false ) | 1 ( true ) | numeric scalar"),
    ("IsWarm", "output", "Flag indicating whether model tracks performance metrics logical"),
    ("metrics", "output", "Model performance metrics matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Select initial machine learning model", "Select initial machine learning model", "Initial incremental learning model", "choice", "Mdl"),
    ("Model performance metrics to track", "Model performance metrics to track", "Performance metrics function", "value", "classiferror"),
    ("Add input port for observation weights", "Add input port for observation weights", "Add second input port for observation weights", "toggle", "off"),
    ("Add input port for resetting trained learner", "Add input port for resetting trained learner", "Add input port for resetting trained incremental learner", "toggle", "off"),
    ("Predictor data observation dimension", "Predictor data observation dimension", "Observation dimension of predictor data", "choice", "rows"),
    ("Sample time (–1 for inherited)", "Sample time (–1 for inherited)", "Option to specify sample time", "value", "–1"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "Prevention of fixed-point tools from overriding data type", "toggle", "off"),
    ("Metrics data type", "Metrics data type", "Data type of metrics output", "value", "double"),
    ("Metrics data type Minimum", "Metrics data type Minimum", "Minimum value of metrics for range checking", "value", "[]"),
    ("Metrics data type Maximum", "Metrics data type Maximum", "Maximum value of metrics for range checking", "value", "[]"),
    ("Predict response data type", "Predict response data type", "Data type of predict response", "value", "Inherit: auto"),
    ("Predict response data type Minimum", "Predict response data type Minimum", "Minimum value of predict response for range checking", "value", "[]"),
    ("Predict response data type Maximum", "Predict response data type Maximum", "Maximum value of predict response for range checking", "value", "[]"),
    ("Loss data type", "Loss data type", "Data type of loss output", "value", "Inherit: auto"),
    ("Loss data type Minimum", "Loss data type Minimum", "Minimum value of loss for range checking", "value", "[]"),
    ("Loss data type Maximum", "Loss data type Maximum", "Maximum value of loss for range checking", "value", "[]"),
    ("Additional predict data type", "Additional predict data type", "Additional predict data type", "value", "Inherit: Inherit via internal rule"),
    ("Additional predict data type Maximum", "Additional predict data type Maximum", "Maximum value of additional predict for range checking", "value", "[]"),
    ("Additional loss data type", "Additional loss data type", "Additional loss data type", "value", "Inherit: Inherit via internal rule"),
    ("Additional loss data type Minimum", "Additional loss data type Minimum", "Minimum value of additional loss for range checking", "value", "[]"),
    ("Additional loss data type Maximum", "Additional loss data type Maximum", "Maximum value of additional loss for range checking", "value", "[]"),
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
        parts.append("Initial incremental learning model = Mdl")
    elif _same(_v, "Mdl"):
        parts.append("Initial incremental learning model = Mdl")
    elif _same(_v, "incrementalRegressionLinear model object"):
        parts.append("Initial incremental learning model = incrementalRegressionLinear model object")
    elif _same(_v, "incrementalClassificationLinear model object"):
        parts.append("Initial incremental learning model = incrementalClassificationLinear model object")
    elif _same(_v, "incrementalClassificationECOC model object"):
        parts.append("Initial incremental learning model = incrementalClassificationECOC model object")
    else:
        parts.append("Initial incremental learning model = " + _one(_v))
    # Model performance metrics to track：要填值或数据，取实例值或占位符
    _v = _get(values, "Model performance metrics to track")
    if _v in (None, ''):
        parts.append("Performance metrics function = classiferror")
    else:
        parts.append("Performance metrics function = " + _one(_v))
    # Add input port for observation weights：开关量，if/else 分支
    _v = _get(values, "Add input port for observation weights")
    if _v is None:
        parts.append("Add second input port for observation weights = off")
    elif _on(_v):
        parts.append("Add second input port for observation weights = on")
    else:
        parts.append("Add second input port for observation weights = off")
    # Add input port for resetting trained learner：开关量，if/else 分支
    _v = _get(values, "Add input port for resetting trained learner")
    if _v is None:
        parts.append("Add input port for resetting trained incremental learner = off")
    elif _on(_v):
        parts.append("Add input port for resetting trained incremental learner = on")
    else:
        parts.append("Add input port for resetting trained incremental learner = off")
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
    # Metrics data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Metrics data type")
    if _v in (None, ''):
        parts.append("Data type of metrics output = double")
    else:
        parts.append("Data type of metrics output = " + _one(_v))
    # Metrics data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Metrics data type Minimum")
    if _v in (None, ''):
        parts.append("Minimum value of metrics for range checking = []")
    else:
        parts.append("Minimum value of metrics for range checking = " + _one(_v))
    # Metrics data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Metrics data type Maximum")
    if _v in (None, ''):
        parts.append("Maximum value of metrics for range checking = []")
    else:
        parts.append("Maximum value of metrics for range checking = " + _one(_v))
    # Predict response data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Predict response data type")
    if _v in (None, ''):
        parts.append("Data type of predict response = Inherit: auto")
    else:
        parts.append("Data type of predict response = " + _one(_v))
    # Predict response data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Predict response data type Minimum")
    if _v in (None, ''):
        parts.append("Minimum value of predict response for range checking = []")
    else:
        parts.append("Minimum value of predict response for range checking = " + _one(_v))
    # Predict response data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Predict response data type Maximum")
    if _v in (None, ''):
        parts.append("Maximum value of predict response for range checking = []")
    else:
        parts.append("Maximum value of predict response for range checking = " + _one(_v))
    # Loss data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Loss data type")
    if _v in (None, ''):
        parts.append("Data type of loss output = Inherit: auto")
    else:
        parts.append("Data type of loss output = " + _one(_v))
    # Loss data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Loss data type Minimum")
    if _v in (None, ''):
        parts.append("Minimum value of loss for range checking = []")
    else:
        parts.append("Minimum value of loss for range checking = " + _one(_v))
    # Loss data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Loss data type Maximum")
    if _v in (None, ''):
        parts.append("Maximum value of loss for range checking = []")
    else:
        parts.append("Maximum value of loss for range checking = " + _one(_v))
    # Additional predict data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Additional predict data type")
    if _v in (None, ''):
        parts.append("Additional predict data type = Inherit: Inherit via internal rule")
    else:
        parts.append("Additional predict data type = " + _one(_v))
    # Additional predict data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Additional predict data type Maximum")
    if _v in (None, ''):
        parts.append("Maximum value of additional predict for range checking = []")
    else:
        parts.append("Maximum value of additional predict for range checking = " + _one(_v))
    # Additional loss data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Additional loss data type")
    if _v in (None, ''):
        parts.append("Additional loss data type = Inherit: Inherit via internal rule")
    else:
        parts.append("Additional loss data type = " + _one(_v))
    # Additional loss data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Additional loss data type Minimum")
    if _v in (None, ''):
        parts.append("Minimum value of additional loss for range checking = []")
    else:
        parts.append("Minimum value of additional loss for range checking = " + _one(_v))
    # Additional loss data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Additional loss data type Maximum")
    if _v in (None, ''):
        parts.append("Maximum value of additional loss for range checking = []")
    else:
        parts.append("Maximum value of additional loss for range checking = " + _one(_v))

