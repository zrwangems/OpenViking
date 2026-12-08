# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/ROS Toolbox/ROS/Read_Point_Cloud.md
"""块描述：ros.slros.internal.block.ReadPointCloud（ROS Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ros.slros.internal.block.ReadPointCloud"
TITLE = "Read Point Cloud"
TOOLBOX = "ROS Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "ROS Toolbox/ROS/Read_Point_Cloud.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Extract point cloud from ROS PointCloud2 message"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Read Point Cloud block extracts a point cloud from a ROS sensor_msgs/PointCloud2 message. You can select the ROS message parameters of a topic active on a live ROS network or specify the message parameters separately."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Msg", "input", "ROS sensor_msgs/PointCloud2 message nonvirtual bus"),
    ("XYZ", "output", "XYZ coordinates matrix | array"),
    ("RGB", "output", "RGB values for each point matrix | array"),
    ("Intensity", "output", "Intensity values for each point array | matrix"),
    ("ErrorCode", "output", "Error code for image conversion scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Maximum point cloud size", "Maximum point cloud size", "Maximum point cloud image size", "value", "[480 640]"),
    ("Preserve point cloud structure", "Preserve point cloud structure", "Point cloud data output shape preservation", "toggle", "off"),
    ("Show RGB output port", "Show RGB output port", "RGB port toggle", "toggle", "off"),
    ("Show Intensity output port", "Show Intensity output port", "Intensity port toggle", "toggle", "off"),
    ("Show ErrorCode output port", "Show ErrorCode output port", "ErrorCode port toggle", "toggle", "on"),
    ("Output variable-size signals", "Output variable-size signals", "Variable-size signal output toggle", "toggle", "off"),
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
    # Maximum point cloud size：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum point cloud size")
    if _v in (None, ''):
        parts.append("Maximum point cloud image size = [480 640]")
    else:
        parts.append("Maximum point cloud image size = " + _one(_v))
    # Preserve point cloud structure：开关量，if/else 分支
    _v = _get(values, "Preserve point cloud structure")
    if _v is None:
        parts.append("Point cloud data output shape preservation = off")
    elif _on(_v):
        parts.append("Point cloud data output shape preservation = on")
    else:
        parts.append("Point cloud data output shape preservation = off")
    # Show RGB output port：开关量，if/else 分支
    _v = _get(values, "Show RGB output port")
    if _v is None:
        parts.append("RGB port toggle = off")
    elif _on(_v):
        parts.append("RGB port toggle = on")
    else:
        parts.append("RGB port toggle = off")
    # Show Intensity output port：开关量，if/else 分支
    _v = _get(values, "Show Intensity output port")
    if _v is None:
        parts.append("Intensity port toggle = off")
    elif _on(_v):
        parts.append("Intensity port toggle = on")
    else:
        parts.append("Intensity port toggle = off")
    # Show ErrorCode output port：开关量，if/else 分支
    _v = _get(values, "Show ErrorCode output port")
    if _v is None:
        parts.append("ErrorCode port toggle = on")
    elif _on(_v):
        parts.append("ErrorCode port toggle = on")
    else:
        parts.append("ErrorCode port toggle = off")
    # Output variable-size signals：开关量，if/else 分支
    _v = _get(values, "Output variable-size signals")
    if _v is None:
        parts.append("Variable-size signal output toggle = off")
    elif _on(_v):
        parts.append("Variable-size signal output toggle = on")
    else:
        parts.append("Variable-size signal output toggle = off")

