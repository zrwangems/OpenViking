# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/UAV Toolbox/UAV Scenario and Sensor Modeling/UAV_Scenario_Lidar.md
"""块描述：UAV Scenario Lidar（UAV Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "UAV Scenario Lidar"
TITLE = "UAV Scenario Lidar"
TOOLBOX = "UAV Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "UAV Toolbox/UAV Scenario and Sensor Modeling/UAV_Scenario_Lidar.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "基于场景中的网格仿真激光雷达测量"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用此模块基于 UAV Scenario 中的网格输出点云数据，以仿真激光雷达测量。要将网格添加到 UAV Scenario，请使用 addMesh 函数将其添加到由 UAV Scenario Configuration 模块包含的 uavScenario 对象。有关添加网格的更多信息，请参阅 UAV Scenario Tutorial。 要使用此模块，请确保模型中包含 UAV Scenario Configuration 模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Pointcloud", "output", "点云数据 N -by- M -by-3 double matrix | N -by-3 double matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sensor name", "Sensor name", "激光雷达传感器名称", "choice", "'UAV/Lidar'"),
    ("Max range", "Max range", "激光雷达的最大距离", "choice", "120"),
    ("Range Accuracy", "Range Accuracy", "激光雷达的距离精度", "choice", "0.002"),
    ("Azimuthal limits", "Azimuthal limits", "激光雷达的方位角限制", "value", "[-180, 180]"),
    ("Azimuthal resolution", "Azimuthal resolution", "方位角分辨率", "choice", "0.16"),
    ("Elevation limits", "Elevation limits", "激光雷达的仰角限制", "value", "[-20, 20]"),
    ("Elevation resolution", "Elevation resolution", "仰角分辨率", "choice", "1.25"),
    ("Add noise to measurement", "Add noise to measurement", "向测量添加噪声", "choice", "'on'"),
    ("Output organized point cloud locations", "Output organized point cloud locations", "输出点云位置", "choice", "'on'"),
    ("Sample Time", "Sample Time", "采样时间", "choice", "0.1"),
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
    # Sensor name：选择量，按文档取值分支
    _v = _get(values, "Sensor name")
    if _v is None:
        parts.append("激光雷达传感器名称 = 'UAV/Lidar'")
    elif _same(_v, "'UAV/Lidar'"):
        parts.append("激光雷达传感器名称 = 'UAV/Lidar'")
    elif _same(_v, "string"):
        parts.append("激光雷达传感器名称 = string")
    else:
        parts.append("激光雷达传感器名称 = " + _one(_v))
    # Max range：选择量，按文档取值分支
    _v = _get(values, "Max range")
    if _v is None:
        parts.append("激光雷达的最大距离 = 120")
    elif _same(_v, "120"):
        parts.append("激光雷达的最大距离 = 120")
    elif _same(_v, "double"):
        parts.append("激光雷达的最大距离 = double")
    else:
        parts.append("激光雷达的最大距离 = " + _one(_v))
    # Range Accuracy：选择量，按文档取值分支
    _v = _get(values, "Range Accuracy")
    if _v is None:
        parts.append("激光雷达的距离精度 = 0.002")
    elif _same(_v, "0.002"):
        parts.append("激光雷达的距离精度 = 0.002")
    elif _same(_v, "double"):
        parts.append("激光雷达的距离精度 = double")
    else:
        parts.append("激光雷达的距离精度 = " + _one(_v))
    # Azimuthal limits：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuthal limits")
    if _v in (None, ''):
        parts.append("激光雷达的方位角限制 = [-180, 180]")
    else:
        parts.append("激光雷达的方位角限制 = " + _one(_v))
    # Azimuthal resolution：选择量，按文档取值分支
    _v = _get(values, "Azimuthal resolution")
    if _v is None:
        parts.append("方位角分辨率 = 0.16")
    elif _same(_v, "0.16"):
        parts.append("方位角分辨率 = 0.16")
    elif _same(_v, "double"):
        parts.append("方位角分辨率 = double")
    else:
        parts.append("方位角分辨率 = " + _one(_v))
    # Elevation limits：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation limits")
    if _v in (None, ''):
        parts.append("激光雷达的仰角限制 = [-20, 20]")
    else:
        parts.append("激光雷达的仰角限制 = " + _one(_v))
    # Elevation resolution：选择量，按文档取值分支
    _v = _get(values, "Elevation resolution")
    if _v is None:
        parts.append("仰角分辨率 = 1.25")
    elif _same(_v, "1.25"):
        parts.append("仰角分辨率 = 1.25")
    elif _same(_v, "double"):
        parts.append("仰角分辨率 = double")
    else:
        parts.append("仰角分辨率 = " + _one(_v))
    # Add noise to measurement：选择量，按文档取值分支
    _v = _get(values, "Add noise to measurement")
    if _v is None:
        parts.append("向测量添加噪声 = 'on'")
    elif _same(_v, "'on'"):
        parts.append("向测量添加噪声 = 'on'")
    elif _same(_v, "'off'"):
        parts.append("向测量添加噪声 = 'off'")
    else:
        parts.append("向测量添加噪声 = " + _one(_v))
    # Output organized point cloud locations：选择量，按文档取值分支
    _v = _get(values, "Output organized point cloud locations")
    if _v is None:
        parts.append("输出点云位置 = 'on'")
    elif _same(_v, "'on'"):
        parts.append("输出点云位置 = 'on'")
    elif _same(_v, "'off'"):
        parts.append("输出点云位置 = 'off'")
    else:
        parts.append("输出点云位置 = " + _one(_v))
    # Sample Time：选择量，按文档取值分支
    _v = _get(values, "Sample Time")
    if _v is None:
        parts.append("采样时间 = 0.1")
    elif _same(_v, "0.1"):
        parts.append("采样时间 = 0.1")
    elif _same(_v, "double"):
        parts.append("采样时间 = double")
    else:
        parts.append("采样时间 = " + _one(_v))

