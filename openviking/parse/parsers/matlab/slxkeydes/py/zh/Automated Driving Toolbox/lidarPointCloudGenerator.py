# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Automated Driving Toolbox/Driving Scenario and Sensor Modeling/Lidar_Point_Cloud_Generator.md
"""块描述：lidarPointCloudGenerator（Automated Driving Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "lidarPointCloudGenerator"
TITLE = "Lidar Point Cloud Generator"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Driving Scenario and Sensor Modeling/Lidar_Point_Cloud_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "为驾驶场景或 RoadRunner Scenario 生成激光雷达点云数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Lidar Point Cloud Generator 模块根据安装在自车上的激光雷达传感器所采集的激光雷达测量数据生成点云。 该模块根据驾驶场景中仿真的道路和参与者位姿推导点云，并以等于传感器更新间隔的间隔生成点云。默认情况下，检测结果参考自车坐标系。该模块可使用统计模型在指定距离精度下仿真添加的噪声。该模块还提供参数，用于从生成的点云中排除自车和道路。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Actors", "input", "场景参与者位姿 Simulink bus containing MATLAB ® structure"),
    ("Ego Vehicle", "input", "自车位姿 Simulink bus containing MATLAB structure"),
    ("Point Cloud", "output", "点云数据 m -by- n -by-3 array of positive real-valued [ x, y, z ] points"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Unique identifier of sensor", "Unique identifier of sensor", "唯一传感器标识符", "value", "1"),
    ("Required interval between sensor updates (s)", "Required interval between sensor updates (s)", "传感器更新之间的必需时间间隔", "value", "0.1"),
    ("Sensor's (x,y) position (m)", "Sensor's (x,y) position (m)", "激光雷达传感器中心的位置", "value", "[1.5 0]"),
    ("Sensor's height (m)", "Sensor's height (m)", "激光雷达传感器的高度", "value", "1.6"),
    ("Yaw angle of sensor mounted on ego vehicle (deg)", "Yaw angle of sensor mounted on ego vehicle (deg)", "激光雷达传感器的偏航角", "value", "0"),
    ("Pitch angle of sensor mounted on ego vehicle (deg)", "Pitch angle of sensor mounted on ego vehicle (deg)", "激光雷达传感器的俯仰角", "value", "0"),
    ("Roll angle of sensor mounted on ego vehicle (deg)", "Roll angle of sensor mounted on ego vehicle (deg)", "激光雷达传感器的横滚角", "value", "0"),
    ("Coordinate system used to report point cloud", "Coordinate system used to report point cloud", "报告的检测的坐标系 Ego", "choice", "Cartesian"),
    ("Include ego vehicle in generated point cloud", "Include ego vehicle in generated point cloud", "在点云中包含自车", "toggle", "on"),
    ("ActorID of ego vehicle", "ActorID of ego vehicle", "自车的", "value", "1"),
    ("Include roads in generated point cloud", "Include roads in generated point cloud", "在点云中包含道路", "toggle", "on"),
    ("Source of actor profiles", "Source of actor profiles", "参与者配置文件的来源 From Scenario", "choice", "Reader block"),
    ("MATLAB or model workspace variable name", "MATLAB or model workspace variable name", "参与者配置文件的变量名称", "choice", "actor_profiles"),
    ("Maximum detection range (m)", "Maximum detection range (m)", "最大检测范围", "value", "120"),
    ("Range accuracy (m)", "Range accuracy (m)", "距离测量的精度", "value", "0.002"),
    ("Azimuthal resolution of lidar (deg)", "Azimuthal resolution of lidar (deg)", "激光雷达传感器的方位角分辨率", "value", "0.16"),
    ("Elevation resolution of lidar (deg)", "Elevation resolution of lidar (deg)", "激光雷达传感器的仰角分辨率", "value", "1.25"),
    ("Azimuthal limits of lidar (deg)", "Azimuthal limits of lidar (deg)", "激光雷达传感器的方位角限制", "value", "[-180 180]"),
    ("Elevation limits of lidar (deg)", "Elevation limits of lidar (deg)", "激光雷达传感器的仰角限制", "value", "[-20 20]"),
    ("Add noise to measurements", "Add noise to measurements", "向测量添加噪声", "toggle", "on"),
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
        parts.append("唯一传感器标识符 = 1")
    else:
        parts.append("唯一传感器标识符 = " + _one(_v))
    # Required interval between sensor updates (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Required interval between sensor updates (s)")
    if _v in (None, ''):
        parts.append("传感器更新之间的必需时间间隔 = 0.1")
    else:
        parts.append("传感器更新之间的必需时间间隔 = " + _one(_v))
    # Sensor's (x,y) position (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor's (x,y) position (m)")
    if _v in (None, ''):
        parts.append("激光雷达传感器中心的位置 = [1.5 0]")
    else:
        parts.append("激光雷达传感器中心的位置 = " + _one(_v))
    # Sensor's height (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor's height (m)")
    if _v in (None, ''):
        parts.append("激光雷达传感器的高度 = 1.6")
    else:
        parts.append("激光雷达传感器的高度 = " + _one(_v))
    # Yaw angle of sensor mounted on ego vehicle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw angle of sensor mounted on ego vehicle (deg)")
    if _v in (None, ''):
        parts.append("激光雷达传感器的偏航角 = 0")
    else:
        parts.append("激光雷达传感器的偏航角 = " + _one(_v))
    # Pitch angle of sensor mounted on ego vehicle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch angle of sensor mounted on ego vehicle (deg)")
    if _v in (None, ''):
        parts.append("激光雷达传感器的俯仰角 = 0")
    else:
        parts.append("激光雷达传感器的俯仰角 = " + _one(_v))
    # Roll angle of sensor mounted on ego vehicle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Roll angle of sensor mounted on ego vehicle (deg)")
    if _v in (None, ''):
        parts.append("激光雷达传感器的横滚角 = 0")
    else:
        parts.append("激光雷达传感器的横滚角 = " + _one(_v))
    # Coordinate system used to report point cloud：选择量，按文档取值分支
    _v = _get(values, "Coordinate system used to report point cloud")
    if _v is None:
        parts.append("报告的检测的坐标系 Ego = Cartesian")
    elif _same(_v, "Cartesian"):
        parts.append("报告的检测的坐标系 Ego = Cartesian")
    elif _same(_v, "Sensor Cartesian"):
        parts.append("报告的检测的坐标系 Ego = Sensor Cartesian")
    else:
        parts.append("报告的检测的坐标系 Ego = " + _one(_v))
    # Include ego vehicle in generated point cloud：开关量，if/else 分支
    _v = _get(values, "Include ego vehicle in generated point cloud")
    if _v is None:
        parts.append("在点云中包含自车 = 开")
    elif _on(_v):
        parts.append("在点云中包含自车 = 开")
    else:
        parts.append("在点云中包含自车 = 关")
    # ActorID of ego vehicle：要填值或数据，取实例值或占位符
    _v = _get(values, "ActorID of ego vehicle")
    if _v in (None, ''):
        parts.append("自车的 = ActorID 值 1")
    else:
        parts.append("自车的 = " + _one(_v))
    # Include roads in generated point cloud：开关量，if/else 分支
    _v = _get(values, "Include roads in generated point cloud")
    if _v is None:
        parts.append("在点云中包含道路 = 开")
    elif _on(_v):
        parts.append("在点云中包含道路 = 开")
    else:
        parts.append("在点云中包含道路 = 关")
    # Source of actor profiles：选择量，按文档取值分支
    _v = _get(values, "Source of actor profiles")
    if _v is None:
        parts.append("参与者配置文件的来源 From Scenario = Reader block")
    elif _same(_v, "Reader block"):
        parts.append("参与者配置文件的来源 From Scenario = Reader block")
    elif _same(_v, "From workspace"):
        parts.append("参与者配置文件的来源 From Scenario = From workspace")
    else:
        parts.append("参与者配置文件的来源 From Scenario = " + _one(_v))
    # MATLAB or model workspace variable name：选择量，按文档取值分支
    _v = _get(values, "MATLAB or model workspace variable name")
    if _v is None:
        parts.append("参与者配置文件的变量名称 = actor_profiles")
    elif _same(_v, "actor_profiles"):
        parts.append("参与者配置文件的变量名称 = actor_profiles")
    elif _same(_v, "valid variable name"):
        parts.append("参与者配置文件的变量名称 = valid variable name")
    else:
        parts.append("参与者配置文件的变量名称 = " + _one(_v))
    # Maximum detection range (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum detection range (m)")
    if _v in (None, ''):
        parts.append("最大检测范围 = 120")
    else:
        parts.append("最大检测范围 = " + _one(_v))
    # Range accuracy (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range accuracy (m)")
    if _v in (None, ''):
        parts.append("距离测量的精度 = 0.002")
    else:
        parts.append("距离测量的精度 = " + _one(_v))
    # Azimuthal resolution of lidar (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuthal resolution of lidar (deg)")
    if _v in (None, ''):
        parts.append("激光雷达传感器的方位角分辨率 = 0.16")
    else:
        parts.append("激光雷达传感器的方位角分辨率 = " + _one(_v))
    # Elevation resolution of lidar (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation resolution of lidar (deg)")
    if _v in (None, ''):
        parts.append("激光雷达传感器的仰角分辨率 = 1.25")
    else:
        parts.append("激光雷达传感器的仰角分辨率 = " + _one(_v))
    # Azimuthal limits of lidar (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuthal limits of lidar (deg)")
    if _v in (None, ''):
        parts.append("激光雷达传感器的方位角限制 = [-180 180]")
    else:
        parts.append("激光雷达传感器的方位角限制 = " + _one(_v))
    # Elevation limits of lidar (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation limits of lidar (deg)")
    if _v in (None, ''):
        parts.append("激光雷达传感器的仰角限制 = [-20 20]")
    else:
        parts.append("激光雷达传感器的仰角限制 = " + _one(_v))
    # Add noise to measurements：开关量，if/else 分支
    _v = _get(values, "Add noise to measurements")
    if _v is None:
        parts.append("向测量添加噪声 = 开")
    elif _on(_v):
        parts.append("向测量添加噪声 = 开")
    else:
        parts.append("向测量添加噪声 = 关")

