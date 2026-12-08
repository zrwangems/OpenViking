# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Utilities/Axes Transformations/LLA_to_Flat_Earth.md
"""块描述：LLA2Flat（Aerospace Blockset，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "LLA2Flat"
TITLE = "LLA to Flat Earth"
TOOLBOX = "Aerospace Blockset"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Utilities/Axes Transformations/LLA_to_Flat_Earth.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "根据大地纬度、经度和高度估计平面地球位置"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "LLA to Flat Earth 模块将大地纬度 (μ¯)、经度 (ι¯) 和高度 (h) 转换为 3×1 的平地位置向量 (p¯)。纬度和经度值可为任意值。但是，由于极点处的奇异性，纬度值 +90 和 -90 可能返回意外值。有关平地（局部切平面）坐标系的详细信息，请参阅算法。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("μl", "input", "大地纬度和经度 2-by-1 vector"),
    ("h", "input", "高度 scalar"),
    ("h ref", "input", "参考高度 scalar"),
    ("μ ref l ref", "input", "参考位置 2-by-1 vector"),
    ("ψ ref", "input", "平面地球 x 轴的方向 scalar"),
    ("X e", "output", "位置 3-by-1 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "单位 Metric", "choice", "(MKS)"),
    ("Planet model", "Planet model", "行星模型 Earth", "choice", "(WGS84)"),
    ("Flattening", "Flattening", "行星扁率", "value", "1/298.257223563"),
    ("Equatorial radius of planet", "Equatorial radius of planet", "行星赤道半径", "value", "6378137"),
    ("Input reference position and orientation", "Input reference position and orientation", "将参考位置和方向作为端口输入", "toggle", "off"),
    ("Reference geodetic latitude and longitude (deg)", "Reference geodetic latitude and longitude (deg)", "初始大地纬度和经度", "value", "[0 10]"),
    ("Direction of local tangent plane x-axis (degrees clockwise from north)", "Direction of local tangent plane x-axis (degrees clockwise from north)", "角度", "value", "0"),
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
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("单位 Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("单位 Metric = (MKS)")
    elif _same(_v, "English"):
        parts.append("单位 Metric = English")
    else:
        parts.append("单位 Metric = " + _one(_v))
    # Planet model：选择量，按文档取值分支
    _v = _get(values, "Planet model")
    if _v is None:
        parts.append("行星模型 Earth = (WGS84)")
    elif _same(_v, "(WGS84)"):
        parts.append("行星模型 Earth = (WGS84)")
    elif _same(_v, "Custom"):
        parts.append("行星模型 Earth = Custom")
    else:
        parts.append("行星模型 Earth = " + _one(_v))
    # Flattening：要填值或数据，取实例值或占位符
    _v = _get(values, "Flattening")
    if _v in (None, ''):
        parts.append("行星扁率 = 1/298.257223563")
    else:
        parts.append("行星扁率 = " + _one(_v))
    # Equatorial radius of planet：要填值或数据，取实例值或占位符
    _v = _get(values, "Equatorial radius of planet")
    if _v in (None, ''):
        parts.append("行星赤道半径 = 6378137")
    else:
        parts.append("行星赤道半径 = " + _one(_v))
    # Input reference position and orientation：开关量，if/else 分支
    _v = _get(values, "Input reference position and orientation")
    if _v is None:
        parts.append("将参考位置和方向作为端口输入 = 关")
    elif _on(_v):
        parts.append("将参考位置和方向作为端口输入 = 开")
    else:
        parts.append("将参考位置和方向作为端口输入 = 关")
    # Reference geodetic latitude and longitude (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference geodetic latitude and longitude (deg)")
    if _v in (None, ''):
        parts.append("初始大地纬度和经度 = [0 10]")
    else:
        parts.append("初始大地纬度和经度 = " + _one(_v))
    # Direction of local tangent plane x-axis (degrees clockwise from north)：要填值或数据，取实例值或占位符
    _v = _get(values, "Direction of local tangent plane x-axis (degrees clockwise from north)")
    if _v in (None, ''):
        parts.append("角度 = 0")
    else:
        parts.append("角度 = " + _one(_v))

