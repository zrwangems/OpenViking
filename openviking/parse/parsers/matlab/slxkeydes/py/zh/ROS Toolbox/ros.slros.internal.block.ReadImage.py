# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/ROS Toolbox/ROS/Read_Image.md
"""块描述：ros.slros.internal.block.ReadImage（ROS Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ros.slros.internal.block.ReadImage"
TITLE = "Read Image"
TOOLBOX = "ROS Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "ROS Toolbox/ROS/Read_Image.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从 ROS Image 消息中提取图像"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Read Image 模块从 ROS sensor_msgs/Image 或 sensor_msgs/CompressedImage 消息中提取图像。您可以选择活动 ROS 网络上某个话题的 ROS 消息参数，也可以单独指定消息参数。ROS 消息指定为非虚拟总线。使用 Subscribe 模块输出从 ROS 网络接收消息，并将该消息输入到 Read Image 模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Msg", "input", "ROS sensor_msgs/Image 或 sensor_msgs/CompressedImage 消息 nonvirtual bus"),
    ("Image", "output", "提取的图像信号 M -by- N -by-3 matrix | M -by- N matrix"),
    ("AlphaChannel", "output", "图像 alpha 通道 M -by- N matrix"),
    ("ErrorCode", "output", "图像转换的错误代码 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Maximum Image Size", "Maximum Image Size", "最大图像大小", "value", "[2000 2000]"),
    ("Image Encoding", "Image Encoding", "图像编码", "choice", "rgb8"),
    ("Show Alpha output port", "Show Alpha output port", "切换 AlphaChannel 端口", "toggle", "off"),
    ("Show ErrorCode output port", "Show ErrorCode output port", "切换 ErrorCode 端口", "toggle", "on"),
    ("Output variable-size signals", "Output variable-size signals", "切换可变大小信号输出", "toggle", "off"),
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
    # Maximum Image Size：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum Image Size")
    if _v in (None, ''):
        parts.append("最大图像大小 = [2000 2000]")
    else:
        parts.append("最大图像大小 = " + _one(_v))
    # Image Encoding：选择量，按文档取值分支
    _v = _get(values, "Image Encoding")
    if _v is None:
        parts.append("图像编码 = rgb8")
    elif _same(_v, "rgb8"):
        parts.append("图像编码 = rgb8")
    elif _same(_v, "rgba8"):
        parts.append("图像编码 = rgba8")
    else:
        parts.append("图像编码 = " + _one(_v))
    # Show Alpha output port：开关量，if/else 分支
    _v = _get(values, "Show Alpha output port")
    if _v is None:
        parts.append("切换 AlphaChannel 端口 = 关")
    elif _on(_v):
        parts.append("切换 AlphaChannel 端口 = 开")
    else:
        parts.append("切换 AlphaChannel 端口 = 关")
    # Show ErrorCode output port：开关量，if/else 分支
    _v = _get(values, "Show ErrorCode output port")
    if _v is None:
        parts.append("切换 ErrorCode 端口 = 开")
    elif _on(_v):
        parts.append("切换 ErrorCode 端口 = 开")
    else:
        parts.append("切换 ErrorCode 端口 = 关")
    # Output variable-size signals：开关量，if/else 分支
    _v = _get(values, "Output variable-size signals")
    if _v is None:
        parts.append("切换可变大小信号输出 = 关")
    elif _on(_v):
        parts.append("切换可变大小信号输出 = 开")
    else:
        parts.append("切换可变大小信号输出 = 关")

