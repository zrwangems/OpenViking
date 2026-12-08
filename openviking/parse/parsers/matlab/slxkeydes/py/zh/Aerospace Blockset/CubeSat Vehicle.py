# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Spacecraft/CubeSat Vehicles/CubeSat_Vehicle_Custom_Pointing.md
"""块描述：CubeSat Vehicle（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CubeSat Vehicle"
TITLE = "CubeSat Vehicle (Custom Pointing)"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Spacecraft/CubeSat Vehicles/CubeSat_Vehicle_Custom_Pointing.md",
    "Aerospace Blockset/Spacecraft/CubeSat Vehicles/CubeSat_Vehicle_Nadir_Pointing.md",
    "Aerospace Blockset/Spacecraft/CubeSat Vehicles/CubeSat_Vehicle_Sun_Tracking.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对主对准向量指向地球中心的 CubeSat 飞行器进行建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "CubeSat Vehicle 模块对 CubeSat 飞行器进行建模，提供高水平的任务规划/快速原型设计选项，以快速建模并传播卫星轨道，一次一颗卫星。（要同时传播多颗卫星，请参阅 Orbit Propagator 模块。）为适应星座规划工作流，您还可以在模型中多次使用这些模块。请为飞行器指定以下信息： 初始轨道状态、姿态控制（指向）模式。 该库包含三个针对这些常用姿态控制模式预配置的 CubeSat Vehicle 模块版本。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("A ECEF (m/s 2 )", "input", "飞行器加速度 vector of size 3"),
    ("1st Alignment Body", "input", "主对准向量 three-element vector"),
    ("1st Constraint ECI", "input", "主约束向量 three-element vector"),
    ("1st Alignment Body", "input", "主对准向量 three-element vector"),
    ("1st Constraint ECI", "input", "主约束向量 three-element vector"),
    ("2nd Alignment Body", "input", "次对准向量 three-element vector"),
    ("2nd Constraint ECI", "input", "次约束向量 three-element vector"),
    ("X ECEF", "output", "CubeSat 位置 three-element vector"),
    ("V ECEF", "output", "速度分量 3-by-1 array"),
    ("q ECI2Body", "output", "四元数旋转 4-by-1 array"),
    ("q ECEF2Body", "output", "四元数数组 4-by-1 array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Start date [Julian date]", "Start date [Julian date]", "仿真的初始开始日期", "choice", "2458488"),
    ("Input method", "Input method", "初始飞行器 Keplerian Orbital", "choice", "Elements"),
    ("Epoch of ECI frame [Julian date]", "Epoch of ECI frame [Julian date]", "ECI 坐标系历元", "choice", "ECI frame 2451545"),
    ("Semi-major axis [m]", "Semi-major axis [m]", "CubeSat 半长轴", "choice", "6878137"),
    ("Eccentricity", "Eccentricity", "轨道偏心率", "choice", "0"),
    ("Inclination [deg]", "Inclination [deg]", "CubeSat 轨道平面的倾角", "choice", "CubeSat orbital plane 0"),
    ("Right ascension of the ascending node [deg]", "Right ascension of the ascending node [deg]", "赤道平面内的角距离", "choice", "0"),
    ("Argument of periapsis [deg]", "Argument of periapsis [deg]", "从", "choice", "CubeSat body ascending node to periapsis 0"),
    ("True anomaly [deg]", "True anomaly [deg]", "近地点与", "choice", "CubeSat 0"),
    ("True longitude [deg] (circular equatorial)", "True longitude [deg] (circular equatorial)", "近地点 x 轴与", "value", None),
    ("Argument of latitude [deg] (circular inclined)", "Argument of latitude [deg] (circular inclined)", "升交点与卫星位置向量之间的角度", "choice", "0"),
    ("Longitude of periapsis [deg] (elliptical equatorial)", "Longitude of periapsis [deg] (elliptical equatorial)", "近地点 x 轴与偏心率向量之间的角度", "choice", "0"),
    ("ECI position vector [m]", "ECI position vector [m]", "笛卡尔位置向量", "value", "[0 0 0]"),
    ("ECI velocity vector [m/s]", "ECI velocity vector [m/s]", "笛卡尔速度向量", "value", "[0 0 0]"),
    ("ECEF position vector [m]", "ECEF position vector [m]", "笛卡尔位置向量", "value", "[0 0 0]"),
    ("ECEF velocity vector [m/s]", "ECEF velocity vector [m/s]", "笛卡尔速度向量", "value", "[0 0 0]"),
    ("Geodetic latitude, longitude, altitude [deg, deg, m]", "Geodetic latitude, longitude, altitude [deg, deg, m]", "大地纬度、经度和高度", "value", "[0 0 0]"),
    ("NED velocity vector [m/s]", "NED velocity vector [m/s]", "本体速度", "value", "[0 0 0]"),
    ("Initial Euler angles (roll, pitch, yaw) [deg]", "Initial Euler angles (roll, pitch, yaw) [deg]", "初始欧拉旋转角", "value", "[0 0 0]"),
    ("Initial body angular rates [deg/s]", "Initial body angular rates [deg/s]", "初始角速率", "value", "[0 0 -0.05168]"),
    ("Pointing mode", "Pointing mode", "CubeSat 飞行器指向模式 Earth", "choice", "(Nadir) Pointing"),
    ("Primary alignment vector (Body wrt B CM )", "Primary alignment vector (Body wrt B CM )", "主对准向量", "choice", "Dialog"),
    ("Secondary alignment vector (Body wrt B CM )", "Secondary alignment vector (Body wrt B CM )", "次对准向量", "choice", "Dialog"),
    ("Constraint coordinate system", "Constraint coordinate system", "约束坐标系 ECI", "choice", "Axes"),
    ("Primary constraint vector (wrt B CM )", "Primary constraint vector (wrt B CM )", "主约束向量", "choice", "Dialog"),
    ("Secondary constraint vector (wrt B CM )", "Secondary constraint vector (wrt B CM )", "次约束向量", "choice", "Dialog"),
    ("Analysis run time source", "Analysis run time source", "任务分析实时脚本的运行时间来源", "choice", "Dialog"),
    ("Run time [sec]", "Run time [sec]", "任务分析实时脚本的运行时间", "value", "6*60*60"),
    ("Ground station geodetic latitude, longitude [deg, deg]", "Ground station geodetic latitude, longitude [deg, deg]", "地面站位置", "value", "[42, -71]"),
    ("Run TOI analysis", "Run TOI analysis", "启用感兴趣时间的任务分析", "toggle", "on"),
    ("Time of interest [Julian date]", "Time of interest [Julian date]", "任务分析实时脚本的感兴趣时间", "value", "[]"),
    ("Camera field-of-view (FOV) half angle (deg)", "Camera field-of-view (FOV) half angle (deg)", "视场半角", "value", "55"),
    ("Live script file name", "Live script file name", "任务分析实时脚本报告的文件名 blank", "choice", "entry"),
    ("Create Live Script Report", "Create Live Script Report", "分析任务并创建实时脚本报告 button", "action", None),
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
    # Start date [Julian date]：选择量，按文档取值分支
    _v = _get(values, "Start date [Julian date]")
    if _v is None:
        parts.append("仿真的初始开始日期 = 2458488")
    elif _same(_v, "2458488"):
        parts.append("仿真的初始开始日期 = 2458488")
    elif _same(_v, "Julian date"):
        parts.append("仿真的初始开始日期 = Julian date")
    else:
        parts.append("仿真的初始开始日期 = " + _one(_v))
    # Input method：选择量，按文档取值分支
    _v = _get(values, "Input method")
    if _v is None:
        parts.append("初始飞行器 Keplerian Orbital = Elements")
    elif _same(_v, "Elements"):
        parts.append("初始飞行器 Keplerian Orbital = Elements")
    elif _same(_v, "ECI Position and Velocity"):
        parts.append("初始飞行器 Keplerian Orbital = ECI Position and Velocity")
    elif _same(_v, "ECEF Position and Velocity"):
        parts.append("初始飞行器 Keplerian Orbital = ECEF Position and Velocity")
    elif _same(_v, "Geodetic LatLonAlt and Velocity in NED"):
        parts.append("初始飞行器 Keplerian Orbital = Geodetic LatLonAlt and Velocity in NED")
    else:
        parts.append("初始飞行器 Keplerian Orbital = " + _one(_v))
    # Epoch of ECI frame [Julian date]：选择量，按文档取值分支
    _v = _get(values, "Epoch of ECI frame [Julian date]")
    if _v is None:
        parts.append("ECI 坐标系历元 = 2451545")
    elif _same(_v, "ECI frame 2451545"):
        parts.append("ECI 坐标系历元 = 2451545")
    elif _same(_v, "Julian date"):
        parts.append("ECI 坐标系历元 = Julian date")
    else:
        parts.append("ECI 坐标系历元 = " + _one(_v))
    # Semi-major axis [m]：选择量，按文档取值分支
    _v = _get(values, "Semi-major axis [m]")
    if _v is None:
        parts.append("CubeSat 半长轴 = 6878137")
    elif _same(_v, "6878137"):
        parts.append("CubeSat 半长轴 = 6878137")
    elif _same(_v, "axis in meters"):
        parts.append("CubeSat 半长轴 = axis in meters")
    else:
        parts.append("CubeSat 半长轴 = " + _one(_v))
    # Eccentricity：选择量，按文档取值分支
    _v = _get(values, "Eccentricity")
    if _v is None:
        parts.append("轨道偏心率 = 0")
    elif _same(_v, "0"):
        parts.append("轨道偏心率 = 0")
    elif _same(_v, "eccentricity greater than or equal to 0"):
        parts.append("轨道偏心率 = eccentricity greater than or equal to 0")
    else:
        parts.append("轨道偏心率 = " + _one(_v))
    # Inclination [deg]：选择量，按文档取值分支
    _v = _get(values, "Inclination [deg]")
    if _v is None:
        parts.append("CubeSat 轨道平面的倾角 = 0")
    elif _same(_v, "CubeSat orbital plane 0"):
        parts.append("CubeSat 轨道平面的倾角 = 0")
    elif _same(_v, "degrees between 0 and 180"):
        parts.append("CubeSat 轨道平面的倾角 = degrees between 0 and 180")
    else:
        parts.append("CubeSat 轨道平面的倾角 = " + _one(_v))
    # Right ascension of the ascending node [deg]：选择量，按文档取值分支
    _v = _get(values, "Right ascension of the ascending node [deg]")
    if _v is None:
        parts.append("赤道平面内的角距离 = 0")
    elif _same(_v, "0"):
        parts.append("赤道平面内的角距离 = 0")
    elif _same(_v, "degrees between 0 and 360"):
        parts.append("赤道平面内的角距离 = degrees between 0 and 360")
    else:
        parts.append("赤道平面内的角距离 = " + _one(_v))
    # Argument of periapsis [deg]：选择量，按文档取值分支
    _v = _get(values, "Argument of periapsis [deg]")
    if _v is None:
        parts.append("从 = CubeSat 本体升交点到近地点的角度 0")
    elif _same(_v, "CubeSat body ascending node to periapsis 0"):
        parts.append("从 = CubeSat 本体升交点到近地点的角度 0")
    elif _same(_v, "degrees between 0 and 360"):
        parts.append("从 = degrees between 0 and 360")
    else:
        parts.append("从 = " + _one(_v))
    # True anomaly [deg]：选择量，按文档取值分支
    _v = _get(values, "True anomaly [deg]")
    if _v is None:
        parts.append("近地点与 = CubeSat 当前位置之间的角度 0")
    elif _same(_v, "CubeSat 0"):
        parts.append("近地点与 = CubeSat 当前位置之间的角度 0")
    elif _same(_v, "degrees between 0 and 360"):
        parts.append("近地点与 = degrees between 0 and 360")
    else:
        parts.append("近地点与 = " + _one(_v))
    # True longitude [deg] (circular equatorial)：要填值或数据，取实例值或占位符
    _v = _get(values, "True longitude [deg] (circular equatorial)")
    if _v not in (None, ''):
        parts.append("近地点 x 轴与 = " + _one(_v))
    # Argument of latitude [deg] (circular inclined)：选择量，按文档取值分支
    _v = _get(values, "Argument of latitude [deg] (circular inclined)")
    if _v is None:
        parts.append("升交点与卫星位置向量之间的角度 = 0")
    elif _same(_v, "0"):
        parts.append("升交点与卫星位置向量之间的角度 = 0")
    elif _same(_v, "degrees between 0 and 360"):
        parts.append("升交点与卫星位置向量之间的角度 = degrees between 0 and 360")
    else:
        parts.append("升交点与卫星位置向量之间的角度 = " + _one(_v))
    # Longitude of periapsis [deg] (elliptical equatorial)：选择量，按文档取值分支
    _v = _get(values, "Longitude of periapsis [deg] (elliptical equatorial)")
    if _v is None:
        parts.append("近地点 x 轴与偏心率向量之间的角度 = 0")
    elif _same(_v, "0"):
        parts.append("近地点 x 轴与偏心率向量之间的角度 = 0")
    elif _same(_v, "degrees between 0 and 360"):
        parts.append("近地点 x 轴与偏心率向量之间的角度 = degrees between 0 and 360")
    else:
        parts.append("近地点 x 轴与偏心率向量之间的角度 = " + _one(_v))
    # ECI position vector [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "ECI position vector [m]")
    if _v in (None, ''):
        parts.append("笛卡尔位置向量 = [0 0 0]")
    else:
        parts.append("笛卡尔位置向量 = " + _one(_v))
    # ECI velocity vector [m/s]：要填值或数据，取实例值或占位符
    _v = _get(values, "ECI velocity vector [m/s]")
    if _v in (None, ''):
        parts.append("笛卡尔速度向量 = [0 0 0]")
    else:
        parts.append("笛卡尔速度向量 = " + _one(_v))
    # ECEF position vector [m]：要填值或数据，取实例值或占位符
    _v = _get(values, "ECEF position vector [m]")
    if _v in (None, ''):
        parts.append("笛卡尔位置向量 = [0 0 0]")
    else:
        parts.append("笛卡尔位置向量 = " + _one(_v))
    # ECEF velocity vector [m/s]：要填值或数据，取实例值或占位符
    _v = _get(values, "ECEF velocity vector [m/s]")
    if _v in (None, ''):
        parts.append("笛卡尔速度向量 = [0 0 0]")
    else:
        parts.append("笛卡尔速度向量 = " + _one(_v))
    # Geodetic latitude, longitude, altitude [deg, deg, m]：要填值或数据，取实例值或占位符
    _v = _get(values, "Geodetic latitude, longitude, altitude [deg, deg, m]")
    if _v in (None, ''):
        parts.append("大地纬度、经度和高度 = [0 0 0]")
    else:
        parts.append("大地纬度、经度和高度 = " + _one(_v))
    # NED velocity vector [m/s]：要填值或数据，取实例值或占位符
    _v = _get(values, "NED velocity vector [m/s]")
    if _v in (None, ''):
        parts.append("本体速度 = [0 0 0]")
    else:
        parts.append("本体速度 = " + _one(_v))
    # Initial Euler angles (roll, pitch, yaw) [deg]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial Euler angles (roll, pitch, yaw) [deg]")
    if _v in (None, ''):
        parts.append("初始欧拉旋转角 = [0 0 0]")
    else:
        parts.append("初始欧拉旋转角 = " + _one(_v))
    # Initial body angular rates [deg/s]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial body angular rates [deg/s]")
    if _v in (None, ''):
        parts.append("初始角速率 = [0 0 -0.05168]")
    else:
        parts.append("初始角速率 = " + _one(_v))
    # Pointing mode：选择量，按文档取值分支
    _v = _get(values, "Pointing mode")
    if _v is None:
        parts.append("CubeSat 飞行器指向模式 Earth = (Nadir) Pointing")
    elif _same(_v, "(Nadir) Pointing"):
        parts.append("CubeSat 飞行器指向模式 Earth = (Nadir) Pointing")
    elif _same(_v, "Sun Tracking"):
        parts.append("CubeSat 飞行器指向模式 Earth = Sun Tracking")
    elif _same(_v, "Custom Pointing"):
        parts.append("CubeSat 飞行器指向模式 Earth = Custom Pointing")
    elif _same(_v, "Standby (Off)"):
        parts.append("CubeSat 飞行器指向模式 Earth = Standby (Off)")
    else:
        parts.append("CubeSat 飞行器指向模式 Earth = " + _one(_v))
    # Primary alignment vector (Body wrt B CM )：选择量，按文档取值分支
    _v = _get(values, "Primary alignment vector (Body wrt B CM )")
    if _v is None:
        parts.append("主对准向量 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("主对准向量 = Dialog")
    elif _same(_v, "Input port"):
        parts.append("主对准向量 = Input port")
    else:
        parts.append("主对准向量 = " + _one(_v))
    # Secondary alignment vector (Body wrt B CM )：选择量，按文档取值分支
    _v = _get(values, "Secondary alignment vector (Body wrt B CM )")
    if _v is None:
        parts.append("次对准向量 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("次对准向量 = Dialog")
    elif _same(_v, "Input port"):
        parts.append("次对准向量 = Input port")
    else:
        parts.append("次对准向量 = " + _one(_v))
    # Constraint coordinate system：选择量，按文档取值分支
    _v = _get(values, "Constraint coordinate system")
    if _v is None:
        parts.append("约束坐标系 ECI = Axes")
    elif _same(_v, "Axes"):
        parts.append("约束坐标系 ECI = Axes")
    elif _same(_v, "ECEF Axes"):
        parts.append("约束坐标系 ECI = ECEF Axes")
    elif _same(_v, "NED Axes"):
        parts.append("约束坐标系 ECI = NED Axes")
    elif _same(_v, "Body-Fixed Axes"):
        parts.append("约束坐标系 ECI = Body-Fixed Axes")
    else:
        parts.append("约束坐标系 ECI = " + _one(_v))
    # Primary constraint vector (wrt B CM )：选择量，按文档取值分支
    _v = _get(values, "Primary constraint vector (wrt B CM )")
    if _v is None:
        parts.append("主约束向量 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("主约束向量 = Dialog")
    elif _same(_v, "Input port"):
        parts.append("主约束向量 = Input port")
    else:
        parts.append("主约束向量 = " + _one(_v))
    # Secondary constraint vector (wrt B CM )：选择量，按文档取值分支
    _v = _get(values, "Secondary constraint vector (wrt B CM )")
    if _v is None:
        parts.append("次约束向量 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("次约束向量 = Dialog")
    elif _same(_v, "Input port"):
        parts.append("次约束向量 = Input port")
    else:
        parts.append("次约束向量 = " + _one(_v))
    # Analysis run time source：选择量，按文档取值分支
    _v = _get(values, "Analysis run time source")
    if _v is None:
        parts.append("任务分析实时脚本的运行时间来源 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("任务分析实时脚本的运行时间来源 = Dialog")
    elif _same(_v, "Model Stop Time"):
        parts.append("任务分析实时脚本的运行时间来源 = Model Stop Time")
    else:
        parts.append("任务分析实时脚本的运行时间来源 = " + _one(_v))
    # Run time [sec]：要填值或数据，取实例值或占位符
    _v = _get(values, "Run time [sec]")
    if _v in (None, ''):
        parts.append("任务分析实时脚本的运行时间 = 6*60*60")
    else:
        parts.append("任务分析实时脚本的运行时间 = " + _one(_v))
    # Ground station geodetic latitude, longitude [deg, deg]：要填值或数据，取实例值或占位符
    _v = _get(values, "Ground station geodetic latitude, longitude [deg, deg]")
    if _v in (None, ''):
        parts.append("地面站位置 = [42, -71]")
    else:
        parts.append("地面站位置 = " + _one(_v))
    # Run TOI analysis：开关量，if/else 分支
    _v = _get(values, "Run TOI analysis")
    if _v is None:
        parts.append("启用感兴趣时间的任务分析 = 开")
    elif _on(_v):
        parts.append("启用感兴趣时间的任务分析 = 开")
    else:
        parts.append("启用感兴趣时间的任务分析 = 关")
    # Time of interest [Julian date]：要填值或数据，取实例值或占位符
    _v = _get(values, "Time of interest [Julian date]")
    if _v in (None, ''):
        parts.append("任务分析实时脚本的感兴趣时间 = []")
    else:
        parts.append("任务分析实时脚本的感兴趣时间 = " + _one(_v))
    # Camera field-of-view (FOV) half angle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Camera field-of-view (FOV) half angle (deg)")
    if _v in (None, ''):
        parts.append("视场半角 = 55")
    else:
        parts.append("视场半角 = " + _one(_v))
    # Live script file name：选择量，按文档取值分支
    _v = _get(values, "Live script file name")
    if _v is None:
        parts.append("任务分析实时脚本报告的文件名 blank = entry")
    elif _same(_v, "entry"):
        parts.append("任务分析实时脚本报告的文件名 blank = entry")
    elif _same(_v, "live script file name"):
        parts.append("任务分析实时脚本报告的文件名 blank = live script file name")
    else:
        parts.append("任务分析实时脚本报告的文件名 blank = " + _one(_v))
    # Create Live Script Report：按钮型，只有帮助说明
    parts.append("分析任务并创建实时脚本报告")

