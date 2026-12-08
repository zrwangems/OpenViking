# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Automated Driving Toolbox/Driving Scenario and Sensor Modeling/Ultrasonic_Detection_Generator.md
"""块描述：ultrasonicDetectionGenerator（Automated Driving Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ultrasonicDetectionGenerator"
TITLE = "Ultrasonic Detection Generator"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Driving Scenario and Sensor Modeling/Ultrasonic_Detection_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从驾驶场景或 RoadRunner Scenario 生成超声波传感器检测"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Ultrasonic Detection Generator 模块根据安装在自车上的超声波传感器生成目标的检测结果。使用此模块可从包含参与者和轨迹的驾驶场景生成传感器数据，这些数据可从 Scenario Reader 模块读取。 每隔传感器更新间隔，该模块输出从传感器到检测目标最近点的距离。此模块还提供参数，用于指定场景中对象的尺寸和属性。为了使用 Bird's-Eye Scope 应用可视化超声波检测，此模块还输出检测对象上最近点的三维坐标。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Actors", "input", "场景参与者位姿 Simulink bus containing MATLAB ® structure"),
    ("Detections", "output", "目标检测 Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Unique identifier of sensor", "Unique identifier of sensor", "唯一传感器标识符", "value", "0"),
    ("Translation [ X, Y, Z ] relative to ego origin (m)", "Translation [ X, Y, Z ] relative to ego origin (m)", "传感器在自车上的位置", "value", "(m) [3.4, 0, 0.2]"),
    ("Rotation [Yaw, Pitch, Roll] relative to ego's frame (deg)", "Rotation [Yaw, Pitch, Roll] relative to ego's frame (deg)", "雷达安装旋转角度", "value", "[0 0 0]"),
    ("Field of view [horizontalFOV, verticalFOV] (deg)", "Field of view [horizontalFOV, verticalFOV] (deg)", "超声波传感器的角度视场", "value", "[70 35]"),
    ("Detection ranges [minDetOnlyRange, minDistRange, maxDistRange] (m)", "Detection ranges [minDetOnlyRange, minDistRange, maxDistRange] (m)", "超声波传感器的检测范围向量", "value", "(m) [0.03 0.15 5.5]"),
    ("Update rate (Hz)", "Update rate (Hz)", "传感器更新率", "value", "10"),
    ("Source of output bus name", "Source of output bus name", "输出总线名称的来源", "choice", "Auto"),
    ("Specify an output bus name", "Specify an output bus name", "输出总线名称", "choice", "BusDrivingRadarDataGenerator"),
    ("Target profiles definition", "Target profiles definition", "指定目标配置文件的方法", "value", "Parameters"),
    ("MATLAB expression for target profiles", "MATLAB expression for target profiles", "用于目标配置文件的 MATLAB 表达式", "value", None),
    ("Unique identifier for actors", "Unique identifier for actors", "场景定义的目标物标识符", "value", "[]"),
    ("User-defined integer to classify actors", "User-defined integer to classify actors", "用户定义的分类标识符", "value", "0"),
    ("Length of actors' cuboids (m)", "Length of actors' cuboids (m)", "目标物长方体的长度", "value", "4.7"),
    ("Width of actors' cuboids (m)", "Width of actors' cuboids (m)", "目标物长方体的宽度", "value", "1.8"),
    ("Height of actors' cuboids (m)", "Height of actors' cuboids (m)", "目标物长方体的高度", "value", "1.4"),
    ("Rotational center of actors from bottom center (m)", "Rotational center of actors from bottom center (m)", "目标物的旋转中心", "value", "（[-1.35, 0, 0]）"),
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
    # Unique identifier of sensor：要填值或数据，取实例值或占位符
    _v = _get(values, "Unique identifier of sensor")
    if _v in (None, ''):
        parts.append("唯一传感器标识符 = 0")
    else:
        parts.append("唯一传感器标识符 = " + _one(_v))
    # Translation [ X, Y, Z ] relative to ego origin (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Translation [ X, Y, Z ] relative to ego origin (m)")
    if _v in (None, ''):
        parts.append("传感器在自车上的位置 = (m) [3.4, 0, 0.2]")
    else:
        parts.append("传感器在自车上的位置 = " + _one(_v))
    # Rotation [Yaw, Pitch, Roll] relative to ego's frame (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotation [Yaw, Pitch, Roll] relative to ego's frame (deg)")
    if _v in (None, ''):
        parts.append("雷达安装旋转角度 = [0 0 0]")
    else:
        parts.append("雷达安装旋转角度 = " + _one(_v))
    # Field of view [horizontalFOV, verticalFOV] (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Field of view [horizontalFOV, verticalFOV] (deg)")
    if _v in (None, ''):
        parts.append("超声波传感器的角度视场 = [70 35]")
    else:
        parts.append("超声波传感器的角度视场 = " + _one(_v))
    # Detection ranges [minDetOnlyRange, minDistRange, maxDistRange] (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Detection ranges [minDetOnlyRange, minDistRange, maxDistRange] (m)")
    if _v in (None, ''):
        parts.append("超声波传感器的检测范围向量 = (m) [0.03 0.15 5.5]")
    else:
        parts.append("超声波传感器的检测范围向量 = " + _one(_v))
    # Update rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Update rate (Hz)")
    if _v in (None, ''):
        parts.append("传感器更新率 = 10")
    else:
        parts.append("传感器更新率 = " + _one(_v))
    # Source of output bus name：选择量，按文档取值分支
    _v = _get(values, "Source of output bus name")
    if _v is None:
        parts.append("输出总线名称的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("输出总线名称的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("输出总线名称的来源 = Property")
    else:
        parts.append("输出总线名称的来源 = " + _one(_v))
    # Specify an output bus name：选择量，按文档取值分支
    _v = _get(values, "Specify an output bus name")
    if _v is None:
        parts.append("输出总线名称 = BusDrivingRadarDataGenerator")
    elif _same(_v, "BusDrivingRadarDataGenerator"):
        parts.append("输出总线名称 = BusDrivingRadarDataGenerator")
    elif _same(_v, "valid bus name"):
        parts.append("输出总线名称 = valid bus name")
    else:
        parts.append("输出总线名称 = " + _one(_v))
    # Target profiles definition：要填值或数据，取实例值或占位符
    _v = _get(values, "Target profiles definition")
    if _v in (None, ''):
        parts.append("指定目标配置文件的方法 = Parameters")
    else:
        parts.append("指定目标配置文件的方法 = " + _one(_v))
    # MATLAB expression for target profiles：要填值或数据，取实例值或占位符
    _v = _get(values, "MATLAB expression for target profiles")
    if _v not in (None, ''):
        parts.append("用于目标配置文件的 MATLAB 表达式 = " + _one(_v))
    # Unique identifier for actors：要填值或数据，取实例值或占位符
    _v = _get(values, "Unique identifier for actors")
    if _v in (None, ''):
        parts.append("场景定义的目标物标识符 = []")
    else:
        parts.append("场景定义的目标物标识符 = " + _one(_v))
    # User-defined integer to classify actors：要填值或数据，取实例值或占位符
    _v = _get(values, "User-defined integer to classify actors")
    if _v in (None, ''):
        parts.append("用户定义的分类标识符 = 0")
    else:
        parts.append("用户定义的分类标识符 = " + _one(_v))
    # Length of actors' cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Length of actors' cuboids (m)")
    if _v in (None, ''):
        parts.append("目标物长方体的长度 = 4.7")
    else:
        parts.append("目标物长方体的长度 = " + _one(_v))
    # Width of actors' cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Width of actors' cuboids (m)")
    if _v in (None, ''):
        parts.append("目标物长方体的宽度 = 1.8")
    else:
        parts.append("目标物长方体的宽度 = " + _one(_v))
    # Height of actors' cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Height of actors' cuboids (m)")
    if _v in (None, ''):
        parts.append("目标物长方体的高度 = 1.4")
    else:
        parts.append("目标物长方体的高度 = " + _one(_v))
    # Rotational center of actors from bottom center (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotational center of actors from bottom center (m)")
    if _v in (None, ''):
        parts.append("目标物的旋转中心 = （[-1.35, 0, 0]）")
    else:
        parts.append("目标物的旋转中心 = " + _one(_v))

