# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Statistics and Machine Learning Toolbox/Cluster Analysis/KNN_Search.md
"""块描述：KNN Search（Statistics and Machine Learning Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "KNN Search"
TITLE = "KNN Search"
TOOLBOX = "Statistics and Machine Learning Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Statistics and Machine Learning Toolbox/Cluster Analysis/KNN_Search.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Find k -nearest neighbors using searcher object"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The KNN Search block finds the nearest neighbors in the data to a query point using a nearest neighbor searcher object (ExhaustiveSearcher or KDTreeSearcher)."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "Query point row vector"),
    ("Idx", "output", "Indices of nearest neighbors numeric row vector | 1-by-1 cell array"),
    ("D", "output", "Distances of nearest neighbors numeric row vector | 1-by-1 cell array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough", "Variable-Size Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Select nearest neighbor searcher", "Select nearest neighbor searcher", "Nearest neighbor search method", "choice", "searcher"),
    ("Add output port for nearest neighbor distances", "Add output port for nearest neighbor distances", "Add second output port for nearest neighbor distances", "toggle", "off"),
    ("Number of nearest neighbors", "Number of nearest neighbors", "Number of nearest neighbors", "value", "1"),
    ("Include ties", "Include ties", "Flag to include all nearest neighbors", "toggle", "off"),
    ("Distance metric", "Distance metric", "Distance metric", "value", "euclidean"),
    ("Covariance matrix", "Covariance matrix", "Covariance matrix for Mahalanobis distance metric", "choice", "Computed using data in searcher"),
    ("Scale", "Scale", "Scale parameter value for standardized Euclidean distance metric", "choice", "Standard deviation of data in searcher"),
    ("P", "P", "Exponent for", "value", "Minkowski distance metric 2"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
    ("Lock output data type setting against changes by the fixed-point tools", "Lock output data type setting against changes by the fixed-point tools", "Prevention of fixed-point tools from overriding data type", "toggle", "off"),
    ("Index data type", "Index data type", "Data type of index output", "value", "Inherit: auto"),
    ("Index data type Minimum", "Index data type Minimum", "Minimum of index output", "value", "[]"),
    ("Index data type Maximum", "Index data type Maximum", "Maximum of index output", "value", "[]"),
    ("Distance data type", "Distance data type", "Data type of distance output", "value", "Inherit: auto"),
    ("Distance data type Minimum", "Distance data type Minimum", "Minimum of distance output", "value", "[]"),
    ("Distance data type Maximum", "Distance data type Maximum", "Maximum of distance output", "value", "[]"),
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
    # Select nearest neighbor searcher：选择量，按文档取值分支
    _v = _get(values, "Select nearest neighbor searcher")
    if _v is None:
        parts.append("Nearest neighbor search method = searcher")
    elif _same(_v, "searcher"):
        parts.append("Nearest neighbor search method = searcher")
    elif _same(_v, "ExhaustiveSearcher object"):
        parts.append("Nearest neighbor search method = ExhaustiveSearcher object")
    elif _same(_v, "KDTreeSearcher object"):
        parts.append("Nearest neighbor search method = KDTreeSearcher object")
    else:
        parts.append("Nearest neighbor search method = " + _one(_v))
    # Add output port for nearest neighbor distances：开关量，if/else 分支
    _v = _get(values, "Add output port for nearest neighbor distances")
    if _v is None:
        parts.append("Add second output port for nearest neighbor distances = off")
    elif _on(_v):
        parts.append("Add second output port for nearest neighbor distances = on")
    else:
        parts.append("Add second output port for nearest neighbor distances = off")
    # Number of nearest neighbors：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of nearest neighbors")
    if _v in (None, ''):
        parts.append("Number of nearest neighbors = 1")
    else:
        parts.append("Number of nearest neighbors = " + _one(_v))
    # Include ties：开关量，if/else 分支
    _v = _get(values, "Include ties")
    if _v is None:
        parts.append("Flag to include all nearest neighbors = off")
    elif _on(_v):
        parts.append("Flag to include all nearest neighbors = on")
    else:
        parts.append("Flag to include all nearest neighbors = off")
    # Distance metric：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance metric")
    if _v in (None, ''):
        parts.append("Distance metric = euclidean")
    else:
        parts.append("Distance metric = " + _one(_v))
    # Covariance matrix：选择量，按文档取值分支
    _v = _get(values, "Covariance matrix")
    if _v is None:
        parts.append("Covariance matrix for Mahalanobis distance metric = Computed using data in searcher")
    elif _same(_v, "Computed using data in searcher"):
        parts.append("Covariance matrix for Mahalanobis distance metric = Computed using data in searcher")
    elif _same(_v, "Customized"):
        parts.append("Covariance matrix for Mahalanobis distance metric = Customized")
    else:
        parts.append("Covariance matrix for Mahalanobis distance metric = " + _one(_v))
    # Scale：选择量，按文档取值分支
    _v = _get(values, "Scale")
    if _v is None:
        parts.append("Scale parameter value for standardized Euclidean distance metric = Standard deviation of data in searcher")
    elif _same(_v, "Standard deviation of data in searcher"):
        parts.append("Scale parameter value for standardized Euclidean distance metric = Standard deviation of data in searcher")
    elif _same(_v, "Customized"):
        parts.append("Scale parameter value for standardized Euclidean distance metric = Customized")
    else:
        parts.append("Scale parameter value for standardized Euclidean distance metric = " + _one(_v))
    # P：要填值或数据，取实例值或占位符
    _v = _get(values, "P")
    if _v in (None, ''):
        parts.append("Exponent for = Minkowski distance metric 2")
    else:
        parts.append("Exponent for = " + _one(_v))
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
    # Index data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Index data type")
    if _v in (None, ''):
        parts.append("Data type of index output = Inherit: auto")
    else:
        parts.append("Data type of index output = " + _one(_v))
    # Index data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Index data type Minimum")
    if _v in (None, ''):
        parts.append("Minimum of index output = []")
    else:
        parts.append("Minimum of index output = " + _one(_v))
    # Index data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Index data type Maximum")
    if _v in (None, ''):
        parts.append("Maximum of index output = []")
    else:
        parts.append("Maximum of index output = " + _one(_v))
    # Distance data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance data type")
    if _v in (None, ''):
        parts.append("Data type of distance output = Inherit: auto")
    else:
        parts.append("Data type of distance output = " + _one(_v))
    # Distance data type Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance data type Minimum")
    if _v in (None, ''):
        parts.append("Minimum of distance output = []")
    else:
        parts.append("Minimum of distance output = " + _one(_v))
    # Distance data type Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Distance data type Maximum")
    if _v in (None, ''):
        parts.append("Maximum of distance output = []")
    else:
        parts.append("Maximum of distance output = " + _one(_v))

