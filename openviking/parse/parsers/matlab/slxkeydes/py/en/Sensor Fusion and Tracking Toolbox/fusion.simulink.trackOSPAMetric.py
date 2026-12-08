# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Sensor Fusion and Tracking Toolbox/Track Metrics/Optimal_Subpattern_Assignment_Metric.md
"""块描述：fusion.simulink.trackOSPAMetric（Sensor Fusion and Tracking Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.simulink.trackOSPAMetric"
TITLE = "Optimal Subpattern Assignment Metric"
TOOLBOX = "Sensor Fusion and Tracking Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Sensor Fusion and Tracking Toolbox/Track Metrics/Optimal_Subpattern_Assignment_Metric.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Calculate Optimal Subpattern Assignment Metric"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Optimal Subpattern Assignment Metric block computes the optimal subpattern assignment metric between a set of tracks and known truths."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Tracks", "input", "Track list Simulink ® bus containing MATLAB ® structure"),
    ("Truths", "input", "Truth list Simulink bus containing MATLAB structure"),
    ("Assignments", "input", "Known assignment K -by-2 matrix of nonnegative integers"),
    ("OSPA Metric", "output", "OSPA metric nonnegative real scalar"),
    ("Localization Error", "output", "Localization error component nonnegative real scalar"),
    ("Cardinality Error", "output", "Cardinality error component nonnegative real scalar"),
    ("Labeling Error", "output", "Labeling error component nonnegative real scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Metric", "Metric", "Metric option", "choice", "OPSA"),
    ("Cutoff distance", "Cutoff distance", "Threshold for cutoff distance between track and truth", "value", "30"),
    ("Order", "Order", "Order of", "value", "OSPA metric 2"),
    ("Distance type", "Distance type", "Distance type", "choice", "posnees"),
    ("Custom distance function", "Custom distance function", "Custom distance function function handle", "value", None),
    ("Motion model", "Motion model", "Desired platform motion model", "choice", "constvel"),
    ("Labeling error", "Labeling error", "Penalty for incorrect assignment", "value", "0"),
    ("Window length", "Window length", "Sliding window length for OSPA", "value", "(2) metric 100"),
    ("Window sum order (q)", "Window sum order (q)", "Order of weighted sum for track and truth history", "value", "2"),
    ("Window weights", "Window weights", "Options for window weights", "choice", "auto"),
    ("Window weight exponent (r)", "Window weight exponent (r)", "Exponent for automatic weight calculation", "value", "1"),
    ("Custom window weights", "Custom window weights", "Custom weights in time window N -element of vector of nonnegative values", "value", None),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Interpreted execution"),
    ("Assignments", "Assignments", "Enable assignment input", "toggle", "off"),
    ("Localization error", "Localization error", "Enable localization error component output", "toggle", "off"),
    ("Cardinality error", "Cardinality error", "Enable cardinality error component output", "toggle", "off"),
    ("Track bus", "Track bus", "Track bus selection", "choice", "objectTrack"),
    ("Truth bus", "Truth bus", "Truth bus selection", "choice", "Platform"),
    ("Track extractor function", "Track extractor function", "Track extractor function function handle", "value", None),
    ("Truth extractor function", "Truth extractor function", "Truth extractor function function handle", "value", None),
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
    # Metric：选择量，按文档取值分支
    _v = _get(values, "Metric")
    if _v is None:
        parts.append("Metric option = OPSA")
    elif _same(_v, "OPSA"):
        parts.append("Metric option = OPSA")
    elif _same(_v, "OSPA(2)"):
        parts.append("Metric option = OSPA(2)")
    else:
        parts.append("Metric option = " + _one(_v))
    # Cutoff distance：要填值或数据，取实例值或占位符
    _v = _get(values, "Cutoff distance")
    if _v in (None, ''):
        parts.append("Threshold for cutoff distance between track and truth = 30")
    else:
        parts.append("Threshold for cutoff distance between track and truth = " + _one(_v))
    # Order：要填值或数据，取实例值或占位符
    _v = _get(values, "Order")
    if _v in (None, ''):
        parts.append("Order of = OSPA metric 2")
    else:
        parts.append("Order of = " + _one(_v))
    # Distance type：选择量，按文档取值分支
    _v = _get(values, "Distance type")
    if _v is None:
        parts.append("Distance type = posnees")
    elif _same(_v, "posnees"):
        parts.append("Distance type = posnees")
    elif _same(_v, "velnees"):
        parts.append("Distance type = velnees")
    elif _same(_v, "posabserr"):
        parts.append("Distance type = posabserr")
    elif _same(_v, "velabserr"):
        parts.append("Distance type = velabserr")
    elif _same(_v, "custom"):
        parts.append("Distance type = custom")
    else:
        parts.append("Distance type = " + _one(_v))
    # Custom distance function：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom distance function")
    if _v not in (None, ''):
        parts.append("Custom distance function function handle = " + _one(_v))
    # Motion model：选择量，按文档取值分支
    _v = _get(values, "Motion model")
    if _v is None:
        parts.append("Desired platform motion model = constvel")
    elif _same(_v, "constvel"):
        parts.append("Desired platform motion model = constvel")
    elif _same(_v, "constacc"):
        parts.append("Desired platform motion model = constacc")
    elif _same(_v, "constturn"):
        parts.append("Desired platform motion model = constturn")
    elif _same(_v, "singer"):
        parts.append("Desired platform motion model = singer")
    else:
        parts.append("Desired platform motion model = " + _one(_v))
    # Labeling error：要填值或数据，取实例值或占位符
    _v = _get(values, "Labeling error")
    if _v in (None, ''):
        parts.append("Penalty for incorrect assignment = 0")
    else:
        parts.append("Penalty for incorrect assignment = " + _one(_v))
    # Window length：要填值或数据，取实例值或占位符
    _v = _get(values, "Window length")
    if _v in (None, ''):
        parts.append("Sliding window length for OSPA = (2) metric 100")
    else:
        parts.append("Sliding window length for OSPA = " + _one(_v))
    # Window sum order (q)：要填值或数据，取实例值或占位符
    _v = _get(values, "Window sum order (q)")
    if _v in (None, ''):
        parts.append("Order of weighted sum for track and truth history = 2")
    else:
        parts.append("Order of weighted sum for track and truth history = " + _one(_v))
    # Window weights：选择量，按文档取值分支
    _v = _get(values, "Window weights")
    if _v is None:
        parts.append("Options for window weights = auto")
    elif _same(_v, "auto"):
        parts.append("Options for window weights = auto")
    elif _same(_v, "custom"):
        parts.append("Options for window weights = custom")
    else:
        parts.append("Options for window weights = " + _one(_v))
    # Window weight exponent (r)：要填值或数据，取实例值或占位符
    _v = _get(values, "Window weight exponent (r)")
    if _v in (None, ''):
        parts.append("Exponent for automatic weight calculation = 1")
    else:
        parts.append("Exponent for automatic weight calculation = " + _one(_v))
    # Custom window weights：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom window weights")
    if _v not in (None, ''):
        parts.append("Custom weights in time window N -element of vector of nonnegative values = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Code Generation"):
        parts.append("Type of simulation to run = Code Generation")
    else:
        parts.append("Type of simulation to run = " + _one(_v))
    # Assignments：开关量，if/else 分支
    _v = _get(values, "Assignments")
    if _v is None:
        parts.append("Enable assignment input = off")
    elif _on(_v):
        parts.append("Enable assignment input = on")
    else:
        parts.append("Enable assignment input = off")
    # Localization error：开关量，if/else 分支
    _v = _get(values, "Localization error")
    if _v is None:
        parts.append("Enable localization error component output = off")
    elif _on(_v):
        parts.append("Enable localization error component output = on")
    else:
        parts.append("Enable localization error component output = off")
    # Cardinality error：开关量，if/else 分支
    _v = _get(values, "Cardinality error")
    if _v is None:
        parts.append("Enable cardinality error component output = off")
    elif _on(_v):
        parts.append("Enable cardinality error component output = on")
    else:
        parts.append("Enable cardinality error component output = off")
    # Track bus：选择量，按文档取值分支
    _v = _get(values, "Track bus")
    if _v is None:
        parts.append("Track bus selection = objectTrack")
    elif _same(_v, "objectTrack"):
        parts.append("Track bus selection = objectTrack")
    elif _same(_v, "custom"):
        parts.append("Track bus selection = custom")
    else:
        parts.append("Track bus selection = " + _one(_v))
    # Truth bus：选择量，按文档取值分支
    _v = _get(values, "Truth bus")
    if _v is None:
        parts.append("Truth bus selection = Platform")
    elif _same(_v, "Platform"):
        parts.append("Truth bus selection = Platform")
    elif _same(_v, "Actor"):
        parts.append("Truth bus selection = Actor")
    elif _same(_v, "custom"):
        parts.append("Truth bus selection = custom")
    else:
        parts.append("Truth bus selection = " + _one(_v))
    # Track extractor function：要填值或数据，取实例值或占位符
    _v = _get(values, "Track extractor function")
    if _v not in (None, ''):
        parts.append("Track extractor function function handle = " + _one(_v))
    # Truth extractor function：要填值或数据，取实例值或占位符
    _v = _get(values, "Truth extractor function")
    if _v not in (None, ''):
        parts.append("Truth extractor function function handle = " + _one(_v))

