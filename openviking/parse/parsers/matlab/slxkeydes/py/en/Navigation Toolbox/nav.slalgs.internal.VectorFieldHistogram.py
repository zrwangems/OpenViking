# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Navigation Toolbox/Control Algorithms/Vector_Field_Histogram.md
"""块描述：nav.slalgs.internal.VectorFieldHistogram（Navigation Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "nav.slalgs.internal.VectorFieldHistogram"
TITLE = "Vector Field Histogram"
TOOLBOX = "Navigation Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Navigation Toolbox/Control Algorithms/Vector_Field_Histogram.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Avoid obstacles using vector field histogram"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Vector Field Histogram (VFH) block enables your vehicle to avoid obstacles based on range sensor data."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Ranges", "input", "Range values from scan data vector of scalars"),
    ("Angles", "input", "Angle values from scan data vector of scalars"),
    ("TargetDir", "input", "Target direction for vehicle scalar"),
    ("SteerDir", "output", "Steering direction for vehicle scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of angular sectors", "Number of angular sectors", "Number of bins used to create the histograms", "value", "180"),
    ("Range distance limits (m)", "Range distance limits (m)", "Limits for range readings", "value", "[0.05 2]"),
    ("Histogram thresholds", "Histogram thresholds", "Thresholds for computing binary histogram", "value", "[3 10]"),
    ("vehicle radius (m)", "vehicle radius (m)", "Radius of the vehicle", "value", "0.1"),
    ("Safety distance (m)", "Safety distance (m)", "Safety distance around the vehicle", "value", "0.1"),
    ("Minimum turning radius (m)", "Minimum turning radius (m)", "Minimum turning radius at current speed", "value", "0.1"),
    ("Simulate using", "Simulate using", "Specify type of simulation to run", "choice", "Code generation"),
    ("Target direction weight", "Target direction weight", "Cost function weight for target direction", "value", "5"),
    ("Current direction weight", "Current direction weight", "Cost function weight for current direction", "value", "2"),
    ("Previous direction weight", "Previous direction weight", "Cost function weight for previous direction", "value", "2"),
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
    # Number of angular sectors：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of angular sectors")
    if _v in (None, ''):
        parts.append("Number of bins used to create the histograms = 180")
    else:
        parts.append("Number of bins used to create the histograms = " + _one(_v))
    # Range distance limits (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range distance limits (m)")
    if _v in (None, ''):
        parts.append("Limits for range readings = [0.05 2]")
    else:
        parts.append("Limits for range readings = " + _one(_v))
    # Histogram thresholds：要填值或数据，取实例值或占位符
    _v = _get(values, "Histogram thresholds")
    if _v in (None, ''):
        parts.append("Thresholds for computing binary histogram = [3 10]")
    else:
        parts.append("Thresholds for computing binary histogram = " + _one(_v))
    # vehicle radius (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "vehicle radius (m)")
    if _v in (None, ''):
        parts.append("Radius of the vehicle = 0.1")
    else:
        parts.append("Radius of the vehicle = " + _one(_v))
    # Safety distance (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Safety distance (m)")
    if _v in (None, ''):
        parts.append("Safety distance around the vehicle = 0.1")
    else:
        parts.append("Safety distance around the vehicle = " + _one(_v))
    # Minimum turning radius (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum turning radius (m)")
    if _v in (None, ''):
        parts.append("Minimum turning radius at current speed = 0.1")
    else:
        parts.append("Minimum turning radius at current speed = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Specify type of simulation to run = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("Specify type of simulation to run = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("Specify type of simulation to run = Interpreted execution")
    else:
        parts.append("Specify type of simulation to run = " + _one(_v))
    # Target direction weight：要填值或数据，取实例值或占位符
    _v = _get(values, "Target direction weight")
    if _v in (None, ''):
        parts.append("Cost function weight for target direction = 5")
    else:
        parts.append("Cost function weight for target direction = " + _one(_v))
    # Current direction weight：要填值或数据，取实例值或占位符
    _v = _get(values, "Current direction weight")
    if _v in (None, ''):
        parts.append("Cost function weight for current direction = 2")
    else:
        parts.append("Cost function weight for current direction = " + _one(_v))
    # Previous direction weight：要填值或数据，取实例值或占位符
    _v = _get(values, "Previous direction weight")
    if _v in (None, ''):
        parts.append("Cost function weight for previous direction = 2")
    else:
        parts.append("Cost function weight for previous direction = " + _one(_v))

