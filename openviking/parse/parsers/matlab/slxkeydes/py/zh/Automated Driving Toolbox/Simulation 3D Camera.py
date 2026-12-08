# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Automated Driving Toolbox/Simulation 3D/Simulation_3D_Camera.md
"""块描述：Simulation 3D Camera（Automated Driving Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Camera"
TITLE = "Simulation 3D Camera"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Simulation 3D/Simulation_3D_Camera.md",
    "Robotics System Toolbox/Simulation 3D/Simulation_3D_Camera.md",
    "UAV Toolbox/Simulation 3D/Simulation_3D_Camera.md",
    "Simulink 3D Animation/Simulation 3D/Sensors/Simulation_3D_Camera.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "3D 仿真环境中带镜头的相机传感器模型"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Note 使用 Simulation 3D Camera 模块仿真模型需要 Simulink® 3D Animation™。 The Simulation 3D Camera 模块提供与 3D 仿真环境中带镜头相机的接口。此环境使用 Epic Games® 的 Unreal Engine® 进行渲染。该传感器基于理想针孔相机模型，并添加镜头以表示完整的相机模型（包括镜头畸变）。此相机模型支持最高 150 度的视场角且无失真。有关详细信息，请参阅 Algorithms。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Rel Translation", "input", "传感器相对于安装点的相对平移 (m) [0 0 0] | real-valued 1-by-3 vector of form [ X Y Z ]"),
    ("Rel Rotation", "input", "传感器相对于安装点的相对旋转 (deg) [0 0 0] | real-valued 1-by-3 vector of form [ Roll Pitch Yaw ]"),
    ("Image", "output", "3D 输出相机图像 m -by- n -by-3 array of RGB triplet values"),
    ("Depth", "output", "对象深度，范围为 0 m 到 1000 m m -by- n array of object depths"),
    ("Labels", "output", "标签标识符 m -by- n array of label identifiers"),
    ("Translation", "output", "传感器位置 real-valued 1-by-3 vector"),
    ("Rotation", "output", "传感器方向 real-valued 1-by-3 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sensor identifier", "Sensor identifier", "唯一传感器标识符", "value", "1"),
    ("Parent name", "Parent name", "父车辆名称 Scene", "choice", "Origin"),
    ("Mounting location", "Mounting location", "传感器安装位置", "value", "Origin"),
    ("Specify offset", "Specify offset", "指定相对于安装位置的偏移", "toggle", "off"),
    ("Relative translation [X, Y, Z] (m)", "Relative translation [X, Y, Z] (m)", "相对于安装位置的平移偏移量", "value", "[0, 0, 0]"),
    ("Relative rotation [Roll, Pitch, Yaw] (deg)", "Relative rotation [Roll, Pitch, Yaw] (deg)", "相对于安装位置的旋转偏移量", "value", "[0, 0, 0]"),
    ("Sample time", "Sample time", "采样时间", "value", "-1"),
    ("Focal length (pixels)", "Focal length (pixels)", "相机的焦距", "value", "[1109, 1109]"),
    ("Optical center (pixels)", "Optical center (pixels)", "相机光心", "value", "[640, 360]"),
    ("Image size (pixels)", "Image size (pixels)", "相机生成的图像大小", "value", "[720, 1280]"),
    ("Radial distortion coefficients", "Radial distortion coefficients", "径向畸变系数", "value", "[0, 0]"),
    ("Tangential distortion coefficients", "Tangential distortion coefficients", "切向畸变系数", "value", "[0, 0]"),
    ("Axis skew", "Axis skew", "相机轴的斜切角", "value", "0"),
    ("Visualize field of view", "Visualize field of view", "用于可视化相机视野的选项", "toggle", "off"),
    ("Field of view range (m)", "Field of view range (m)", "可视化范围", "value", "61"),
    ("Output depth", "Output depth", "输出深度图", "toggle", "off"),
    ("Output semantic segmentation", "Output semantic segmentation", "输出标签 ID 的语义分割图", "toggle", "off"),
    ("Output location (m) and orientation (rad)", "Output location (m) and orientation (rad)", "输出传感器的位置和方向", "toggle", "off"),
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
    # Sensor identifier：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor identifier")
    if _v in (None, ''):
        parts.append("唯一传感器标识符 = 1")
    else:
        parts.append("唯一传感器标识符 = " + _one(_v))
    # Parent name：选择量，按文档取值分支
    _v = _get(values, "Parent name")
    if _v is None:
        parts.append("父车辆名称 Scene = Origin")
    elif _same(_v, "Origin"):
        parts.append("父车辆名称 Scene = Origin")
    elif _same(_v, "vehicle name"):
        parts.append("父车辆名称 Scene = vehicle name")
    else:
        parts.append("父车辆名称 Scene = " + _one(_v))
    # Mounting location：要填值或数据，取实例值或占位符
    _v = _get(values, "Mounting location")
    if _v in (None, ''):
        parts.append("传感器安装位置 = Origin")
    else:
        parts.append("传感器安装位置 = " + _one(_v))
    # Specify offset：开关量，if/else 分支
    _v = _get(values, "Specify offset")
    if _v is None:
        parts.append("指定相对于安装位置的偏移 = 关")
    elif _on(_v):
        parts.append("指定相对于安装位置的偏移 = 开")
    else:
        parts.append("指定相对于安装位置的偏移 = 关")
    # Relative translation [X, Y, Z] (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative translation [X, Y, Z] (m)")
    if _v in (None, ''):
        parts.append("相对于安装位置的平移偏移量 = [0, 0, 0]")
    else:
        parts.append("相对于安装位置的平移偏移量 = " + _one(_v))
    # Relative rotation [Roll, Pitch, Yaw] (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Relative rotation [Roll, Pitch, Yaw] (deg)")
    if _v in (None, ''):
        parts.append("相对于安装位置的旋转偏移量 = [0, 0, 0]")
    else:
        parts.append("相对于安装位置的旋转偏移量 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样时间 = -1")
    else:
        parts.append("采样时间 = " + _one(_v))
    # Focal length (pixels)：要填值或数据，取实例值或占位符
    _v = _get(values, "Focal length (pixels)")
    if _v in (None, ''):
        parts.append("相机的焦距 = [1109, 1109]")
    else:
        parts.append("相机的焦距 = " + _one(_v))
    # Optical center (pixels)：要填值或数据，取实例值或占位符
    _v = _get(values, "Optical center (pixels)")
    if _v in (None, ''):
        parts.append("相机光心 = [640, 360]")
    else:
        parts.append("相机光心 = " + _one(_v))
    # Image size (pixels)：要填值或数据，取实例值或占位符
    _v = _get(values, "Image size (pixels)")
    if _v in (None, ''):
        parts.append("相机生成的图像大小 = [720, 1280]")
    else:
        parts.append("相机生成的图像大小 = " + _one(_v))
    # Radial distortion coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Radial distortion coefficients")
    if _v in (None, ''):
        parts.append("径向畸变系数 = [0, 0]")
    else:
        parts.append("径向畸变系数 = " + _one(_v))
    # Tangential distortion coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Tangential distortion coefficients")
    if _v in (None, ''):
        parts.append("切向畸变系数 = [0, 0]")
    else:
        parts.append("切向畸变系数 = " + _one(_v))
    # Axis skew：要填值或数据，取实例值或占位符
    _v = _get(values, "Axis skew")
    if _v in (None, ''):
        parts.append("相机轴的斜切角 = 0")
    else:
        parts.append("相机轴的斜切角 = " + _one(_v))
    # Visualize field of view：开关量，if/else 分支
    _v = _get(values, "Visualize field of view")
    if _v is None:
        parts.append("用于可视化相机视野的选项 = 关")
    elif _on(_v):
        parts.append("用于可视化相机视野的选项 = 开")
    else:
        parts.append("用于可视化相机视野的选项 = 关")
    # Field of view range (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Field of view range (m)")
    if _v in (None, ''):
        parts.append("可视化范围 = 61")
    else:
        parts.append("可视化范围 = " + _one(_v))
    # Output depth：开关量，if/else 分支
    _v = _get(values, "Output depth")
    if _v is None:
        parts.append("输出深度图 = 关")
    elif _on(_v):
        parts.append("输出深度图 = 开")
    else:
        parts.append("输出深度图 = 关")
    # Output semantic segmentation：开关量，if/else 分支
    _v = _get(values, "Output semantic segmentation")
    if _v is None:
        parts.append("输出标签 ID 的语义分割图 = 关")
    elif _on(_v):
        parts.append("输出标签 ID 的语义分割图 = 开")
    else:
        parts.append("输出标签 ID 的语义分割图 = 关")
    # Output location (m) and orientation (rad)：开关量，if/else 分支
    _v = _get(values, "Output location (m) and orientation (rad)")
    if _v is None:
        parts.append("输出传感器的位置和方向 = 关")
    elif _on(_v):
        parts.append("输出传感器的位置和方向 = 开")
    else:
        parts.append("输出传感器的位置和方向 = 关")

