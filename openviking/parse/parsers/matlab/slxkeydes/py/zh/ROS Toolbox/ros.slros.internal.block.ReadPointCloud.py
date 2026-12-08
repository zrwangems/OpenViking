# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/ROS Toolbox/ROS/Read_Point_Cloud.md
"""块描述：ros.slros.internal.block.ReadPointCloud（ROS Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ros.slros.internal.block.ReadPointCloud"
TITLE = "Read Point Cloud"
TOOLBOX = "ROS Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "ROS Toolbox/ROS/Read_Point_Cloud.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从 ROS PointCloud2 消息中提取点云"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Read Point Cloud 模块从 ROS sensor_msgs/PointCloud2 消息中提取点云。您可以选择活动 ROS 网络上某个话题的 ROS 消息参数，也可以单独指定消息参数。ROS 消息指定为非虚拟总线。使用 Subscribe 模块从 ROS 网络接收消息，并将该消息输入到 Read Point Cloud 模块。 注意 从网络读取 ROS 点云消息时，消息的 Data 属性可能超过 Simulink® 中设置的最大数组长度。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Msg", "input", "ROS sensor_msgs/PointCloud2 消息 nonvirtual bus"),
    ("XYZ", "output", "XYZ 坐标 matrix | array"),
    ("RGB", "output", "每个点的 RGB 值 matrix | array"),
    ("Intensity", "output", "每个点的强度值 array | matrix"),
    ("ErrorCode", "output", "图像转换的错误代码 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Maximum point cloud size", "Maximum point cloud size", "点云图像的最大大小", "value", "[480 640]"),
    ("Preserve point cloud structure", "Preserve point cloud structure", "点云数据输出形状保留", "toggle", "off"),
    ("Show RGB output port", "Show RGB output port", "RGB 端口切换", "toggle", "off"),
    ("Show Intensity output port", "Show Intensity output port", "Intensity 端口切换", "toggle", "off"),
    ("Show ErrorCode output port", "Show ErrorCode output port", "ErrorCode 端口切换", "toggle", "on"),
    ("Output variable-size signals", "Output variable-size signals", "可变大小信号输出切换", "toggle", "off"),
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
        parts.append("点云图像的最大大小 = [480 640]")
    else:
        parts.append("点云图像的最大大小 = " + _one(_v))
    # Preserve point cloud structure：开关量，if/else 分支
    _v = _get(values, "Preserve point cloud structure")
    if _v is None:
        parts.append("点云数据输出形状保留 = 关")
    elif _on(_v):
        parts.append("点云数据输出形状保留 = 开")
    else:
        parts.append("点云数据输出形状保留 = 关")
    # Show RGB output port：开关量，if/else 分支
    _v = _get(values, "Show RGB output port")
    if _v is None:
        parts.append("RGB 端口切换 = 关")
    elif _on(_v):
        parts.append("RGB 端口切换 = 开")
    else:
        parts.append("RGB 端口切换 = 关")
    # Show Intensity output port：开关量，if/else 分支
    _v = _get(values, "Show Intensity output port")
    if _v is None:
        parts.append("Intensity 端口切换 = 关")
    elif _on(_v):
        parts.append("Intensity 端口切换 = 开")
    else:
        parts.append("Intensity 端口切换 = 关")
    # Show ErrorCode output port：开关量，if/else 分支
    _v = _get(values, "Show ErrorCode output port")
    if _v is None:
        parts.append("ErrorCode 端口切换 = 开")
    elif _on(_v):
        parts.append("ErrorCode 端口切换 = 开")
    else:
        parts.append("ErrorCode 端口切换 = 关")
    # Output variable-size signals：开关量，if/else 分支
    _v = _get(values, "Output variable-size signals")
    if _v is None:
        parts.append("可变大小信号输出切换 = 关")
    elif _on(_v):
        parts.append("可变大小信号输出切换 = 开")
    else:
        parts.append("可变大小信号输出切换 = 关")

