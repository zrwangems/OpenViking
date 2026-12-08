# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/UAV Toolbox/Simulation 3D/Video_Send.md
"""块描述：uav.sluav.internal.system.VideoSend（UAV Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "uav.sluav.internal.system.VideoSend"
TITLE = "Video Send"
TOOLBOX = "UAV Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "UAV Toolbox/Simulation 3D/Video_Send.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将视频流发送到远程硬件"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Video Send 模块将视频流从 Simulink® 发送到指定的远程设备。对于硬件在环仿真应用，您可以将从 Unreal Engine® 场景收集的灰度图像和 RGB 图像，以及深度和激光雷达点云数据发送到远程设备。您还可以指定视频流的压缩和质量。为了流式传输视频，此模块会选择第一个可用的本地 UDP 端口，而不考虑您指定的远程端口。此模块使用 Gstreamer 框架处理数据流式传输。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "input", "要流式传输的 RGB 或灰度图像信号 M -by- N -by- 3 matrix | M -by- N matrix"),
    ("R", "input", "要流式传输的 RGB 图像的红色通道信号 M -by- N matrix."),
    ("G", "input", "要流式传输的 RGB 图像的绿色通道信号 M -by- N matrix"),
    ("B", "input", "要流式传输的 RGB 图像的蓝色通道信号 M -by- N matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Format", "Format", "输入视频流信号格式", "choice", "RGB"),
    ("Image signal", "Image signal", "RGB 图像输入信号的性质", "choice", "One multidimensional signal"),
    ("Compression", "Compression", "视频流的压缩格式", "choice", "JPEG"),
    ("Quality", "Quality", "视频流的质量", "choice", "85"),
    ("Max frame time (ms)", "Max frame time (ms)", "每帧最大时间", "value", "30"),
    ("Remote address", "Remote address", "远程", "value", "IP address 127.0.0.1"),
    ("Remote port", "Remote port", "远程", "choice", "IP port 5004"),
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
    # Format：选择量，按文档取值分支
    _v = _get(values, "Format")
    if _v is None:
        parts.append("输入视频流信号格式 = RGB")
    elif _same(_v, "RGB"):
        parts.append("输入视频流信号格式 = RGB")
    elif _same(_v, "Grayscale"):
        parts.append("输入视频流信号格式 = Grayscale")
    elif _same(_v, "Grayscale (16-bit)"):
        parts.append("输入视频流信号格式 = Grayscale (16-bit)")
    else:
        parts.append("输入视频流信号格式 = " + _one(_v))
    # Image signal：选择量，按文档取值分支
    _v = _get(values, "Image signal")
    if _v is None:
        parts.append("RGB 图像输入信号的性质 = One multidimensional signal")
    elif _same(_v, "One multidimensional signal"):
        parts.append("RGB 图像输入信号的性质 = One multidimensional signal")
    elif _same(_v, "Separate color signals"):
        parts.append("RGB 图像输入信号的性质 = Separate color signals")
    else:
        parts.append("RGB 图像输入信号的性质 = " + _one(_v))
    # Compression：选择量，按文档取值分支
    _v = _get(values, "Compression")
    if _v is None:
        parts.append("视频流的压缩格式 = JPEG")
    elif _same(_v, "JPEG"):
        parts.append("视频流的压缩格式 = JPEG")
    elif _same(_v, "VP8"):
        parts.append("视频流的压缩格式 = VP8")
    elif _same(_v, "VP9"):
        parts.append("视频流的压缩格式 = VP9")
    else:
        parts.append("视频流的压缩格式 = " + _one(_v))
    # Quality：选择量，按文档取值分支
    _v = _get(values, "Quality")
    if _v is None:
        parts.append("视频流的质量 = 85")
    elif _same(_v, "85"):
        parts.append("视频流的质量 = 85")
    elif _same(_v, "0 - 100"):
        parts.append("视频流的质量 = 0 - 100")
    else:
        parts.append("视频流的质量 = " + _one(_v))
    # Max frame time (ms)：要填值或数据，取实例值或占位符
    _v = _get(values, "Max frame time (ms)")
    if _v in (None, ''):
        parts.append("每帧最大时间 = 30")
    else:
        parts.append("每帧最大时间 = " + _one(_v))
    # Remote address：要填值或数据，取实例值或占位符
    _v = _get(values, "Remote address")
    if _v in (None, ''):
        parts.append("远程 = IP 地址 127.0.0.1")
    else:
        parts.append("远程 = " + _one(_v))
    # Remote port：选择量，按文档取值分支
    _v = _get(values, "Remote port")
    if _v is None:
        parts.append("远程 = IP 端口 5004")
    elif _same(_v, "IP port 5004"):
        parts.append("远程 = IP 端口 5004")
    elif _same(_v, "0-65535"):
        parts.append("远程 = 0-65535")
    else:
        parts.append("远程 = " + _one(_v))

