# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Phased Array System Toolbox/Detection/b_2_D_CFAR_Detector.md
"""块描述：phased.CFARDetector2D（Phased Array System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.CFARDetector2D"
TITLE = "2-D CFAR Detector"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Detection/b_2_D_CFAR_Detector.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Two-dimensional constant false alarm rate (CFAR) detector"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The 2-D CFAR Detector block implements a constant false-alarm rate detector for two dimensional image data. A detection is declared when an image cell value exceeds a threshold."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "Input image real M -by- N matrix | real M -by- N -by- P array"),
    ("idx", "input", "Location of test cells 2 -by- L matrix of positive integers"),
    ("K", "input", "Detection threshold factor positive scalar"),
    ("Y", "output", "Detection results logical matrix | real-valued matrix"),
    ("Th", "output", "Computed detection threshold real-valued matrix"),
    ("N", "output", "Estimated noise power real-valued matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("CFAR algorithm", "CFAR algorithm", "Noise power estimation algorithm", "choice", "CA"),
    ("Rank of order statistic", "Rank of order statistic", "Rank of order statistic", "value", "1"),
    ("Size in cells of the guard region band", "Size in cells of the guard region band", "Widths of guard band", "value", "[1,1]"),
    ("Size in cells of the training region band", "Size in cells of the training region band", "Widths of training band", "value", "[1,1]"),
    ("Threshold factor method", "Threshold factor method", "Method to determine threshold factor", "choice", "Auto"),
    ("Custom threshold factor", "Custom threshold factor", "Custom threshold factor", "value", "1"),
    ("Probability of false alarm", "Probability of false alarm", "Probability of false alarm", "value", "0.1"),
    ("OutputFormat", "OutputFormat", "Format of detection results", "choice", "CUT result"),
    ("Output threshold detection", "Output threshold detection", "Enable detection threshold output", "toggle", "off"),
    ("Output estimated noise power", "Output estimated noise power", "Enable detection threshold output", "toggle", "off"),
    ("Source of the number of detections", "Source of the number of detections", "Source of the number of detections to report", "choice", "Auto"),
    ("Maximum number of detections", "Maximum number of detections", "Maximum number of detection indices to report", "value", "1"),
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
    # CFAR algorithm：选择量，按文档取值分支
    _v = _get(values, "CFAR algorithm")
    if _v is None:
        parts.append("Noise power estimation algorithm = CA")
    elif _same(_v, "CA"):
        parts.append("Noise power estimation algorithm = CA")
    elif _same(_v, "GOCA"):
        parts.append("Noise power estimation algorithm = GOCA")
    elif _same(_v, "SOCA"):
        parts.append("Noise power estimation algorithm = SOCA")
    elif _same(_v, "OS"):
        parts.append("Noise power estimation algorithm = OS")
    else:
        parts.append("Noise power estimation algorithm = " + _one(_v))
    # Rank of order statistic：要填值或数据，取实例值或占位符
    _v = _get(values, "Rank of order statistic")
    if _v in (None, ''):
        parts.append("Rank of order statistic = 1")
    else:
        parts.append("Rank of order statistic = " + _one(_v))
    # Size in cells of the guard region band：要填值或数据，取实例值或占位符
    _v = _get(values, "Size in cells of the guard region band")
    if _v in (None, ''):
        parts.append("Widths of guard band = [1,1]")
    else:
        parts.append("Widths of guard band = " + _one(_v))
    # Size in cells of the training region band：要填值或数据，取实例值或占位符
    _v = _get(values, "Size in cells of the training region band")
    if _v in (None, ''):
        parts.append("Widths of training band = [1,1]")
    else:
        parts.append("Widths of training band = " + _one(_v))
    # Threshold factor method：选择量，按文档取值分支
    _v = _get(values, "Threshold factor method")
    if _v is None:
        parts.append("Method to determine threshold factor = Auto")
    elif _same(_v, "Auto"):
        parts.append("Method to determine threshold factor = Auto")
    elif _same(_v, "Input port"):
        parts.append("Method to determine threshold factor = Input port")
    elif _same(_v, "Custom"):
        parts.append("Method to determine threshold factor = Custom")
    else:
        parts.append("Method to determine threshold factor = " + _one(_v))
    # Custom threshold factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom threshold factor")
    if _v in (None, ''):
        parts.append("Custom threshold factor = 1")
    else:
        parts.append("Custom threshold factor = " + _one(_v))
    # Probability of false alarm：要填值或数据，取实例值或占位符
    _v = _get(values, "Probability of false alarm")
    if _v in (None, ''):
        parts.append("Probability of false alarm = 0.1")
    else:
        parts.append("Probability of false alarm = " + _one(_v))
    # OutputFormat：选择量，按文档取值分支
    _v = _get(values, "OutputFormat")
    if _v is None:
        parts.append("Format of detection results = CUT result")
    elif _same(_v, "CUT result"):
        parts.append("Format of detection results = CUT result")
    elif _same(_v, "Detection index"):
        parts.append("Format of detection results = Detection index")
    else:
        parts.append("Format of detection results = " + _one(_v))
    # Output threshold detection：开关量，if/else 分支
    _v = _get(values, "Output threshold detection")
    if _v is None:
        parts.append("Enable detection threshold output = off")
    elif _on(_v):
        parts.append("Enable detection threshold output = on")
    else:
        parts.append("Enable detection threshold output = off")
    # Output estimated noise power：开关量，if/else 分支
    _v = _get(values, "Output estimated noise power")
    if _v is None:
        parts.append("Enable detection threshold output = off")
    elif _on(_v):
        parts.append("Enable detection threshold output = on")
    else:
        parts.append("Enable detection threshold output = off")
    # Source of the number of detections：选择量，按文档取值分支
    _v = _get(values, "Source of the number of detections")
    if _v is None:
        parts.append("Source of the number of detections to report = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of the number of detections to report = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of the number of detections to report = Property")
    else:
        parts.append("Source of the number of detections to report = " + _one(_v))
    # Maximum number of detections：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of detections")
    if _v in (None, ''):
        parts.append("Maximum number of detection indices to report = 1")
    else:
        parts.append("Maximum number of detection indices to report = " + _one(_v))

