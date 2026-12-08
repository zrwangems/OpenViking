# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Computer Vision Toolbox/Sinks/Point_Cloud_Viewer.md
"""块描述：PointCloudViewer（Computer Vision Toolbox，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PointCloudViewer"
TITLE = "Point Cloud Viewer"
TOOLBOX = "Computer Vision Toolbox"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Sinks/Point_Cloud_Viewer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "可视化流式点云数据序列"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Point Cloud Viewer 模块会创建一个 Point Cloud Viewer 窗口，以显示从 Microsoft® Kinect® 或激光雷达传感器等设备流式传输的 3-D 点云数据序列。Point Cloud Viewer 模块还在 Point Cloud Viewer 窗口中提供仿真控制，用于播放、暂停和逐步遍历流式点云数据序列。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Location", "input", "3-D 坐标空间中点的位置 matrix | array"),
    ("Color", "input", "点云颜色 [] | matrix | array"),
    ("Intensity", "input", "灰度强度 [] | vector | matrix | array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Open at Start of Simulation", "Open at Start of Simulation", "在仿真开始时打开 Point Cloud Viewer 窗口", "toggle", "on"),
    ("Location Port", "Location Port", "启用点位置作为输入", "toggle", "on"),
    ("Location and Color Port", "Location and Color Port", "启用点位置和颜色作为输入", "toggle", "off"),
    ("Location and Intensity Port", "Location and Intensity Port", "启用点位置和强度作为输入", "toggle", "off"),
    ("Display the full path", "Display the full path", "在标题栏中显示源数据的完整路径", "toggle", "off"),
    ("Bring All Point Cloud Viewer Windows Forward", "Bring All Point Cloud Viewer Windows Forward", "将所有 Point Cloud Viewer 窗口置于显示最前面", "toggle", "off"),
    ("Simulation Toolbar", "Simulation Toolbar", "显示仿真工具栏", "toggle", "on"),
    ("Status Bar", "Status Bar", "显示状态栏", "toggle", "on"),
    ("Highlight Simulink Block", "Highlight Simulink Block", "突出显示 Point Cloud Viewer 模块", "toggle", "off"),
    ("Run", "Run", "查看整个点云序列", "toggle", "off"),
    ("Continue", "Continue", "继续查看点云序列", "toggle", "off"),
    ("Stop", "Stop", "停止查看点云序列", "toggle", "off"),
    ("Drop Frames to Improve Performance", "Drop Frames to Improve Performance", "降低输入点云序列的帧速率", "toggle", "on"),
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
        parts.append("在仿真开始时打开 Point Cloud Viewer 窗口 = 开")
    elif _on(_v):
        parts.append("在仿真开始时打开 Point Cloud Viewer 窗口 = 开")
    else:
        parts.append("在仿真开始时打开 Point Cloud Viewer 窗口 = 关")
    # Location Port：开关量，if/else 分支
    _v = _get(values, "Location Port")
    if _v is None:
        parts.append("启用点位置作为输入 = 开")
    elif _on(_v):
        parts.append("启用点位置作为输入 = 开")
    else:
        parts.append("启用点位置作为输入 = 关")
    # Location and Color Port：开关量，if/else 分支
    _v = _get(values, "Location and Color Port")
    if _v is None:
        parts.append("启用点位置和颜色作为输入 = 关")
    elif _on(_v):
        parts.append("启用点位置和颜色作为输入 = 开")
    else:
        parts.append("启用点位置和颜色作为输入 = 关")
    # Location and Intensity Port：开关量，if/else 分支
    _v = _get(values, "Location and Intensity Port")
    if _v is None:
        parts.append("启用点位置和强度作为输入 = 关")
    elif _on(_v):
        parts.append("启用点位置和强度作为输入 = 开")
    else:
        parts.append("启用点位置和强度作为输入 = 关")
    # Display the full path：开关量，if/else 分支
    _v = _get(values, "Display the full path")
    if _v is None:
        parts.append("在标题栏中显示源数据的完整路径 = 关")
    elif _on(_v):
        parts.append("在标题栏中显示源数据的完整路径 = 开")
    else:
        parts.append("在标题栏中显示源数据的完整路径 = 关")
    # Bring All Point Cloud Viewer Windows Forward：开关量，if/else 分支
    _v = _get(values, "Bring All Point Cloud Viewer Windows Forward")
    if _v is None:
        parts.append("将所有 Point Cloud Viewer 窗口置于显示最前面 = 关")
    elif _on(_v):
        parts.append("将所有 Point Cloud Viewer 窗口置于显示最前面 = 开")
    else:
        parts.append("将所有 Point Cloud Viewer 窗口置于显示最前面 = 关")
    # Simulation Toolbar：开关量，if/else 分支
    _v = _get(values, "Simulation Toolbar")
    if _v is None:
        parts.append("显示仿真工具栏 = 开")
    elif _on(_v):
        parts.append("显示仿真工具栏 = 开")
    else:
        parts.append("显示仿真工具栏 = 关")
    # Status Bar：开关量，if/else 分支
    _v = _get(values, "Status Bar")
    if _v is None:
        parts.append("显示状态栏 = 开")
    elif _on(_v):
        parts.append("显示状态栏 = 开")
    else:
        parts.append("显示状态栏 = 关")
    # Highlight Simulink Block：开关量，if/else 分支
    _v = _get(values, "Highlight Simulink Block")
    if _v is None:
        parts.append("突出显示 Point Cloud Viewer 模块 = 关")
    elif _on(_v):
        parts.append("突出显示 Point Cloud Viewer 模块 = 开")
    else:
        parts.append("突出显示 Point Cloud Viewer 模块 = 关")
    # Run：开关量，if/else 分支
    _v = _get(values, "Run")
    if _v is None:
        parts.append("查看整个点云序列 = 关")
    elif _on(_v):
        parts.append("查看整个点云序列 = 开")
    else:
        parts.append("查看整个点云序列 = 关")
    # Continue：开关量，if/else 分支
    _v = _get(values, "Continue")
    if _v is None:
        parts.append("继续查看点云序列 = 关")
    elif _on(_v):
        parts.append("继续查看点云序列 = 开")
    else:
        parts.append("继续查看点云序列 = 关")
    # Stop：开关量，if/else 分支
    _v = _get(values, "Stop")
    if _v is None:
        parts.append("停止查看点云序列 = 关")
    elif _on(_v):
        parts.append("停止查看点云序列 = 开")
    else:
        parts.append("停止查看点云序列 = 关")
    # Drop Frames to Improve Performance：开关量，if/else 分支
    _v = _get(values, "Drop Frames to Improve Performance")
    if _v is None:
        parts.append("降低输入点云序列的帧速率 = 开")
    elif _on(_v):
        parts.append("降低输入点云序列的帧速率 = 开")
    else:
        parts.append("降低输入点云序列的帧速率 = 关")

