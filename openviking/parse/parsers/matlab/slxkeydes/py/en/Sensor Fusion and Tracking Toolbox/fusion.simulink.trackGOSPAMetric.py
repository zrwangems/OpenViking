# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Sensor Fusion and Tracking Toolbox/Track Metrics/Generalized_Optimal_Subpattern_Assignment_Metric.md
"""块描述：fusion.simulink.trackGOSPAMetric（Sensor Fusion and Tracking Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.simulink.trackGOSPAMetric"
TITLE = "Generalized Optimal Subpattern Assignment Metric"
TOOLBOX = "Sensor Fusion and Tracking Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Sensor Fusion and Tracking Toolbox/Track Metrics/Generalized_Optimal_Subpattern_Assignment_Metric.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Calculate Generalized Optimal Subpattern Assignment Metric"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Generalized Optimal Subpattern Assignment Metric block evaluates the performance of a tracking algorithm by computing the generalized optimal subpattern assignment (GOSPA) metric between tracks and known truths."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Tracks", "input", "Track list Simulink ® bus containing MATLAB ® structure"),
    ("Truths", "input", "Truth list Simulink bus containing MATLAB structure"),
    ("Assignments", "input", "Known assignment K -by-2 matrix of nonnegative integers"),
    ("GOSPA Metric", "output", "GOSPA metric including switching error component nonnegative real scalar"),
    ("GOSPA Metric Without Switching", "output", "GOSPA metric without switching error component nonnegative real scalar"),
    ("Switching Error", "output", "Switching error component nonnegative real scalar"),
    ("Localization Error", "output", "Localization error component nonnegative real scalar"),
    ("Missed Target Error", "output", "Missed target error component nonnegative real scalar"),
    ("False Track Error", "output", "False track error component nonnegative real scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Cutoff distance", "Cutoff distance", "Threshold for cutoff distance between track and truth", "value", "30"),
    ("Order", "Order", "Order of", "value", "GOSPA metric 2"),
    ("Alpha", "Alpha", "Alpha parameter of", "value", "GOSPA metric 2"),
    ("Distance type", "Distance type", "Distance type", "choice", "posnees"),
    ("Custom distance function", "Custom distance function", "Custom distance function function handle", "value", None),
    ("Motion model", "Motion model", "Desired platform motion model", "choice", "constvel"),
    ("Switching penalty", "Switching penalty", "Penalty for assignment switching", "value", "0"),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Interpreted execution"),
    ("Assignments", "Assignments", "Enable assignment input", "toggle", "off"),
    ("GOSPA metric without switching error", "GOSPA metric without switching error", "Enable GOSPA metric without switching error output", "toggle", "off"),
    ("Switching error", "Switching error", "Enable switching error component output", "toggle", "off"),
    ("Localization error", "Localization error", "Enable localization error component output", "toggle", "off"),
    ("Missed target error", "Missed target error", "Enable missed target error component output", "toggle", "off"),
    ("False track error", "False track error", "Enable false track error component output", "toggle", "off"),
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
    # Cutoff distance：要填值或数据，取实例值或占位符
    _v = _get(values, "Cutoff distance")
    if _v in (None, ''):
        parts.append("Threshold for cutoff distance between track and truth = 30")
    else:
        parts.append("Threshold for cutoff distance between track and truth = " + _one(_v))
    # Order：要填值或数据，取实例值或占位符
    _v = _get(values, "Order")
    if _v in (None, ''):
        parts.append("Order of = GOSPA metric 2")
    else:
        parts.append("Order of = " + _one(_v))
    # Alpha：要填值或数据，取实例值或占位符
    _v = _get(values, "Alpha")
    if _v in (None, ''):
        parts.append("Alpha parameter of = GOSPA metric 2")
    else:
        parts.append("Alpha parameter of = " + _one(_v))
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
    # Switching penalty：要填值或数据，取实例值或占位符
    _v = _get(values, "Switching penalty")
    if _v in (None, ''):
        parts.append("Penalty for assignment switching = 0")
    else:
        parts.append("Penalty for assignment switching = " + _one(_v))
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
    # GOSPA metric without switching error：开关量，if/else 分支
    _v = _get(values, "GOSPA metric without switching error")
    if _v is None:
        parts.append("Enable GOSPA metric without switching error output = off")
    elif _on(_v):
        parts.append("Enable GOSPA metric without switching error output = on")
    else:
        parts.append("Enable GOSPA metric without switching error output = off")
    # Switching error：开关量，if/else 分支
    _v = _get(values, "Switching error")
    if _v is None:
        parts.append("Enable switching error component output = off")
    elif _on(_v):
        parts.append("Enable switching error component output = on")
    else:
        parts.append("Enable switching error component output = off")
    # Localization error：开关量，if/else 分支
    _v = _get(values, "Localization error")
    if _v is None:
        parts.append("Enable localization error component output = off")
    elif _on(_v):
        parts.append("Enable localization error component output = on")
    else:
        parts.append("Enable localization error component output = off")
    # Missed target error：开关量，if/else 分支
    _v = _get(values, "Missed target error")
    if _v is None:
        parts.append("Enable missed target error component output = off")
    elif _on(_v):
        parts.append("Enable missed target error component output = on")
    else:
        parts.append("Enable missed target error component output = off")
    # False track error：开关量，if/else 分支
    _v = _get(values, "False track error")
    if _v is None:
        parts.append("Enable false track error component output = off")
    elif _on(_v):
        parts.append("Enable false track error component output = on")
    else:
        parts.append("Enable false track error component output = off")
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

