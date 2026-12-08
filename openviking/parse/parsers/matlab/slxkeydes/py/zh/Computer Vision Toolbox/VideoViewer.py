# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Computer Vision Toolbox/Sinks/Video_Viewer.md
"""块描述：VideoViewer（Computer Vision Toolbox，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "VideoViewer"
TITLE = "Video Viewer"
TOOLBOX = "Computer Vision Toolbox"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Sinks/Video_Viewer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "显示图像或视频帧"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Video Viewer 模块显示图像或视频帧。此模块提供仿真控制，以便在流式传输视频或图像序列时播放、暂停和单步执行。此模块还提供用于分析感兴趣区域像素的工具。 播放控制 — 使用 Run、Step Forward 和 Stop 按钮控制视频播放、导出到 Image Viewer — 要使用 Image Viewer 应用在单独窗口中打开显示的图像，请选择 File > Export to Image Viewer。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "input", "输入图像或视频 matrix | array"),
    ("R", "input", "图像或视频的红色分量 matrix | array"),
    ("G", "input", "图像或视频的绿色分量 matrix | array"),
    ("B", "input", "图像或视频的蓝色分量 matrix | array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Open at Start of Simulation", "Open at Start of Simulation", "在仿真开始时打开 Video Viewer 窗口", "toggle", "on"),
    ("Separate Color Signals", "Separate Color Signals", "启用单独的 R、G 和 B 颜色通道作为输入", "toggle", "off"),
    ("One Multi-Dimensional Signal", "One Multi-Dimensional Signal", "启用一个多维信号作为输入", "toggle", "on"),
    ("Display the full path", "Display the full path", "在标题栏中显示源数据的完整路径", "toggle", "off"),
    ("Open new Image Viewer window for each export", "Open new Image Viewer window for each export", "为每个导出的视频帧打开新的 Image Viewer 窗口", "toggle", "on"),
    ("Colormap", "Colormap", "设置颜色图", "value", "gray(256)"),
    ("Specify range of displayed pixel values [-Inf to Inf]", "Specify range of displayed pixel values [-Inf to Inf]", "指定要显示的强度值范围", "toggle", "off"),
    ("Min", "Min", "最小强度值", "value", "0"),
    ("Max", "Max", "最大强度值", "value", "255"),
    ("Drop Frames to Improve Performance", "Drop Frames to Improve Performance", "降低输入视频信号的帧率", "toggle", "on"),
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
    # Open at Start of Simulation：开关量，if/else 分支
    _v = _get(values, "Open at Start of Simulation")
    if _v is None:
        parts.append("在仿真开始时打开 Video Viewer 窗口 = 开")
    elif _on(_v):
        parts.append("在仿真开始时打开 Video Viewer 窗口 = 开")
    else:
        parts.append("在仿真开始时打开 Video Viewer 窗口 = 关")
    # Separate Color Signals：开关量，if/else 分支
    _v = _get(values, "Separate Color Signals")
    if _v is None:
        parts.append("启用单独的 R、G 和 B 颜色通道作为输入 = 关")
    elif _on(_v):
        parts.append("启用单独的 R、G 和 B 颜色通道作为输入 = 开")
    else:
        parts.append("启用单独的 R、G 和 B 颜色通道作为输入 = 关")
    # One Multi-Dimensional Signal：开关量，if/else 分支
    _v = _get(values, "One Multi-Dimensional Signal")
    if _v is None:
        parts.append("启用一个多维信号作为输入 = 开")
    elif _on(_v):
        parts.append("启用一个多维信号作为输入 = 开")
    else:
        parts.append("启用一个多维信号作为输入 = 关")
    # Display the full path：开关量，if/else 分支
    _v = _get(values, "Display the full path")
    if _v is None:
        parts.append("在标题栏中显示源数据的完整路径 = 关")
    elif _on(_v):
        parts.append("在标题栏中显示源数据的完整路径 = 开")
    else:
        parts.append("在标题栏中显示源数据的完整路径 = 关")
    # Open new Image Viewer window for each export：开关量，if/else 分支
    _v = _get(values, "Open new Image Viewer window for each export")
    if _v is None:
        parts.append("为每个导出的视频帧打开新的 Image Viewer 窗口 = 开")
    elif _on(_v):
        parts.append("为每个导出的视频帧打开新的 Image Viewer 窗口 = 开")
    else:
        parts.append("为每个导出的视频帧打开新的 Image Viewer 窗口 = 关")
    # Colormap：要填值或数据，取实例值或占位符
    _v = _get(values, "Colormap")
    if _v in (None, ''):
        parts.append("设置颜色图 = gray(256)")
    else:
        parts.append("设置颜色图 = " + _one(_v))
    # Specify range of displayed pixel values [-Inf to Inf]：开关量，if/else 分支
    _v = _get(values, "Specify range of displayed pixel values [-Inf to Inf]")
    if _v is None:
        parts.append("指定要显示的强度值范围 = 关")
    elif _on(_v):
        parts.append("指定要显示的强度值范围 = 开")
    else:
        parts.append("指定要显示的强度值范围 = 关")
    # Min：要填值或数据，取实例值或占位符
    _v = _get(values, "Min")
    if _v in (None, ''):
        parts.append("最小强度值 = 0")
    else:
        parts.append("最小强度值 = " + _one(_v))
    # Max：要填值或数据，取实例值或占位符
    _v = _get(values, "Max")
    if _v in (None, ''):
        parts.append("最大强度值 = 255")
    else:
        parts.append("最大强度值 = " + _one(_v))
    # Drop Frames to Improve Performance：开关量，if/else 分支
    _v = _get(values, "Drop Frames to Improve Performance")
    if _v is None:
        parts.append("降低输入视频信号的帧率 = 开")
    elif _on(_v):
        parts.append("降低输入视频信号的帧率 = 开")
    else:
        parts.append("降低输入视频信号的帧率 = 关")

