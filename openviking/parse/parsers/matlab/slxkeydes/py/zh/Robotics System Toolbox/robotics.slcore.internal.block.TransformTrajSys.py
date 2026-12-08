# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Robotics System Toolbox/Utilities/Transform_Trajectory.md
"""块描述：robotics.slcore.internal.block.TransformTrajSys（Robotics System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "robotics.slcore.internal.block.TransformTrajSys"
TITLE = "Transform Trajectory"
TOOLBOX = "Robotics System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Robotics System Toolbox/Utilities/Transform_Trajectory.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在两个齐次变换之间生成轨迹"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Transform Trajectory 模块在两个齐次变换矩阵之间生成插值轨迹。该模块在 Time 输入给定的时间点输出变换，Time 输入可以是标量或向量。 轨迹使用四元数球面线性插值（SLERP）计算旋转，并使用线性插值计算平移。此方法可找到变换的位置和旋转之间的最短路径。选中 Use custom time scaling 复选框以使用自定义时间缩放计算轨迹。默认情况下，该模块使用线性时间缩放。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Time", "input", "沿轨迹的时间点 scalar | vector"),
    ("T0", "input", "初始变换矩阵 4-by-4 homogeneous transformation"),
    ("TF", "input", "最终变换矩阵 4-by-4 homogeneous transformation"),
    ("TimeInterval", "input", "轨迹的起始和结束时间 two-element vector"),
    ("TSTime", "input", "时间缩放时间点 scalar | p -element vector"),
    ("TimeScaling", "input", "时间缩放向量及其前两阶导数 three-element vector | 3-by- p matrix"),
    ("tform", "output", "齐次变换矩阵 4-by-4-by- m homogenous matrix array"),
    ("vel", "output", "变换速度 6-by- m matrix"),
    ("alpha", "output", "变换加速度 6-by- m matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Waypoint source", "Waypoint source", "路点来源", "choice", "Internal"),
    ("Initial transform", "Initial transform", "初始变换矩阵", "choice", "trvec2tform([1 10 -1])"),
    ("Final transform", "Final transform", "最终变换矩阵", "choice", "eul2tform([0 pi pi/2])"),
    ("Time interval", "Time interval", "轨迹的起始和结束时间", "value", "[2 3]"),
    ("Use custom time scaling", "Use custom time scaling", "启用自定义时间缩放", "toggle", "off"),
    ("Parameter source", "Parameter source", "路点来源", "choice", "Internal"),
    ("Time scaling time", "Time scaling time", "时间缩放时间点", "value", "2:0.1:3"),
    ("Time scaling values", "Time scaling values", "时间缩放向量及其前两阶导数", "value", "[0:0.1:1; ones(1,11); zeros(1,11)]"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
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
    # Waypoint source：选择量，按文档取值分支
    _v = _get(values, "Waypoint source")
    if _v is None:
        parts.append("路点来源 = Internal")
    elif _same(_v, "Internal"):
        parts.append("路点来源 = Internal")
    elif _same(_v, "External"):
        parts.append("路点来源 = External")
    else:
        parts.append("路点来源 = " + _one(_v))
    # Initial transform：选择量，按文档取值分支
    _v = _get(values, "Initial transform")
    if _v is None:
        parts.append("初始变换矩阵 = trvec2tform([1 10 -1])")
    elif _same(_v, "trvec2tform([1 10 -1])"):
        parts.append("初始变换矩阵 = trvec2tform([1 10 -1])")
    elif _same(_v, "4-by-4 homogeneous transformation"):
        parts.append("初始变换矩阵 = 4-by-4 homogeneous transformation")
    else:
        parts.append("初始变换矩阵 = " + _one(_v))
    # Final transform：选择量，按文档取值分支
    _v = _get(values, "Final transform")
    if _v is None:
        parts.append("最终变换矩阵 = eul2tform([0 pi pi/2])")
    elif _same(_v, "eul2tform([0 pi pi/2])"):
        parts.append("最终变换矩阵 = eul2tform([0 pi pi/2])")
    elif _same(_v, "4-by-4 homogeneous transformation"):
        parts.append("最终变换矩阵 = 4-by-4 homogeneous transformation")
    else:
        parts.append("最终变换矩阵 = " + _one(_v))
    # Time interval：要填值或数据，取实例值或占位符
    _v = _get(values, "Time interval")
    if _v in (None, ''):
        parts.append("轨迹的起始和结束时间 = [2 3]")
    else:
        parts.append("轨迹的起始和结束时间 = " + _one(_v))
    # Use custom time scaling：开关量，if/else 分支
    _v = _get(values, "Use custom time scaling")
    if _v is None:
        parts.append("启用自定义时间缩放 = 关")
    elif _on(_v):
        parts.append("启用自定义时间缩放 = 开")
    else:
        parts.append("启用自定义时间缩放 = 关")
    # Parameter source：选择量，按文档取值分支
    _v = _get(values, "Parameter source")
    if _v is None:
        parts.append("路点来源 = Internal")
    elif _same(_v, "Internal"):
        parts.append("路点来源 = Internal")
    elif _same(_v, "External"):
        parts.append("路点来源 = External")
    else:
        parts.append("路点来源 = " + _one(_v))
    # Time scaling time：要填值或数据，取实例值或占位符
    _v = _get(values, "Time scaling time")
    if _v in (None, ''):
        parts.append("时间缩放时间点 = 2:0.1:3")
    else:
        parts.append("时间缩放时间点 = " + _one(_v))
    # Time scaling values：要填值或数据，取实例值或占位符
    _v = _get(values, "Time scaling values")
    if _v in (None, ''):
        parts.append("时间缩放向量及其前两阶导数 = [0:0.1:1; ones(1,11); zeros(1,11)]")
    else:
        parts.append("时间缩放向量及其前两阶导数 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真类型 = Code generation")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))

