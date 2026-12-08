# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Deep Learning Toolbox/Deep Neural Networks/Image_Classifier.md
"""块描述：Image Classifier（Deep Learning Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Image Classifier"
TITLE = "Image Classifier"
TOOLBOX = "Deep Learning Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Deep Learning Toolbox/Deep Neural Networks/Image_Classifier.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Classify data using a trained deep learning neural network"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Image Classifier block predicts class labels for the data at the input by using the trained network specified through the block parameter."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("image", "input", "Image or feature data numeric array"),
    ("ypred", "output", "Predicted class labels enumerated"),
    ("scores", "output", "Predicted class scores matrix"),
    ("labels", "output", "Class labels for predicted scores matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Network", "Network", "Source for trained network Network from", "choice", "MAT file"),
    ("File path", "File path", "MAT file containing trained network", "choice", "untitled.mat"),
    ("MATLAB function", "MATLAB function", "MATLAB function name", "choice", "squeezenet"),
    ("Mini-batch size", "Mini-batch size", "Size of mini-batches", "value", "128"),
    ("Resize input", "Resize input", "Resize input dimensions", "toggle", "on"),
    ("Classification", "Classification", "Output predicted label with highest score", "toggle", "on"),
    ("Predictions", "Predictions", "Output all scores and associated labels", "toggle", "off"),
    ("Class names workspace variable", "Class names workspace variable", "Workspace variable containing class names of the network output", "value", "classNames"),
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
    # Network：选择量，按文档取值分支
    _v = _get(values, "Network")
    if _v is None:
        parts.append("Source for trained network Network from = MAT file")
    elif _same(_v, "MAT file"):
        parts.append("Source for trained network Network from = MAT file")
    elif _same(_v, "Network from MATLAB function"):
        parts.append("Source for trained network Network from = Network from MATLAB function")
    else:
        parts.append("Source for trained network Network from = " + _one(_v))
    # File path：选择量，按文档取值分支
    _v = _get(values, "File path")
    if _v is None:
        parts.append("MAT file containing trained network = untitled.mat")
    elif _same(_v, "untitled.mat"):
        parts.append("MAT file containing trained network = untitled.mat")
    elif _same(_v, "MAT file path or name"):
        parts.append("MAT file containing trained network = MAT file path or name")
    else:
        parts.append("MAT file containing trained network = " + _one(_v))
    # MATLAB function：选择量，按文档取值分支
    _v = _get(values, "MATLAB function")
    if _v is None:
        parts.append("MATLAB function name = squeezenet")
    elif _same(_v, "squeezenet"):
        parts.append("MATLAB function name = squeezenet")
    elif _same(_v, "MATLAB function name"):
        parts.append("MATLAB function name = MATLAB function name")
    else:
        parts.append("MATLAB function name = " + _one(_v))
    # Mini-batch size：要填值或数据，取实例值或占位符
    _v = _get(values, "Mini-batch size")
    if _v in (None, ''):
        parts.append("Size of mini-batches = 128")
    else:
        parts.append("Size of mini-batches = " + _one(_v))
    # Resize input：开关量，if/else 分支
    _v = _get(values, "Resize input")
    if _v is None:
        parts.append("Resize input dimensions = on")
    elif _on(_v):
        parts.append("Resize input dimensions = on")
    else:
        parts.append("Resize input dimensions = off")
    # Classification：开关量，if/else 分支
    _v = _get(values, "Classification")
    if _v is None:
        parts.append("Output predicted label with highest score = on")
    elif _on(_v):
        parts.append("Output predicted label with highest score = on")
    else:
        parts.append("Output predicted label with highest score = off")
    # Predictions：开关量，if/else 分支
    _v = _get(values, "Predictions")
    if _v is None:
        parts.append("Output all scores and associated labels = off")
    elif _on(_v):
        parts.append("Output all scores and associated labels = on")
    else:
        parts.append("Output all scores and associated labels = off")
    # Class names workspace variable：要填值或数据，取实例值或占位符
    _v = _get(values, "Class names workspace variable")
    if _v in (None, ''):
        parts.append("Workspace variable containing class names of the network output = classNames")
    else:
        parts.append("Workspace variable containing class names of the network output = " + _one(_v))

