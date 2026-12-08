# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Computer Vision Toolbox/Analysis & Enhancement/Deep_Learning_Object_Detector.md
"""块描述：Deep Learning Object Detector（Computer Vision Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Deep Learning Object Detector"
TITLE = "Deep Learning Object Detector"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Analysis & Enhancement/Deep_Learning_Object_Detector.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Detect objects using trained deep learning object detector"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Deep Learning Object Detector block predicts bounding boxes, class labels, and scores for the input image by using the trained object detector specified through the block parameter."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "input", "Image data array"),
    ("Bboxes", "output", "Locations of objects detected matrix"),
    ("Labels", "output", "Labels for bounding boxes vector"),
    ("Scores", "output", "Detection scores vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Detector", "Detector", "Source for trained detector object Detector from", "choice", "MAT file"),
    ("File path", "File path", "MAT file containing detector object", "choice", "untitled.mat"),
    ("MATLAB function", "MATLAB function", "MATLAB function name", "choice", "untitled"),
    ("Region of interest", "Region of interest", "Search region of interest vector of the form [ x y width height ]", "value", None),
    ("Detection threshold", "Detection threshold", "Detection threshold scalar in the range [0, 1]", "value", None),
    ("Number of Strongest Regions", "Number of Strongest Regions", "Maximum number of strongest region proposals", "value", "2000"),
    ("Maximum Region Size", "Maximum Region Size", "Maximum region size vector of the form [ height width ]", "value", None),
    ("Minimum Region Size", "Minimum Region Size", "Minimum region size vector of the form [ height width ]", "value", None),
    ("Maximum Number of Detections", "Maximum Number of Detections", "Maximum number of detections", "value", "500"),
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
    # Detector：选择量，按文档取值分支
    _v = _get(values, "Detector")
    if _v is None:
        parts.append("Source for trained detector object Detector from = MAT file")
    elif _same(_v, "MAT file"):
        parts.append("Source for trained detector object Detector from = MAT file")
    elif _same(_v, "Detector from MATLAB function"):
        parts.append("Source for trained detector object Detector from = Detector from MATLAB function")
    else:
        parts.append("Source for trained detector object Detector from = " + _one(_v))
    # File path：选择量，按文档取值分支
    _v = _get(values, "File path")
    if _v is None:
        parts.append("MAT file containing detector object = untitled.mat")
    elif _same(_v, "untitled.mat"):
        parts.append("MAT file containing detector object = untitled.mat")
    elif _same(_v, "MAT file name"):
        parts.append("MAT file containing detector object = MAT file name")
    else:
        parts.append("MAT file containing detector object = " + _one(_v))
    # MATLAB function：选择量，按文档取值分支
    _v = _get(values, "MATLAB function")
    if _v is None:
        parts.append("MATLAB function name = untitled")
    elif _same(_v, "untitled"):
        parts.append("MATLAB function name = untitled")
    elif _same(_v, "MATLAB function name"):
        parts.append("MATLAB function name = MATLAB function name")
    else:
        parts.append("MATLAB function name = " + _one(_v))
    # Region of interest：要填值或数据，取实例值或占位符
    _v = _get(values, "Region of interest")
    if _v not in (None, ''):
        parts.append("Search region of interest vector of the form [ x y width height ] = " + _one(_v))
    # Detection threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Detection threshold")
    if _v not in (None, ''):
        parts.append("Detection threshold scalar in the range [0, 1] = " + _one(_v))
    # Number of Strongest Regions：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Strongest Regions")
    if _v in (None, ''):
        parts.append("Maximum number of strongest region proposals = 2000")
    else:
        parts.append("Maximum number of strongest region proposals = " + _one(_v))
    # Maximum Region Size：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum Region Size")
    if _v not in (None, ''):
        parts.append("Maximum region size vector of the form [ height width ] = " + _one(_v))
    # Minimum Region Size：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum Region Size")
    if _v not in (None, ''):
        parts.append("Minimum region size vector of the form [ height width ] = " + _one(_v))
    # Maximum Number of Detections：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum Number of Detections")
    if _v in (None, ''):
        parts.append("Maximum number of detections = 500")
    else:
        parts.append("Maximum number of detections = " + _one(_v))

