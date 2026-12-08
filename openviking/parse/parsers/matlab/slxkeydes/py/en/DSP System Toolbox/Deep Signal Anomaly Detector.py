# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/AI/Deep_Signal_Anomaly_Detector.md
"""块描述：Deep Signal Anomaly Detector（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Deep Signal Anomaly Detector"
TITLE = "Deep Signal Anomaly Detector"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/AI/Deep_Signal_Anomaly_Detector.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Detect signal anomalies using deep learning network in Simulink"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Deep Signal Anomaly Detector block detects real-time signal anomalies in Simulink® using a trained long short-term memory (LSTM) autoencoder or a trained long short-term memory (LSTM) forecaster (since R2024b) deep learning network mo…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "Input signal vector | matrix"),
    ("Threshold", "input", "Detection threshold value nonnegative scalar"),
    ("Anomaly flag", "output", "Anomaly flag logical scalar"),
    ("Window loss", "output", "Aggregate window loss scalar"),
    ("Delay", "output", "Delay estimate scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Detector MAT-file path", "Detector MAT-file path", "Path to detector", "choice", "MAT-file untitled.mat"),
    ("Parameters for post-processing", "Parameters for post-processing", "Source for post-processing parameters Read from", "choice", "MAT-file"),
    ("Window length", "Window length", "Window length", "value", "1"),
    ("Overlap length", "Overlap length", "Overlap length between adjoining windows", "value", "0"),
    ("Threshold source", "Threshold source", "Source of detection threshold value", "choice", "Dialog"),
    ("Threshold", "Threshold", "Detection threshold value", "value", "0.01"),
    ("Window loss aggregation", "Window loss aggregation", "Statistic method to aggregate window loss", "choice", "Mean"),
    ("Parameter values from MAT-file", "Parameter values from MAT-file", "Display post-processing parameter values from MAT-file Read-only: text box", "value", None),
    ("Enable delay port", "Enable delay port", "Output estimated delay", "toggle", "off"),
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
    # Detector MAT-file path：选择量，按文档取值分支
    _v = _get(values, "Detector MAT-file path")
    if _v is None:
        parts.append("Path to detector = MAT-file untitled.mat")
    elif _same(_v, "MAT-file untitled.mat"):
        parts.append("Path to detector = MAT-file untitled.mat")
    elif _same(_v, "MAT-file name"):
        parts.append("Path to detector = MAT-file name")
    else:
        parts.append("Path to detector = " + _one(_v))
    # Parameters for post-processing：选择量，按文档取值分支
    _v = _get(values, "Parameters for post-processing")
    if _v is None:
        parts.append("Source for post-processing parameters Read from = MAT-file")
    elif _same(_v, "MAT-file"):
        parts.append("Source for post-processing parameters Read from = MAT-file")
    elif _same(_v, "Specify on dialog"):
        parts.append("Source for post-processing parameters Read from = Specify on dialog")
    else:
        parts.append("Source for post-processing parameters Read from = " + _one(_v))
    # Window length：要填值或数据，取实例值或占位符
    _v = _get(values, "Window length")
    if _v in (None, ''):
        parts.append("Window length = 1")
    else:
        parts.append("Window length = " + _one(_v))
    # Overlap length：要填值或数据，取实例值或占位符
    _v = _get(values, "Overlap length")
    if _v in (None, ''):
        parts.append("Overlap length between adjoining windows = 0")
    else:
        parts.append("Overlap length between adjoining windows = " + _one(_v))
    # Threshold source：选择量，按文档取值分支
    _v = _get(values, "Threshold source")
    if _v is None:
        parts.append("Source of detection threshold value = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Source of detection threshold value = Dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of detection threshold value = Input port")
    else:
        parts.append("Source of detection threshold value = " + _one(_v))
    # Threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold")
    if _v in (None, ''):
        parts.append("Detection threshold value = 0.01")
    else:
        parts.append("Detection threshold value = " + _one(_v))
    # Window loss aggregation：选择量，按文档取值分支
    _v = _get(values, "Window loss aggregation")
    if _v is None:
        parts.append("Statistic method to aggregate window loss = Mean")
    elif _same(_v, "Mean"):
        parts.append("Statistic method to aggregate window loss = Mean")
    elif _same(_v, "Max"):
        parts.append("Statistic method to aggregate window loss = Max")
    elif _same(_v, "Min"):
        parts.append("Statistic method to aggregate window loss = Min")
    elif _same(_v, "Median"):
        parts.append("Statistic method to aggregate window loss = Median")
    else:
        parts.append("Statistic method to aggregate window loss = " + _one(_v))
    # Parameter values from MAT-file：要填值或数据，取实例值或占位符
    _v = _get(values, "Parameter values from MAT-file")
    if _v not in (None, ''):
        parts.append("Display post-processing parameter values from MAT-file Read-only: text box = " + _one(_v))
    # Enable delay port：开关量，if/else 分支
    _v = _get(values, "Enable delay port")
    if _v is None:
        parts.append("Output estimated delay = off")
    elif _on(_v):
        parts.append("Output estimated delay = on")
    else:
        parts.append("Output estimated delay = off")

