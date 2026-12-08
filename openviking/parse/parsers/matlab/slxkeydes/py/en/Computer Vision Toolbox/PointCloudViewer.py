# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Computer Vision Toolbox/Sinks/Point_Cloud_Viewer.md
"""块描述：PointCloudViewer（Computer Vision Toolbox，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PointCloudViewer"
TITLE = "Point Cloud Viewer"
TOOLBOX = "Computer Vision Toolbox"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Sinks/Point_Cloud_Viewer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Visualize streaming point cloud data sequence"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Point Cloud Viewer block creates a Point Cloud Viewer window to display a sequence of 3-D point cloud data that streams from a device such as a Microsoft® Kinect® or a lidar sensor."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Location", "input", "Positions of points in 3-D coordinate space matrix | array"),
    ("Color", "input", "Color of point cloud [] | matrix | array"),
    ("Intensity", "input", "Grayscale intensities [] | vector | matrix | array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Open at Start of Simulation", "Open at Start of Simulation", "Open Point Cloud Viewer window at start of simulation", "toggle", "on"),
    ("Location Port", "Location Port", "Enable point location as input", "toggle", "on"),
    ("Location and Color Port", "Location and Color Port", "Enable point location and color as input", "toggle", "off"),
    ("Location and Intensity Port", "Location and Intensity Port", "Enable point location and intensity as input", "toggle", "off"),
    ("Display the full path", "Display the full path", "Display full path of source data in title bar", "toggle", "off"),
    ("Bring All Point Cloud Viewer Windows Forward", "Bring All Point Cloud Viewer Windows Forward", "Bring all Point Cloud Viewer windows to front of display", "toggle", "off"),
    ("Simulation Toolbar", "Simulation Toolbar", "Show simulation toolbar", "toggle", "on"),
    ("Status Bar", "Status Bar", "Show status bar", "toggle", "on"),
    ("Highlight Simulink Block", "Highlight Simulink Block", "Highlight Point Cloud Viewer block", "toggle", "off"),
    ("Run", "Run", "View entire point cloud sequence", "toggle", "off"),
    ("Continue", "Continue", "Continue viewing the point cloud sequence", "toggle", "off"),
    ("Stop", "Stop", "Stop viewing the point cloud sequence", "toggle", "off"),
    ("Drop Frames to Improve Performance", "Drop Frames to Improve Performance", "Reduce frame rate of input point cloud sequence", "toggle", "on"),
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
        parts.append("Open Point Cloud Viewer window at start of simulation = on")
    elif _on(_v):
        parts.append("Open Point Cloud Viewer window at start of simulation = on")
    else:
        parts.append("Open Point Cloud Viewer window at start of simulation = off")
    # Location Port：开关量，if/else 分支
    _v = _get(values, "Location Port")
    if _v is None:
        parts.append("Enable point location as input = on")
    elif _on(_v):
        parts.append("Enable point location as input = on")
    else:
        parts.append("Enable point location as input = off")
    # Location and Color Port：开关量，if/else 分支
    _v = _get(values, "Location and Color Port")
    if _v is None:
        parts.append("Enable point location and color as input = off")
    elif _on(_v):
        parts.append("Enable point location and color as input = on")
    else:
        parts.append("Enable point location and color as input = off")
    # Location and Intensity Port：开关量，if/else 分支
    _v = _get(values, "Location and Intensity Port")
    if _v is None:
        parts.append("Enable point location and intensity as input = off")
    elif _on(_v):
        parts.append("Enable point location and intensity as input = on")
    else:
        parts.append("Enable point location and intensity as input = off")
    # Display the full path：开关量，if/else 分支
    _v = _get(values, "Display the full path")
    if _v is None:
        parts.append("Display full path of source data in title bar = off")
    elif _on(_v):
        parts.append("Display full path of source data in title bar = on")
    else:
        parts.append("Display full path of source data in title bar = off")
    # Bring All Point Cloud Viewer Windows Forward：开关量，if/else 分支
    _v = _get(values, "Bring All Point Cloud Viewer Windows Forward")
    if _v is None:
        parts.append("Bring all Point Cloud Viewer windows to front of display = off")
    elif _on(_v):
        parts.append("Bring all Point Cloud Viewer windows to front of display = on")
    else:
        parts.append("Bring all Point Cloud Viewer windows to front of display = off")
    # Simulation Toolbar：开关量，if/else 分支
    _v = _get(values, "Simulation Toolbar")
    if _v is None:
        parts.append("Show simulation toolbar = on")
    elif _on(_v):
        parts.append("Show simulation toolbar = on")
    else:
        parts.append("Show simulation toolbar = off")
    # Status Bar：开关量，if/else 分支
    _v = _get(values, "Status Bar")
    if _v is None:
        parts.append("Show status bar = on")
    elif _on(_v):
        parts.append("Show status bar = on")
    else:
        parts.append("Show status bar = off")
    # Highlight Simulink Block：开关量，if/else 分支
    _v = _get(values, "Highlight Simulink Block")
    if _v is None:
        parts.append("Highlight Point Cloud Viewer block = off")
    elif _on(_v):
        parts.append("Highlight Point Cloud Viewer block = on")
    else:
        parts.append("Highlight Point Cloud Viewer block = off")
    # Run：开关量，if/else 分支
    _v = _get(values, "Run")
    if _v is None:
        parts.append("View entire point cloud sequence = off")
    elif _on(_v):
        parts.append("View entire point cloud sequence = on")
    else:
        parts.append("View entire point cloud sequence = off")
    # Continue：开关量，if/else 分支
    _v = _get(values, "Continue")
    if _v is None:
        parts.append("Continue viewing the point cloud sequence = off")
    elif _on(_v):
        parts.append("Continue viewing the point cloud sequence = on")
    else:
        parts.append("Continue viewing the point cloud sequence = off")
    # Stop：开关量，if/else 分支
    _v = _get(values, "Stop")
    if _v is None:
        parts.append("Stop viewing the point cloud sequence = off")
    elif _on(_v):
        parts.append("Stop viewing the point cloud sequence = on")
    else:
        parts.append("Stop viewing the point cloud sequence = off")
    # Drop Frames to Improve Performance：开关量，if/else 分支
    _v = _get(values, "Drop Frames to Improve Performance")
    if _v is None:
        parts.append("Reduce frame rate of input point cloud sequence = on")
    elif _on(_v):
        parts.append("Reduce frame rate of input point cloud sequence = on")
    else:
        parts.append("Reduce frame rate of input point cloud sequence = off")

