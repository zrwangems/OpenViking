# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Automated Driving Toolbox/Driving Scenario and Sensor Modeling/Radar_Detection_Generator.md
"""块描述：radarDetectionGenerator（Automated Driving Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "radarDetectionGenerator"
TITLE = "Radar Detection Generator"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Driving Scenario and Sensor Modeling/Radar_Detection_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "根据雷达测量创建检测对象"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Radar Detection Generator 模块根据安装于自车上的雷达传感器所采集的雷达测量生成检测。检测由仿真的参与者位姿导出，并以等于传感器更新间隔的间隔生成。默认情况下，检测以自车坐标系为参考。该生成器可以仿真添加了随机噪声的真实检测，还可以生成虚警检测。统计模型生成测量噪声、真实检测和假阳性。统计模型生成的随机数由 Measurements 选项卡上的随机数生成器设置控制。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Actors", "input", "场景参与者位姿 Simulink bus containing MATLAB ® structure"),
    ("Detections", "output", "检测 Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Unique identifier of sensor", "Unique identifier of sensor", "唯一传感器标识符", "value", "1"),
    ("Required interval between sensor updates (s)", "Required interval between sensor updates (s)", "所需时间间隔", "value", "0.1"),
    ("Sensor's (x,y) position (m)", "Sensor's (x,y) position (m)", "雷达传感器中心的位置", "value", "[3.4 0]"),
    ("Sensor's height (m)", "Sensor's height (m)", "雷达传感器离地平面的高度", "value", "0.2"),
    ("Yaw angle of sensor mounted on ego vehicle (deg)", "Yaw angle of sensor mounted on ego vehicle (deg)", "传感器的偏航角", "value", "0"),
    ("Pitch angle of sensor mounted on ego vehicle (deg)", "Pitch angle of sensor mounted on ego vehicle (deg)", "传感器的俯仰角", "value", "0"),
    ("Roll angle of sensor mounted on ego vehicle (deg)", "Roll angle of sensor mounted on ego vehicle (deg)", "传感器的横滚角", "value", "0"),
    ("Source of output bus name", "Source of output bus name", "输出总线名称的来源", "choice", "Auto"),
    ("Specify an output bus name", "Specify an output bus name", "输出总线名称 no default", "value", None),
    ("Maximum number of reported detections", "Maximum number of reported detections", "报告的最大检测数", "value", "50"),
    ("Coordinate system used to report detections", "Coordinate system used to report detections", "报告的检测的坐标系 Ego", "choice", "Cartesian"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
    ("Azimuthal resolution of radar (deg)", "Azimuthal resolution of radar (deg)", "雷达方位角分辨率", "value", "4.0"),
    ("Elevation resolution of radar (deg)", "Elevation resolution of radar (deg)", "雷达仰角分辨率", "value", "10.0"),
    ("Range resolution of radar (m)", "Range resolution of radar (m)", "雷达距离分辨率", "value", "2.5"),
    ("Range rate resolution of radar (m/s)", "Range rate resolution of radar (m/s)", "雷达的距离变化率分辨率", "value", "0.5"),
    ("Fractional azimuthal bias component of radar", "Fractional azimuthal bias component of radar", "方位角偏差比例", "value", "0.1"),
    ("Fractional elevation bias component of radar", "Fractional elevation bias component of radar", "仰角偏差比例", "value", "0.1"),
    ("Fractional range bias component of radar", "Fractional range bias component of radar", "距离偏差比例", "value", "0.05"),
    ("Fractional range rate bias component of radar", "Fractional range rate bias component of radar", "雷达的距离变化率偏差比例", "value", "0.05"),
    ("Total angular field of view for radar (deg)", "Total angular field of view for radar (deg)", "雷达传感器的视场", "value", "[20 5]"),
    ("Maximum detection range (m)", "Maximum detection range (m)", "最大检测范围", "value", "150"),
    ("Minimum and maximum range rates that can be reported", "Minimum and maximum range rates that can be reported", "最小和最大检测距离变化率", "value", "[-100 100]"),
    ("Detection probability", "Detection probability", "检测目标的概率", "value", "0.9"),
    ("Rate at which false alarms are reported", "Rate at which false alarms are reported", "虚警率", "value", "1e-6"),
    ("Range where detection probability is achieved (m):", "Range where detection probability is achieved (m):", "给定检测概率下的参考距离", "value", "100"),
    ("Radar cross section at which detection probability is achieved (dBsm)", "Radar cross section at which detection probability is achieved (dBsm)", "给定检测概率下的参考雷达截面积", "value", "0.0"),
    ("Enable elevation angle measurements", "Enable elevation angle measurements", "启用雷达测量仰角", "toggle", "off"),
    ("Enable range rate measurements", "Enable range rate measurements", "启用雷达测量距离变化率", "toggle", "on"),
    ("Add noise to measurements", "Add noise to measurements", "启用向雷达传感器测量添加噪声", "toggle", "on"),
    ("Enable false detections", "Enable false detections", "启用创建雷达虚警检测", "toggle", "on"),
    ("Enable occlusion", "Enable occlusion", "启用视线遮挡", "toggle", "on"),
    ("Select method to specify initial seed", "Select method to specify initial seed", "指定随机数生成器种子的方法", "choice", "Repeatable"),
    ("Initial seed", "Initial seed", "随机数生成器种子", "value", "0"),
    ("Select method to specify actor profiles", "Select method to specify actor profiles", "指定参与者配置文件的方法 From Scenario", "value", "Reader block"),
    ("MATLAB expression for actor profiles", "MATLAB expression for actor profiles", "MATLAB expression for actor profiles", "value", "struct('ClassID',0,'Length',4.7,'Width',1.8,'Height',1.4,'OriginOffset',[-1.35,0,0])"),
    ("Unique identifier for actors", "Unique identifier for actors", "场景定义的目标物标识符", "value", "[]"),
    ("User-defined integer to classify actors", "User-defined integer to classify actors", "用户定义的分类标识符", "value", "0"),
    ("Length of actors cuboids (m)", "Length of actors cuboids (m)", "长方体长度", "value", "4.7"),
    ("Width of actors cuboids (m)", "Width of actors cuboids (m)", "长方体宽度", "value", "4.7"),
    ("Height of actors cuboids (m)", "Height of actors cuboids (m)", "长方体高度", "value", "4.7"),
    ("Rotational center of actors from bottom center (m)", "Rotational center of actors from bottom center (m)", "actor 的旋转中心 （", "value", "[ -1.35, 0, 0 ] ）"),
    ("Radar cross section pattern (dBsm)", "Radar cross section pattern (dBsm)", "雷达截面积", "value", "（[10,10;10,10]）"),
    ("Azimuth angles defining RCSPattern (deg)", "Azimuth angles defining RCSPattern (deg)", "雷达截面积方向图的方位角", "value", "（[-180 180]）"),
    ("Elevation angles defining RCSPattern (deg)", "Elevation angles defining RCSPattern (deg)", "雷达截面积方向图的仰角", "value", "（[-90 90]）"),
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
        parts.append("所需时间间隔 = 0.1")
    else:
        parts.append("所需时间间隔 = " + _one(_v))
    # Sensor's (x,y) position (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor's (x,y) position (m)")
    if _v in (None, ''):
        parts.append("雷达传感器中心的位置 = [3.4 0]")
    else:
        parts.append("雷达传感器中心的位置 = " + _one(_v))
    # Sensor's height (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor's height (m)")
    if _v in (None, ''):
        parts.append("雷达传感器离地平面的高度 = 0.2")
    else:
        parts.append("雷达传感器离地平面的高度 = " + _one(_v))
    # Yaw angle of sensor mounted on ego vehicle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw angle of sensor mounted on ego vehicle (deg)")
    if _v in (None, ''):
        parts.append("传感器的偏航角 = 0")
    else:
        parts.append("传感器的偏航角 = " + _one(_v))
    # Pitch angle of sensor mounted on ego vehicle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pitch angle of sensor mounted on ego vehicle (deg)")
    if _v in (None, ''):
        parts.append("传感器的俯仰角 = 0")
    else:
        parts.append("传感器的俯仰角 = " + _one(_v))
    # Roll angle of sensor mounted on ego vehicle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Roll angle of sensor mounted on ego vehicle (deg)")
    if _v in (None, ''):
        parts.append("传感器的横滚角 = 0")
    else:
        parts.append("传感器的横滚角 = " + _one(_v))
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
    # Specify an output bus name：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify an output bus name")
    if _v not in (None, ''):
        parts.append("输出总线名称 no default = " + _one(_v))
    # Maximum number of reported detections：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of reported detections")
    if _v in (None, ''):
        parts.append("报告的最大检测数 = 50")
    else:
        parts.append("报告的最大检测数 = " + _one(_v))
    # Coordinate system used to report detections：选择量，按文档取值分支
    _v = _get(values, "Coordinate system used to report detections")
    if _v is None:
        parts.append("报告的检测的坐标系 Ego = Cartesian")
    elif _same(_v, "Cartesian"):
        parts.append("报告的检测的坐标系 Ego = Cartesian")
    elif _same(_v, "Sensor Cartesian"):
        parts.append("报告的检测的坐标系 Ego = Sensor Cartesian")
    elif _same(_v, "Sensor Spherical"):
        parts.append("报告的检测的坐标系 Ego = Sensor Spherical")
    else:
        parts.append("报告的检测的坐标系 Ego = " + _one(_v))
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
    # Azimuthal resolution of radar (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuthal resolution of radar (deg)")
    if _v in (None, ''):
        parts.append("雷达方位角分辨率 = 4.0")
    else:
        parts.append("雷达方位角分辨率 = " + _one(_v))
    # Elevation resolution of radar (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation resolution of radar (deg)")
    if _v in (None, ''):
        parts.append("雷达仰角分辨率 = 10.0")
    else:
        parts.append("雷达仰角分辨率 = " + _one(_v))
    # Range resolution of radar (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range resolution of radar (m)")
    if _v in (None, ''):
        parts.append("雷达距离分辨率 = 2.5")
    else:
        parts.append("雷达距离分辨率 = " + _one(_v))
    # Range rate resolution of radar (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Range rate resolution of radar (m/s)")
    if _v in (None, ''):
        parts.append("雷达的距离变化率分辨率 = 0.5")
    else:
        parts.append("雷达的距离变化率分辨率 = " + _one(_v))
    # Fractional azimuthal bias component of radar：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional azimuthal bias component of radar")
    if _v in (None, ''):
        parts.append("方位角偏差比例 = 0.1")
    else:
        parts.append("方位角偏差比例 = " + _one(_v))
    # Fractional elevation bias component of radar：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional elevation bias component of radar")
    if _v in (None, ''):
        parts.append("仰角偏差比例 = 0.1")
    else:
        parts.append("仰角偏差比例 = " + _one(_v))
    # Fractional range bias component of radar：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional range bias component of radar")
    if _v in (None, ''):
        parts.append("距离偏差比例 = 0.05")
    else:
        parts.append("距离偏差比例 = " + _one(_v))
    # Fractional range rate bias component of radar：要填值或数据，取实例值或占位符
    _v = _get(values, "Fractional range rate bias component of radar")
    if _v in (None, ''):
        parts.append("雷达的距离变化率偏差比例 = 0.05")
    else:
        parts.append("雷达的距离变化率偏差比例 = " + _one(_v))
    # Total angular field of view for radar (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Total angular field of view for radar (deg)")
    if _v in (None, ''):
        parts.append("雷达传感器的视场 = [20 5]")
    else:
        parts.append("雷达传感器的视场 = " + _one(_v))
    # Maximum detection range (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum detection range (m)")
    if _v in (None, ''):
        parts.append("最大检测范围 = 150")
    else:
        parts.append("最大检测范围 = " + _one(_v))
    # Minimum and maximum range rates that can be reported：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum and maximum range rates that can be reported")
    if _v in (None, ''):
        parts.append("最小和最大检测距离变化率 = [-100 100]")
    else:
        parts.append("最小和最大检测距离变化率 = " + _one(_v))
    # Detection probability：要填值或数据，取实例值或占位符
    _v = _get(values, "Detection probability")
    if _v in (None, ''):
        parts.append("检测目标的概率 = 0.9")
    else:
        parts.append("检测目标的概率 = " + _one(_v))
    # Rate at which false alarms are reported：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate at which false alarms are reported")
    if _v in (None, ''):
        parts.append("虚警率 = 1e-6")
    else:
        parts.append("虚警率 = " + _one(_v))
    # Range where detection probability is achieved (m):：要填值或数据，取实例值或占位符
    _v = _get(values, "Range where detection probability is achieved (m):")
    if _v in (None, ''):
        parts.append("给定检测概率下的参考距离 = 100")
    else:
        parts.append("给定检测概率下的参考距离 = " + _one(_v))
    # Radar cross section at which detection probability is achieved (dBsm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radar cross section at which detection probability is achieved (dBsm)")
    if _v in (None, ''):
        parts.append("给定检测概率下的参考雷达截面积 = 0.0")
    else:
        parts.append("给定检测概率下的参考雷达截面积 = " + _one(_v))
    # Enable elevation angle measurements：开关量，if/else 分支
    _v = _get(values, "Enable elevation angle measurements")
    if _v is None:
        parts.append("启用雷达测量仰角 = 关")
    elif _on(_v):
        parts.append("启用雷达测量仰角 = 开")
    else:
        parts.append("启用雷达测量仰角 = 关")
    # Enable range rate measurements：开关量，if/else 分支
    _v = _get(values, "Enable range rate measurements")
    if _v is None:
        parts.append("启用雷达测量距离变化率 = 开")
    elif _on(_v):
        parts.append("启用雷达测量距离变化率 = 开")
    else:
        parts.append("启用雷达测量距离变化率 = 关")
    # Add noise to measurements：开关量，if/else 分支
    _v = _get(values, "Add noise to measurements")
    if _v is None:
        parts.append("启用向雷达传感器测量添加噪声 = 开")
    elif _on(_v):
        parts.append("启用向雷达传感器测量添加噪声 = 开")
    else:
        parts.append("启用向雷达传感器测量添加噪声 = 关")
    # Enable false detections：开关量，if/else 分支
    _v = _get(values, "Enable false detections")
    if _v is None:
        parts.append("启用创建雷达虚警检测 = 开")
    elif _on(_v):
        parts.append("启用创建雷达虚警检测 = 开")
    else:
        parts.append("启用创建雷达虚警检测 = 关")
    # Enable occlusion：开关量，if/else 分支
    _v = _get(values, "Enable occlusion")
    if _v is None:
        parts.append("启用视线遮挡 = 开")
    elif _on(_v):
        parts.append("启用视线遮挡 = 开")
    else:
        parts.append("启用视线遮挡 = 关")
    # Select method to specify initial seed：选择量，按文档取值分支
    _v = _get(values, "Select method to specify initial seed")
    if _v is None:
        parts.append("指定随机数生成器种子的方法 = Repeatable")
    elif _same(_v, "Repeatable"):
        parts.append("指定随机数生成器种子的方法 = Repeatable")
    elif _same(_v, "Specify seed"):
        parts.append("指定随机数生成器种子的方法 = Specify seed")
    elif _same(_v, "Not repeatable"):
        parts.append("指定随机数生成器种子的方法 = Not repeatable")
    else:
        parts.append("指定随机数生成器种子的方法 = " + _one(_v))
    # Initial seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial seed")
    if _v in (None, ''):
        parts.append("随机数生成器种子 = 0")
    else:
        parts.append("随机数生成器种子 = " + _one(_v))
    # Select method to specify actor profiles：要填值或数据，取实例值或占位符
    _v = _get(values, "Select method to specify actor profiles")
    if _v in (None, ''):
        parts.append("指定参与者配置文件的方法 From Scenario = Reader block")
    else:
        parts.append("指定参与者配置文件的方法 From Scenario = " + _one(_v))
    # MATLAB expression for actor profiles：要填值或数据，取实例值或占位符
    _v = _get(values, "MATLAB expression for actor profiles")
    if _v in (None, ''):
        parts.append("MATLAB expression for actor profiles = struct('ClassID',0,'Length',4.7,'Width',1.8,'Height',1.4,'OriginOffset',[-1.35,0,0])")
    else:
        parts.append("MATLAB expression for actor profiles = " + _one(_v))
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
    # Length of actors cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Length of actors cuboids (m)")
    if _v in (None, ''):
        parts.append("长方体长度 = 4.7")
    else:
        parts.append("长方体长度 = " + _one(_v))
    # Width of actors cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Width of actors cuboids (m)")
    if _v in (None, ''):
        parts.append("长方体宽度 = 4.7")
    else:
        parts.append("长方体宽度 = " + _one(_v))
    # Height of actors cuboids (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Height of actors cuboids (m)")
    if _v in (None, ''):
        parts.append("长方体高度 = 4.7")
    else:
        parts.append("长方体高度 = " + _one(_v))
    # Rotational center of actors from bottom center (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotational center of actors from bottom center (m)")
    if _v in (None, ''):
        parts.append("actor 的旋转中心 （ = [ -1.35, 0, 0 ] ）")
    else:
        parts.append("actor 的旋转中心 （ = " + _one(_v))
    # Radar cross section pattern (dBsm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radar cross section pattern (dBsm)")
    if _v in (None, ''):
        parts.append("雷达截面积 = （[10,10;10,10]）")
    else:
        parts.append("雷达截面积 = " + _one(_v))
    # Azimuth angles defining RCSPattern (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth angles defining RCSPattern (deg)")
    if _v in (None, ''):
        parts.append("雷达截面积方向图的方位角 = （[-180 180]）")
    else:
        parts.append("雷达截面积方向图的方位角 = " + _one(_v))
    # Elevation angles defining RCSPattern (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation angles defining RCSPattern (deg)")
    if _v in (None, ''):
        parts.append("雷达截面积方向图的仰角 = （[-90 90]）")
    else:
        parts.append("雷达截面积方向图的仰角 = " + _one(_v))

