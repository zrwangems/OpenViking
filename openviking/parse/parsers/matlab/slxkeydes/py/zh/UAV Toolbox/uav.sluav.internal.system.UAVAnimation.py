# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/UAV Toolbox/Utilities/UAV_Animation.md
"""块描述：uav.sluav.internal.system.UAVAnimation（UAV Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "uav.sluav.internal.system.UAVAnimation"
TITLE = "UAV Animation"
TOOLBOX = "UAV Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "UAV Toolbox/Utilities/UAV_Animation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用平移和旋转对 UAV 飞行路径进行动画显示"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "UAV Animation 模块根据输入的平移和旋转数组，为一个或多个无人机 (UAV) 飞行路径制作动画。输出图会针对固定翼或多旋翼 UAV，在给定位置和姿态下显示可视化网格。要在仿真后打开该图，请点击模块封装中的 显示动画。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Translation", "input", "UAV 的 xyz 位置 matrix"),
    ("Rotation", "input", "UAV 机体坐标系的旋转 matrix | m -by-4 matrix"),
    ("UAV Type", "input", "UAV 网格类型 vector"),
    ("UAV Mesh Configuration", "input", "UAV 网格配置 vector | matrix"),
    ("Marker", "input", "UAV 标记配置 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of UAVs", "Number of UAVs", "要显示的", "value", "UAV to display 1"),
    ("Enable dynamic UAV mesh configuration", "Enable dynamic UAV mesh configuration", "动态 UAV 网格配置", "toggle", "off"),
    ("UAV Type", "UAV Type", "要显示的 UAV 网格类型", "choice", "Multirotor"),
    ("UAV size", "UAV size", "框架和附加网格的大小", "value", "1"),
    ("UAV mesh color", "UAV mesh color", "UAV 网格颜色", "choice", "[1 0 0]"),
    ("UAV mesh and trajectory alpha", "UAV mesh and trajectory alpha", "UAV 网格和轨迹的透明度", "value", "UAV mesh and trajectory 1"),
    ("Inertial frame z-axis direction", "Inertial frame z-axis direction", "惯性坐标系 z 轴正方向", "choice", "Down"),
    ("Rotation format", "Rotation format", "旋转输入的格式", "choice", "Quaternion"),
    ("Draw marker", "Draw marker", "启用标记", "toggle", "off"),
    ("Sample time", "Sample time", "输出之间的间隔", "value", "–1"),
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
    # Number of UAVs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of UAVs")
    if _v in (None, ''):
        parts.append("要显示的 = UAV 数量 1")
    else:
        parts.append("要显示的 = " + _one(_v))
    # Enable dynamic UAV mesh configuration：开关量，if/else 分支
    _v = _get(values, "Enable dynamic UAV mesh configuration")
    if _v is None:
        parts.append("动态 UAV 网格配置 = 关")
    elif _on(_v):
        parts.append("动态 UAV 网格配置 = 开")
    else:
        parts.append("动态 UAV 网格配置 = 关")
    # UAV Type：选择量，按文档取值分支
    _v = _get(values, "UAV Type")
    if _v is None:
        parts.append("要显示的 UAV 网格类型 = Multirotor")
    elif _same(_v, "Multirotor"):
        parts.append("要显示的 UAV 网格类型 = Multirotor")
    elif _same(_v, "FixedWing"):
        parts.append("要显示的 UAV 网格类型 = FixedWing")
    else:
        parts.append("要显示的 UAV 网格类型 = " + _one(_v))
    # UAV size：要填值或数据，取实例值或占位符
    _v = _get(values, "UAV size")
    if _v in (None, ''):
        parts.append("框架和附加网格的大小 = 1")
    else:
        parts.append("框架和附加网格的大小 = " + _one(_v))
    # UAV mesh color：选择量，按文档取值分支
    _v = _get(values, "UAV mesh color")
    if _v is None:
        parts.append("UAV 网格颜色 = [1 0 0]")
    elif _same(_v, "[1 0 0]"):
        parts.append("UAV 网格颜色 = [1 0 0]")
    elif _same(_v, "RGB triplet"):
        parts.append("UAV 网格颜色 = RGB triplet")
    else:
        parts.append("UAV 网格颜色 = " + _one(_v))
    # UAV mesh and trajectory alpha：要填值或数据，取实例值或占位符
    _v = _get(values, "UAV mesh and trajectory alpha")
    if _v in (None, ''):
        parts.append("UAV 网格和轨迹的透明度 = 1")
    else:
        parts.append("UAV 网格和轨迹的透明度 = " + _one(_v))
    # Inertial frame z-axis direction：选择量，按文档取值分支
    _v = _get(values, "Inertial frame z-axis direction")
    if _v is None:
        parts.append("惯性坐标系 z 轴正方向 = Down")
    elif _same(_v, "Down"):
        parts.append("惯性坐标系 z 轴正方向 = Down")
    elif _same(_v, "Up"):
        parts.append("惯性坐标系 z 轴正方向 = Up")
    else:
        parts.append("惯性坐标系 z 轴正方向 = " + _one(_v))
    # Rotation format：选择量，按文档取值分支
    _v = _get(values, "Rotation format")
    if _v is None:
        parts.append("旋转输入的格式 = Quaternion")
    elif _same(_v, "Quaternion"):
        parts.append("旋转输入的格式 = Quaternion")
    elif _same(_v, "Euler ZYX"):
        parts.append("旋转输入的格式 = Euler ZYX")
    else:
        parts.append("旋转输入的格式 = " + _one(_v))
    # Draw marker：开关量，if/else 分支
    _v = _get(values, "Draw marker")
    if _v is None:
        parts.append("启用标记 = 关")
    elif _on(_v):
        parts.append("启用标记 = 开")
    else:
        parts.append("启用标记 = 关")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("输出之间的间隔 = –1")
    else:
        parts.append("输出之间的间隔 = " + _one(_v))

