# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Feature Extractors/Time_Feature_Extractor.md
"""块描述：timeFeatureExtractor（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "timeFeatureExtractor"
TITLE = "Time Feature Extractor"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Feature Extractors/Time_Feature_Extractor.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Extract time-domain features from signals"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Time Feature Extractor block extracts time-domain features from a signal. You can extract these time-domain features: mean, root mean square (RMS), standard deviation, shape factor, signal-to-noise ratio (SNR), total harmonic distortion…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal vector | matrix"),
    ("Port_1", "output", "Extracted features vector | 3-D array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Window length", "Window length", "Number of samples per frame", "value", "64"),
    ("Specify", "Specify", "Buffering method", "choice", "Overlap length"),
    ("Overlap length", "Overlap length", "Number of overlapping samples between consecutive frames", "value", "0"),
    ("Hop size", "Hop size", "Number of samples between the start of frames", "value", "64"),
    ("Mean", "Mean", "Option to extract mean", "toggle", "on"),
    ("RMS", "RMS", "Option to extract root mean square", "toggle", "off"),
    ("Standard deviation", "Standard deviation", "Option to extract standard deviation", "toggle", "off"),
    ("Shape factor", "Shape factor", "Option to extract shape factor", "toggle", "off"),
    ("SNR", "SNR", "Option to extract signal-to-noise ratio", "toggle", "off"),
    ("THD", "THD", "Option to extract total harmonic distortion", "toggle", "off"),
    ("SINAD", "SINAD", "Option to extract signal to noise and distortion ratio", "toggle", "off"),
    ("Peak value", "Peak value", "Option to extract peak value", "toggle", "off"),
    ("Crest factor", "Crest factor", "Option to extract crest factor", "toggle", "off"),
    ("Clearance factor", "Clearance factor", "Option to extract clearance factor", "toggle", "off"),
    ("Impulse factor", "Impulse factor", "Option to extract impulse factor", "toggle", "off"),
    ("Feature to output mapping", "Feature to output mapping", "Display column indices of features in output section", "value", None),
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
    # Window length：要填值或数据，取实例值或占位符
    _v = _get(values, "Window length")
    if _v in (None, ''):
        parts.append("Number of samples per frame = 64")
    else:
        parts.append("Number of samples per frame = " + _one(_v))
    # Specify：选择量，按文档取值分支
    _v = _get(values, "Specify")
    if _v is None:
        parts.append("Buffering method = Overlap length")
    elif _same(_v, "Overlap length"):
        parts.append("Buffering method = Overlap length")
    elif _same(_v, "Hop size"):
        parts.append("Buffering method = Hop size")
    else:
        parts.append("Buffering method = " + _one(_v))
    # Overlap length：要填值或数据，取实例值或占位符
    _v = _get(values, "Overlap length")
    if _v in (None, ''):
        parts.append("Number of overlapping samples between consecutive frames = 0")
    else:
        parts.append("Number of overlapping samples between consecutive frames = " + _one(_v))
    # Hop size：要填值或数据，取实例值或占位符
    _v = _get(values, "Hop size")
    if _v in (None, ''):
        parts.append("Number of samples between the start of frames = 64")
    else:
        parts.append("Number of samples between the start of frames = " + _one(_v))
    # Mean：开关量，if/else 分支
    _v = _get(values, "Mean")
    if _v is None:
        parts.append("Option to extract mean = on")
    elif _on(_v):
        parts.append("Option to extract mean = on")
    else:
        parts.append("Option to extract mean = off")
    # RMS：开关量，if/else 分支
    _v = _get(values, "RMS")
    if _v is None:
        parts.append("Option to extract root mean square = off")
    elif _on(_v):
        parts.append("Option to extract root mean square = on")
    else:
        parts.append("Option to extract root mean square = off")
    # Standard deviation：开关量，if/else 分支
    _v = _get(values, "Standard deviation")
    if _v is None:
        parts.append("Option to extract standard deviation = off")
    elif _on(_v):
        parts.append("Option to extract standard deviation = on")
    else:
        parts.append("Option to extract standard deviation = off")
    # Shape factor：开关量，if/else 分支
    _v = _get(values, "Shape factor")
    if _v is None:
        parts.append("Option to extract shape factor = off")
    elif _on(_v):
        parts.append("Option to extract shape factor = on")
    else:
        parts.append("Option to extract shape factor = off")
    # SNR：开关量，if/else 分支
    _v = _get(values, "SNR")
    if _v is None:
        parts.append("Option to extract signal-to-noise ratio = off")
    elif _on(_v):
        parts.append("Option to extract signal-to-noise ratio = on")
    else:
        parts.append("Option to extract signal-to-noise ratio = off")
    # THD：开关量，if/else 分支
    _v = _get(values, "THD")
    if _v is None:
        parts.append("Option to extract total harmonic distortion = off")
    elif _on(_v):
        parts.append("Option to extract total harmonic distortion = on")
    else:
        parts.append("Option to extract total harmonic distortion = off")
    # SINAD：开关量，if/else 分支
    _v = _get(values, "SINAD")
    if _v is None:
        parts.append("Option to extract signal to noise and distortion ratio = off")
    elif _on(_v):
        parts.append("Option to extract signal to noise and distortion ratio = on")
    else:
        parts.append("Option to extract signal to noise and distortion ratio = off")
    # Peak value：开关量，if/else 分支
    _v = _get(values, "Peak value")
    if _v is None:
        parts.append("Option to extract peak value = off")
    elif _on(_v):
        parts.append("Option to extract peak value = on")
    else:
        parts.append("Option to extract peak value = off")
    # Crest factor：开关量，if/else 分支
    _v = _get(values, "Crest factor")
    if _v is None:
        parts.append("Option to extract crest factor = off")
    elif _on(_v):
        parts.append("Option to extract crest factor = on")
    else:
        parts.append("Option to extract crest factor = off")
    # Clearance factor：开关量，if/else 分支
    _v = _get(values, "Clearance factor")
    if _v is None:
        parts.append("Option to extract clearance factor = off")
    elif _on(_v):
        parts.append("Option to extract clearance factor = on")
    else:
        parts.append("Option to extract clearance factor = off")
    # Impulse factor：开关量，if/else 分支
    _v = _get(values, "Impulse factor")
    if _v is None:
        parts.append("Option to extract impulse factor = off")
    elif _on(_v):
        parts.append("Option to extract impulse factor = on")
    else:
        parts.append("Option to extract impulse factor = off")
    # Feature to output mapping：要填值或数据，取实例值或占位符
    _v = _get(values, "Feature to output mapping")
    if _v not in (None, ''):
        parts.append("Display column indices of features in output section = " + _one(_v))

