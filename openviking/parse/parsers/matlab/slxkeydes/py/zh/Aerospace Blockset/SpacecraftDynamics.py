# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Spacecraft_Dynamics.md
"""块描述：SpacecraftDynamics（Aerospace Blockset，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SpacecraftDynamics"
TITLE = "Spacecraft Dynamics"
TOOLBOX = "Aerospace Blockset"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Spacecraft_Dynamics.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "为一个或多个航天器建模动力学"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Spacecraft Dynamics 模块使用数值积分对航天器的平移和旋转动力学进行建模。它随时间计算一个或多个航天器的位置、速度、姿态和角速度。为获得最准确的结果，请使用低容差设置（小于 1e-8）的变步长求解器。若要在精度与速度之间权衡，可根据任务要求使用更大的容差。 您可以将初始轨道状态定义为 一组轨道要素、位置和速度状态向量。 为传播轨道状态，该模块使用为当前中心天体选择的引力模型。它还包括您作为模块输入提供的外部加速度和力。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("F b", "input", "施加的力 3-element vector | numSat -by-3 array"),
    ("M b", "input", "施加的力矩 3-element vector | numSat -by-3 array"),
    ("A", "input", "外部加速度 3-element vector | m -by-3 array"),
    ("φθψ", "input", "月球天平动角 3-element vector"),
    ("αδW", "input", "赤经、赤纬和旋转角 3-element vector"),
    ("m", "input", "航天器质量 scalar | 1D array of size numSat"),
    ("dm/dt", "input", "质量变化率 scalar | 1D array of size numSat"),
    ("I", "input", "航天器惯性张量 3-by-3 array | 3-by-3-by- numSat array"),
    ("dI/dt", "input", "惯性张量矩阵变化率 3-by-3 array | 3-by-3-by- numSat array"),
    ("V re", "input", "相对速度 3-element vector | numSat -by-3 array"),
    ("ρ", "input", "大气密度 scalar"),
    ("F107a", "input", "81 天平均 Ottawa F10.7 cm 太阳通量 scalar"),
    ("F107", "input", "每日 Ottawa F10.7 cm 太阳通量 scalar"),
    ("aph", "input", "每日磁指数信息 N -by-7 array"),
    ("Flags", "input", "变化标志 array of 23"),
    ("C d", "input", "大气阻力系数 scalar | vector of size numSat"),
    ("A d", "input", "大气阻力面积 scalar | vector of size numSat"),
    ("R cb, 3", "input", "一个或多个自定义天体的位置 3-element vector | numCustom3rdBodies x3-element vector"),
    ("Fraction", "input", "太阳圆面比例 between 0 (full eclipse) and 1 (full sunlight) | scalar | numSat"),
    ("R C", "input", "反射率系数 scalar or numSat of values in the range 1 ≤ R C ≤ 2"),
    ("A srp", "input", "航天器横截面积 scalar | numSat"),
    ("X", "output", "航天器位置 3-element vector | numSat -by-3 array"),
    ("V", "output", "速度 3-element vector | numSat -by-3 array"),
    ("A", "output", "总惯性加速度 3-element vector | numSat -by-3 array"),
    ("q body2icrf", "output", "航天器姿态四元数 4-element quaternion | numSat -by-4 array"),
    ("DCM", "output", "航天器姿态方向余弦矩阵 3-by-3 array | numSat -by-3-by-3 array"),
    ("R1,R2,R3", "output", "航天器姿态欧拉角 3-element vector | numSat -by-3 array"),
    ("ω", "output", "航天器角速率 3-element vector | numSat -by-3 array"),
    ("dω/dt", "output", "体坐标系角加速度 3-element array | numSat -by-3 array"),
    ("q icrf2ff", "output", "坐标系变换 4-element array"),
    ("t utc", "output", "当前时间步的时间 scalar | 6-element array"),
    ("Fuel Status", "output", "燃料状态 scalar | numSat -element array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input body forces", "Input body forces", "启用外力的选项", "toggle", "on"),
    ("Input body moments", "Input body moments", "启用外部力矩的选项", "toggle", "on"),
    ("Input external accelerations", "Input external accelerations", "输入附加力加速度的选项", "toggle", "off"),
    ("External acceleration coordinate frame", "External acceleration coordinate frame", "加速度输入端口的坐标系", "choice", "ICRF"),
    ("State vector output coordinate frame", "State vector output coordinate frame", "位置和速度状态输出端口的坐标系", "choice", "ICRF"),
    ("Output total inertial acceleration", "Output total inertial acceleration", "启用总加速度端口的选项", "toggle", "off"),
    ("Start date/time (UTC Julian date)", "Start date/time (UTC Julian date)", "仿真的初始开始时间 juliandate", "value", "(2020, 1, 1, 12, 0, 0)"),
    ("Output current date/time (UTC Julian date)", "Output current date/time (UTC Julian date)", "添加输出端口 t utc 的选项", "toggle", "on"),
    ("Action for out-of-range input", "Action for out-of-range input", "超出范围时的模块行为", "choice", "Warning"),
    ("Mass type", "Mass type", "航天器质量类型", "choice", "Fixed"),
    ("Mass", "Mass", "刚体航天器的初始质量", "value", "4.0"),
    ("Empty mass", "Empty mass", "航天器空质量", "value", "3.5"),
    ("Full mass", "Full mass", "航天器满质量", "value", "4.0"),
    ("Inertia tensor", "Inertia tensor", "惯性张量矩阵", "value", "[0.2273, 0, 0; 0 0.2273 0; 0 0.0040]"),
    ("Empty inertia tensor", "Empty inertia tensor", "空载惯性张量矩阵", "value", "[0.1989, 0, 0; 0 0.1989 0; 0 0.0035]"),
    ("Full inertia tensor", "Full inertia tensor", "满载惯性张量矩阵", "value", "[0.2273, 0, 0; 0, 0.2273, 0; 0, 0,.0040]"),
    ("Include mass flow relative velocity", "Include mass flow relative velocity", "用于启用质量流速度的选项", "toggle", "off"),
    ("Limit mass flow when mass is empty or full", "Limit mass flow when mass is empty or full", "用于限制质量流的选项", "toggle", "on"),
    ("Output fuel tank status", "Output fuel tank status", "用于启用燃料箱状态的选项", "toggle", "on"),
    ("Initial state format", "Initial state format", "轨道初始状态的输入方法", "value", "Orbital elements"),
    ("Orbit type", "Orbit type", "轨道分类", "choice", "Keplerian"),
    ("Semi-major axis", "Semi-major axis", "椭圆长轴的一半", "value", "6786000"),
    ("Eccentricity", "Eccentricity", "轨道偏离度", "value", "0.01"),
    ("Inclination", "Inclination", "轨道平面的倾斜角", "value", "50"),
    ("RAAN", "RAAN", "赤道平面内的角距离", "value", "95"),
    ("Argument of periapsis", "Argument of periapsis", "从航天器升交点到近拱点的角度", "value", "93"),
    ("True anomaly", "True anomaly", "近拱点与航天器初始位置之间的角度", "value", "203"),
    ("Argument of latitude", "Argument of latitude", "升交点与航天器初始位置之间的角度", "value", "200"),
    ("Longitude of periapsis", "Longitude of periapsis", "ICRF x 轴与偏心率向量之间的角度", "value", None),
    ("True longitude", "True longitude", "ICRF x 轴与航天器初始位置之间的角度", "value", "ICRF x -axis and initial position of spacecraft 150"),
    ("ICRF position", "ICRF position", "航天器的笛卡尔位置向量", "value", "[3649700.0 3308200.0 -4676600.0]"),
    ("ICRF velocity", "ICRF velocity", "航天器的笛卡尔速度向量", "value", "[-2750.8 6666.4 2573.4]"),
    ("Fixed-frame position", "Fixed-frame position", "航天器的位置向量", "value", "[-4142689.0 -2676864.7 -4669861.6]"),
    ("Fixed-frame velocity", "Fixed-frame velocity", "航天器的速度向量", "value", "[1452.7 -6720.7 2568.1]"),
    ("Attitude reference coordinate frame", "Attitude reference coordinate frame", "姿态和角速率坐标系", "choice", "ICRF"),
    ("Attitude representation", "Attitude representation", "方向格式", "choice", "Quaternion"),
    ("Initial body attitude", "Initial body attitude", "航天器初始姿态", "value", "[1, 0, 0, 0]"),
    ("Angle rotation order", "Angle rotation order", "角度旋转顺序", "value", "ZYX"),
    ("Initial body angular rates PQR", "Initial body angular rates PQR", "初始体固连角速率", "value", "[0, 0, 0]"),
    ("Output total inertial angular acceleration", "Output total inertial angular acceleration", "用于启用飞行器总加速度的选项", "toggle", "off"),
    ("Include gravity gradient torque", "Include gravity gradient torque", "用于启用重力梯度力矩的选项", "toggle", "on"),
    ("Central body", "Central body", "航天器环绕运行的天体", "value", "Earth"),
    ("Gravitational potential model", "Gravitational potential model", "中心天体的重力模型 Spherical harmonics when Central body set to Earth, Moon, Mars, or Custom, Oblate ellipsoid when Central body set to Mercury, Venus, Jupiter, Saturn, Uranus, or", "choice", "Neptune"),
    ("Spherical harmonic model", "Spherical harmonic model", "球谐模型 EGM2008 for Central body set to Earth, LP-100K for Central body set to Moon, GMM2B for Central body set to", "choice", "Mars,"),
    ("Rotational rate", "Rotational rate", "旋转速率", "value", "4.06124975e-3"),
    ("Spherical harmonic coefficient file", "Spherical harmonic coefficient file", "谐波系数", "choice", "MAT file aerogmm2b.mat"),
    ("Degree", "Degree", "Degree of harmonic model", "value", "120"),
    ("Use Earth orientation parameters (EOPs)", "Use Earth orientation parameters (EOPs)", "用于使用地球定向参数的选项", "toggle", "on"),
    ("IERS EOP data file", "IERS EOP data file", "地球定向数据", "choice", "aeroiersdata.mat"),
    ("Input Moon libration angles", "Input Moon libration angles", "月球天平动欧拉角速率", "toggle", "off"),
    ("Output quaternion (ICRF to Fixed-frame)", "Output quaternion (ICRF to Fixed-frame)", "用于添加输出变换四元数端口的选项", "toggle", "off"),
    ("Central body spin axis source", "Central body spin axis source", "中心天体自旋源", "choice", "Port"),
    ("Spin axis right ascension (RA) at J2000", "Spin axis right ascension (RA) at J2000", "中心天体自旋轴在", "value", "J2000 317.68143"),
    ("Spin axis RA rate (deg/century)", "Spin axis RA rate (deg/century)", "中心天体自旋轴的赤经变化率", "value", "-0.1061"),
    ("Spin axis declination (Dec) at J2000", "Spin axis declination (Dec) at J2000", "中心天体自旋轴在", "value", "J2000 52.88650"),
    ("Spin axis Dec rate (deg/century)", "Spin axis Dec rate (deg/century)", "中心天体自旋轴的赤纬变化率", "value", "-0.0609"),
    ("Initial rotation angle at J2000", "Initial rotation angle at J2000", "中心天体 x 轴旋转角", "value", "176.630"),
    ("Rotation rate (deg/day)", "Rotation rate (deg/day)", "中心天体 x 轴旋转速率", "value", "350.89198226"),
    ("Equatorial radius", "Equatorial radius", "赤道半径", "value", "3.3962e6"),
    ("Flattening", "Flattening", "行星扁率", "value", "0.00589"),
    ("Gravitational parameter", "Gravitational parameter", "引力参数", "value", "4.305e13"),
    ("Second degree zonal harmonic (J2)", "Second degree zonal harmonic (J2)", "最显著的或最大的球谐项", "value", "1.0826269e-03"),
    ("Include atmospheric drag", "Include atmospheric drag", "包括大气阻力的选项", "toggle", "off"),
    ("Atmospheric density source", "Atmospheric density source", "大气密度值的来源", "choice", "Dialog"),
    ("Atmospheric model", "Atmospheric model", "大气模型 NRLMSISE-00", "value", None),
    ("Flux source", "Flux source", "空间天气数据的来源", "choice", "Dialog"),
    ("Space weather data file", "Space weather data file", "空间天气数据的", "choice", "aeroSpaceWeatherData.mat"),
    ("F10.7 extrapolation method", "F10.7 extrapolation method", "f107Average 和 f107Daily 的外插方法", "choice", "None - clip"),
    ("Magnetic index extrapolation method", "Magnetic index extrapolation method", "地磁指数信息的外插方法", "choice", "None - clip"),
    ("Flags source", "Flags source", "变化标志源", "choice", "Dialog"),
    ("Flags", "Flags", "变化标志 ones(1,23)", "value", None),
    ("Include anomalous oxygen in density calculation", "Include anomalous oxygen in density calculation", "在密度计算中包含异常氧的选项", "toggle", "off"),
    ("Drag coefficient source", "Drag coefficient source", "阻力系数的来源", "choice", "Dialog"),
    ("Drag coefficient", "Drag coefficient", "航天器阻力系数", "value", "2.179"),
    ("Drag area source", "Drag area source", "阻力面积的来源", "choice", "Dialog"),
    ("Drag area", "Drag area", "用于计算由大气阻力引起的加速度的面积", "value", "1.0"),
    ("Ephemeris model", "Ephemeris model", "星历模型", "choice", "DE405"),
    ("Limit ephemerides date range", "Limit ephemerides date range", "用于启用星历数据范围起始和结束的选项", "toggle", "off"),
    ("Start date (JD)", "Start date (JD)", "星历日期范围的起始日期 juliandate(2020, 1", "choice", "1)"),
    ("End date (JD)", "End date (JD)", "星历日期范围的结束日期 juliandate(2050, 1", "choice", "1)"),
    ("Include third body gravity", "Include third body gravity", "由第三体引力引起的加速度", "toggle", "off"),
    ("Sun", "Sun", "包括由太阳引起的引力加速度", "toggle", "on"),
    ("Sun gravity model", "Sun gravity model", "太阳的第三体引力模型", "choice", "Point-mass"),
    ("Mercury", "Mercury", "包括由水星引起的引力加速度", "toggle", "off"),
    ("Mercury gravity model", "Mercury gravity model", "水星引力模型", "choice", "Point-mass"),
    ("Venus", "Venus", "包括由金星引起的引力加速度", "toggle", "off"),
    ("Venus gravity model", "Venus gravity model", "金星引力模型", "choice", "Point-mass"),
    ("Earth", "Earth", "包括由地球引起的引力加速度", "toggle", "on"),
    ("Earth gravity model", "Earth gravity model", "地球引力模型", "choice", "Point-mass"),
    ("Moon", "Moon", "包括由月球引起的引力加速度", "toggle", "on"),
    ("Moon gravity model", "Moon gravity model", "月球引力模型", "choice", "Point-mass"),
    ("Mars", "Mars", "包括由火星引起的引力加速度", "toggle", "off"),
    ("Mars gravity model", "Mars gravity model", "火星引力模型", "choice", "Point-mass"),
    ("Jupiter", "Jupiter", "包括由木星引起的引力加速度", "toggle", "off"),
    ("Jupiter gravity model", "Jupiter gravity model", "木星引力模型", "choice", "Point-mass"),
    ("Saturn", "Saturn", "包括由土星引起的引力加速度", "toggle", "off"),
    ("Saturn gravity model", "Saturn gravity model", "土星引力模型", "choice", "Point-mass"),
    ("Uranus", "Uranus", "包括由天王星引起的引力加速度", "toggle", "off"),
    ("Uranus gravity model", "Uranus gravity model", "Uranus gravity model", "choice", "Point-mass"),
    ("Neptune", "Neptune", "Include gravitational acceleration due to Neptune", "toggle", "off"),
    ("Neptune gravity model", "Neptune gravity model", "Neptune gravity model", "choice", "Point-mass"),
    ("Pluto", "Pluto", "Include gravitational acceleration due to Pluto", "toggle", "off"),
    ("Pluto gravity model", "Pluto gravity model", "Pluto gravity model", "choice", "Point-mass"),
    ("Custom", "Custom", "Include gravitational acceleration due to custom planet", "toggle", "off"),
    ("Custom gravity model", "Custom gravity model", "Custom gravity model", "choice", "Point-mass"),
    ("Gravitational parameter (m^3/s^2)", "Gravitational parameter (m^3/s^2)", "Custom gravitational acceleration", "value", "42.828314258067e12"),
    ("Include solar radiation pressure (SRP)", "Include solar radiation pressure (SRP)", "由太阳辐射压引起的加速度", "toggle", "off"),
    ("Eclipse fraction source", "Eclipse fraction source", "Source of eclipse fraction", "choice", "Dialog"),
    ("Shadow model", "Shadow model", "Shadow model", "choice", "Dual cone"),
    ("Include Earth", "Include Earth", "包含 Earth 的选项", "toggle", "on"),
    ("Include Moon", "Include Moon", "包含 Moon 的选项", "toggle", "on"),
    ("Reflectivity coefficient source", "Reflectivity coefficient source", "Source for spacecraft coefficient of reflectivity", "choice", "'Dialog'"),
    ("Reflectivity coefficient", "Reflectivity coefficient", "Spacecraft coefficient of reflectivity", "value", "1.8"),
    ("SRP area source", "SRP area source", "Source for spacecraft solar radiation pressure area", "choice", "Dialog"),
    ("SRP area", "SRP area", "Cross section area of the spacecraft seen by the", "value", "Sun 1.0"),
    ("Solar flux pressure (W*s/m^3)", "Solar flux pressure (W*s/m^3)", "Spacecraft solar flux pressure", "value", "4.5344321e-6"),
    ("Units", "Units", "参数和端口单位 Metric", "choice", "(m/s)"),
    ("Angle units", "Angle units", "角度单位", "choice", "Degrees"),
    ("Time format", "Time format", "开始日期和时间输出的时间格式", "choice", "Julian date"),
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
    # Input body forces：开关量，if/else 分支
    _v = _get(values, "Input body forces")
    if _v is None:
        parts.append("启用外力的选项 = 开")
    elif _on(_v):
        parts.append("启用外力的选项 = 开")
    else:
        parts.append("启用外力的选项 = 关")
    # Input body moments：开关量，if/else 分支
    _v = _get(values, "Input body moments")
    if _v is None:
        parts.append("启用外部力矩的选项 = 开")
    elif _on(_v):
        parts.append("启用外部力矩的选项 = 开")
    else:
        parts.append("启用外部力矩的选项 = 关")
    # Input external accelerations：开关量，if/else 分支
    _v = _get(values, "Input external accelerations")
    if _v is None:
        parts.append("输入附加力加速度的选项 = 关")
    elif _on(_v):
        parts.append("输入附加力加速度的选项 = 开")
    else:
        parts.append("输入附加力加速度的选项 = 关")
    # External acceleration coordinate frame：选择量，按文档取值分支
    _v = _get(values, "External acceleration coordinate frame")
    if _v is None:
        parts.append("加速度输入端口的坐标系 = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("加速度输入端口的坐标系 = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("加速度输入端口的坐标系 = Fixed-frame")
    else:
        parts.append("加速度输入端口的坐标系 = " + _one(_v))
    # State vector output coordinate frame：选择量，按文档取值分支
    _v = _get(values, "State vector output coordinate frame")
    if _v is None:
        parts.append("位置和速度状态输出端口的坐标系 = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("位置和速度状态输出端口的坐标系 = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("位置和速度状态输出端口的坐标系 = Fixed-frame")
    else:
        parts.append("位置和速度状态输出端口的坐标系 = " + _one(_v))
    # Output total inertial acceleration：开关量，if/else 分支
    _v = _get(values, "Output total inertial acceleration")
    if _v is None:
        parts.append("启用总加速度端口的选项 = 关")
    elif _on(_v):
        parts.append("启用总加速度端口的选项 = 开")
    else:
        parts.append("启用总加速度端口的选项 = 关")
    # Start date/time (UTC Julian date)：要填值或数据，取实例值或占位符
    _v = _get(values, "Start date/time (UTC Julian date)")
    if _v in (None, ''):
        parts.append("仿真的初始开始时间 juliandate = (2020, 1, 1, 12, 0, 0)")
    else:
        parts.append("仿真的初始开始时间 juliandate = " + _one(_v))
    # Output current date/time (UTC Julian date)：开关量，if/else 分支
    _v = _get(values, "Output current date/time (UTC Julian date)")
    if _v is None:
        parts.append("添加输出端口 t utc 的选项 = 开")
    elif _on(_v):
        parts.append("添加输出端口 t utc 的选项 = 开")
    else:
        parts.append("添加输出端口 t utc 的选项 = 关")
    # Action for out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Action for out-of-range input")
    if _v is None:
        parts.append("超出范围时的模块行为 = Warning")
    elif _same(_v, "Warning"):
        parts.append("超出范围时的模块行为 = Warning")
    elif _same(_v, "Error"):
        parts.append("超出范围时的模块行为 = Error")
    elif _same(_v, "None"):
        parts.append("超出范围时的模块行为 = None")
    else:
        parts.append("超出范围时的模块行为 = " + _one(_v))
    # Mass type：选择量，按文档取值分支
    _v = _get(values, "Mass type")
    if _v is None:
        parts.append("航天器质量类型 = Fixed")
    elif _same(_v, "Fixed"):
        parts.append("航天器质量类型 = Fixed")
    elif _same(_v, "Simple Variable"):
        parts.append("航天器质量类型 = Simple Variable")
    elif _same(_v, "Custom Variable"):
        parts.append("航天器质量类型 = Custom Variable")
    else:
        parts.append("航天器质量类型 = " + _one(_v))
    # Mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass")
    if _v in (None, ''):
        parts.append("刚体航天器的初始质量 = 4.0")
    else:
        parts.append("刚体航天器的初始质量 = " + _one(_v))
    # Empty mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Empty mass")
    if _v in (None, ''):
        parts.append("航天器空质量 = 3.5")
    else:
        parts.append("航天器空质量 = " + _one(_v))
    # Full mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Full mass")
    if _v in (None, ''):
        parts.append("航天器满质量 = 4.0")
    else:
        parts.append("航天器满质量 = " + _one(_v))
    # Inertia tensor：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia tensor")
    if _v in (None, ''):
        parts.append("惯性张量矩阵 = [0.2273, 0, 0; 0 0.2273 0; 0 0.0040]")
    else:
        parts.append("惯性张量矩阵 = " + _one(_v))
    # Empty inertia tensor：要填值或数据，取实例值或占位符
    _v = _get(values, "Empty inertia tensor")
    if _v in (None, ''):
        parts.append("空载惯性张量矩阵 = [0.1989, 0, 0; 0 0.1989 0; 0 0.0035]")
    else:
        parts.append("空载惯性张量矩阵 = " + _one(_v))
    # Full inertia tensor：要填值或数据，取实例值或占位符
    _v = _get(values, "Full inertia tensor")
    if _v in (None, ''):
        parts.append("满载惯性张量矩阵 = [0.2273, 0, 0; 0, 0.2273, 0; 0, 0,.0040]")
    else:
        parts.append("满载惯性张量矩阵 = " + _one(_v))
    # Include mass flow relative velocity：开关量，if/else 分支
    _v = _get(values, "Include mass flow relative velocity")
    if _v is None:
        parts.append("用于启用质量流速度的选项 = 关")
    elif _on(_v):
        parts.append("用于启用质量流速度的选项 = 开")
    else:
        parts.append("用于启用质量流速度的选项 = 关")
    # Limit mass flow when mass is empty or full：开关量，if/else 分支
    _v = _get(values, "Limit mass flow when mass is empty or full")
    if _v is None:
        parts.append("用于限制质量流的选项 = 开")
    elif _on(_v):
        parts.append("用于限制质量流的选项 = 开")
    else:
        parts.append("用于限制质量流的选项 = 关")
    # Output fuel tank status：开关量，if/else 分支
    _v = _get(values, "Output fuel tank status")
    if _v is None:
        parts.append("用于启用燃料箱状态的选项 = 开")
    elif _on(_v):
        parts.append("用于启用燃料箱状态的选项 = 开")
    else:
        parts.append("用于启用燃料箱状态的选项 = 关")
    # Initial state format：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial state format")
    if _v in (None, ''):
        parts.append("轨道初始状态的输入方法 = Orbital elements")
    else:
        parts.append("轨道初始状态的输入方法 = " + _one(_v))
    # Orbit type：选择量，按文档取值分支
    _v = _get(values, "Orbit type")
    if _v is None:
        parts.append("轨道分类 = Keplerian")
    elif _same(_v, "Keplerian"):
        parts.append("轨道分类 = Keplerian")
    elif _same(_v, "Elliptical equatorial"):
        parts.append("轨道分类 = Elliptical equatorial")
    elif _same(_v, "Circular"):
        parts.append("轨道分类 = Circular")
    elif _same(_v, "Circular equatorial"):
        parts.append("轨道分类 = Circular equatorial")
    else:
        parts.append("轨道分类 = " + _one(_v))
    # Semi-major axis：要填值或数据，取实例值或占位符
    _v = _get(values, "Semi-major axis")
    if _v in (None, ''):
        parts.append("椭圆长轴的一半 = 6786000")
    else:
        parts.append("椭圆长轴的一半 = " + _one(_v))
    # Eccentricity：要填值或数据，取实例值或占位符
    _v = _get(values, "Eccentricity")
    if _v in (None, ''):
        parts.append("轨道偏离度 = 0.01")
    else:
        parts.append("轨道偏离度 = " + _one(_v))
    # Inclination：要填值或数据，取实例值或占位符
    _v = _get(values, "Inclination")
    if _v in (None, ''):
        parts.append("轨道平面的倾斜角 = 50")
    else:
        parts.append("轨道平面的倾斜角 = " + _one(_v))
    # RAAN：要填值或数据，取实例值或占位符
    _v = _get(values, "RAAN")
    if _v in (None, ''):
        parts.append("赤道平面内的角距离 = 95")
    else:
        parts.append("赤道平面内的角距离 = " + _one(_v))
    # Argument of periapsis：要填值或数据，取实例值或占位符
    _v = _get(values, "Argument of periapsis")
    if _v in (None, ''):
        parts.append("从航天器升交点到近拱点的角度 = 93")
    else:
        parts.append("从航天器升交点到近拱点的角度 = " + _one(_v))
    # True anomaly：要填值或数据，取实例值或占位符
    _v = _get(values, "True anomaly")
    if _v in (None, ''):
        parts.append("近拱点与航天器初始位置之间的角度 = 203")
    else:
        parts.append("近拱点与航天器初始位置之间的角度 = " + _one(_v))
    # Argument of latitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Argument of latitude")
    if _v in (None, ''):
        parts.append("升交点与航天器初始位置之间的角度 = 200")
    else:
        parts.append("升交点与航天器初始位置之间的角度 = " + _one(_v))
    # Longitude of periapsis：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitude of periapsis")
    if _v not in (None, ''):
        parts.append("ICRF x 轴与偏心率向量之间的角度 = " + _one(_v))
    # True longitude：要填值或数据，取实例值或占位符
    _v = _get(values, "True longitude")
    if _v in (None, ''):
        parts.append("ICRF x 轴与航天器初始位置之间的角度 = 150")
    else:
        parts.append("ICRF x 轴与航天器初始位置之间的角度 = " + _one(_v))
    # ICRF position：要填值或数据，取实例值或占位符
    _v = _get(values, "ICRF position")
    if _v in (None, ''):
        parts.append("航天器的笛卡尔位置向量 = [3649700.0 3308200.0 -4676600.0]")
    else:
        parts.append("航天器的笛卡尔位置向量 = " + _one(_v))
    # ICRF velocity：要填值或数据，取实例值或占位符
    _v = _get(values, "ICRF velocity")
    if _v in (None, ''):
        parts.append("航天器的笛卡尔速度向量 = [-2750.8 6666.4 2573.4]")
    else:
        parts.append("航天器的笛卡尔速度向量 = " + _one(_v))
    # Fixed-frame position：要填值或数据，取实例值或占位符
    _v = _get(values, "Fixed-frame position")
    if _v in (None, ''):
        parts.append("航天器的位置向量 = [-4142689.0 -2676864.7 -4669861.6]")
    else:
        parts.append("航天器的位置向量 = " + _one(_v))
    # Fixed-frame velocity：要填值或数据，取实例值或占位符
    _v = _get(values, "Fixed-frame velocity")
    if _v in (None, ''):
        parts.append("航天器的速度向量 = [1452.7 -6720.7 2568.1]")
    else:
        parts.append("航天器的速度向量 = " + _one(_v))
    # Attitude reference coordinate frame：选择量，按文档取值分支
    _v = _get(values, "Attitude reference coordinate frame")
    if _v is None:
        parts.append("姿态和角速率坐标系 = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("姿态和角速率坐标系 = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("姿态和角速率坐标系 = Fixed-frame")
    elif _same(_v, "NED"):
        parts.append("姿态和角速率坐标系 = NED")
    elif _same(_v, "LVLH"):
        parts.append("姿态和角速率坐标系 = LVLH")
    else:
        parts.append("姿态和角速率坐标系 = " + _one(_v))
    # Attitude representation：选择量，按文档取值分支
    _v = _get(values, "Attitude representation")
    if _v is None:
        parts.append("方向格式 = Quaternion")
    elif _same(_v, "Quaternion"):
        parts.append("方向格式 = Quaternion")
    elif _same(_v, "DCM"):
        parts.append("方向格式 = DCM")
    elif _same(_v, "Euler angles"):
        parts.append("方向格式 = Euler angles")
    else:
        parts.append("方向格式 = " + _one(_v))
    # Initial body attitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial body attitude")
    if _v in (None, ''):
        parts.append("航天器初始姿态 = [1, 0, 0, 0]")
    else:
        parts.append("航天器初始姿态 = " + _one(_v))
    # Angle rotation order：要填值或数据，取实例值或占位符
    _v = _get(values, "Angle rotation order")
    if _v in (None, ''):
        parts.append("角度旋转顺序 = ZYX")
    else:
        parts.append("角度旋转顺序 = " + _one(_v))
    # Initial body angular rates PQR：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial body angular rates PQR")
    if _v in (None, ''):
        parts.append("初始体固连角速率 = [0, 0, 0]")
    else:
        parts.append("初始体固连角速率 = " + _one(_v))
    # Output total inertial angular acceleration：开关量，if/else 分支
    _v = _get(values, "Output total inertial angular acceleration")
    if _v is None:
        parts.append("用于启用飞行器总加速度的选项 = 关")
    elif _on(_v):
        parts.append("用于启用飞行器总加速度的选项 = 开")
    else:
        parts.append("用于启用飞行器总加速度的选项 = 关")
    # Include gravity gradient torque：开关量，if/else 分支
    _v = _get(values, "Include gravity gradient torque")
    if _v is None:
        parts.append("用于启用重力梯度力矩的选项 = 开")
    elif _on(_v):
        parts.append("用于启用重力梯度力矩的选项 = 开")
    else:
        parts.append("用于启用重力梯度力矩的选项 = 关")
    # Central body：要填值或数据，取实例值或占位符
    _v = _get(values, "Central body")
    if _v in (None, ''):
        parts.append("航天器环绕运行的天体 = Earth")
    else:
        parts.append("航天器环绕运行的天体 = " + _one(_v))
    # Gravitational potential model：选择量，按文档取值分支
    _v = _get(values, "Gravitational potential model")
    if _v is None:
        parts.append("中心天体的重力模型 Spherical harmonics when Central body set to Earth, Moon, Mars, or Custom, Oblate ellipsoid when Central body set to Mercury, Venus, Jupiter, Saturn, Uranus, or = Neptune")
    elif _same(_v, "Neptune"):
        parts.append("中心天体的重力模型 Spherical harmonics when Central body set to Earth, Moon, Mars, or Custom, Oblate ellipsoid when Central body set to Mercury, Venus, Jupiter, Saturn, Uranus, or = Neptune")
    elif _same(_v, "Point-mass"):
        parts.append("中心天体的重力模型 Spherical harmonics when Central body set to Earth, Moon, Mars, or Custom, Oblate ellipsoid when Central body set to Mercury, Venus, Jupiter, Saturn, Uranus, or = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("中心天体的重力模型 Spherical harmonics when Central body set to Earth, Moon, Mars, or Custom, Oblate ellipsoid when Central body set to Mercury, Venus, Jupiter, Saturn, Uranus, or = Oblate ellipsoid (J2)")
    else:
        parts.append("中心天体的重力模型 Spherical harmonics when Central body set to Earth, Moon, Mars, or Custom, Oblate ellipsoid when Central body set to Mercury, Venus, Jupiter, Saturn, Uranus, or = " + _one(_v))
    # Spherical harmonic model：选择量，按文档取值分支
    _v = _get(values, "Spherical harmonic model")
    if _v is None:
        parts.append("球谐模型 EGM2008 for Central body set to Earth, LP-100K for Central body set to Moon, GMM2B for Central body set to = Mars,")
    elif _same(_v, "Mars,"):
        parts.append("球谐模型 EGM2008 for Central body set to Earth, LP-100K for Central body set to Moon, GMM2B for Central body set to = Mars,")
    elif _same(_v, "EGM96"):
        parts.append("球谐模型 EGM2008 for Central body set to Earth, LP-100K for Central body set to Moon, GMM2B for Central body set to = EGM96")
    elif _same(_v, "EIGEN-GL04C"):
        parts.append("球谐模型 EGM2008 for Central body set to Earth, LP-100K for Central body set to Moon, GMM2B for Central body set to = EIGEN-GL04C")
    elif _same(_v, "LP-165P"):
        parts.append("球谐模型 EGM2008 for Central body set to Earth, LP-100K for Central body set to Moon, GMM2B for Central body set to = LP-165P")
    else:
        parts.append("球谐模型 EGM2008 for Central body set to Earth, LP-100K for Central body set to Moon, GMM2B for Central body set to = " + _one(_v))
    # Rotational rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotational rate")
    if _v in (None, ''):
        parts.append("旋转速率 = 4.06124975e-3")
    else:
        parts.append("旋转速率 = " + _one(_v))
    # Spherical harmonic coefficient file：选择量，按文档取值分支
    _v = _get(values, "Spherical harmonic coefficient file")
    if _v is None:
        parts.append("谐波系数 = MAT 文件 aerogmm2b.mat")
    elif _same(_v, "MAT file aerogmm2b.mat"):
        parts.append("谐波系数 = MAT 文件 aerogmm2b.mat")
    elif _same(_v, "harmonic coefficient MAT file"):
        parts.append("谐波系数 = harmonic coefficient MAT file")
    else:
        parts.append("谐波系数 = " + _one(_v))
    # Degree：要填值或数据，取实例值或占位符
    _v = _get(values, "Degree")
    if _v in (None, ''):
        parts.append("Degree of harmonic model = 120")
    else:
        parts.append("Degree of harmonic model = " + _one(_v))
    # Use Earth orientation parameters (EOPs)：开关量，if/else 分支
    _v = _get(values, "Use Earth orientation parameters (EOPs)")
    if _v is None:
        parts.append("用于使用地球定向参数的选项 = 开")
    elif _on(_v):
        parts.append("用于使用地球定向参数的选项 = 开")
    else:
        parts.append("用于使用地球定向参数的选项 = 关")
    # IERS EOP data file：选择量，按文档取值分支
    _v = _get(values, "IERS EOP data file")
    if _v is None:
        parts.append("地球定向数据 = aeroiersdata.mat")
    elif _same(_v, "aeroiersdata.mat"):
        parts.append("地球定向数据 = aeroiersdata.mat")
    elif _same(_v, "MAT file"):
        parts.append("地球定向数据 = MAT file")
    else:
        parts.append("地球定向数据 = " + _one(_v))
    # Input Moon libration angles：开关量，if/else 分支
    _v = _get(values, "Input Moon libration angles")
    if _v is None:
        parts.append("月球天平动欧拉角速率 = 关")
    elif _on(_v):
        parts.append("月球天平动欧拉角速率 = 开")
    else:
        parts.append("月球天平动欧拉角速率 = 关")
    # Output quaternion (ICRF to Fixed-frame)：开关量，if/else 分支
    _v = _get(values, "Output quaternion (ICRF to Fixed-frame)")
    if _v is None:
        parts.append("用于添加输出变换四元数端口的选项 = 关")
    elif _on(_v):
        parts.append("用于添加输出变换四元数端口的选项 = 开")
    else:
        parts.append("用于添加输出变换四元数端口的选项 = 关")
    # Central body spin axis source：选择量，按文档取值分支
    _v = _get(values, "Central body spin axis source")
    if _v is None:
        parts.append("中心天体自旋源 = Port")
    elif _same(_v, "Port"):
        parts.append("中心天体自旋源 = Port")
    elif _same(_v, "Dialog"):
        parts.append("中心天体自旋源 = Dialog")
    else:
        parts.append("中心天体自旋源 = " + _one(_v))
    # Spin axis right ascension (RA) at J2000：要填值或数据，取实例值或占位符
    _v = _get(values, "Spin axis right ascension (RA) at J2000")
    if _v in (None, ''):
        parts.append("中心天体自旋轴在 = J2000 时的赤经 317.68143")
    else:
        parts.append("中心天体自旋轴在 = " + _one(_v))
    # Spin axis RA rate (deg/century)：要填值或数据，取实例值或占位符
    _v = _get(values, "Spin axis RA rate (deg/century)")
    if _v in (None, ''):
        parts.append("中心天体自旋轴的赤经变化率 = -0.1061")
    else:
        parts.append("中心天体自旋轴的赤经变化率 = " + _one(_v))
    # Spin axis declination (Dec) at J2000：要填值或数据，取实例值或占位符
    _v = _get(values, "Spin axis declination (Dec) at J2000")
    if _v in (None, ''):
        parts.append("中心天体自旋轴在 = J2000 时的赤纬 52.88650")
    else:
        parts.append("中心天体自旋轴在 = " + _one(_v))
    # Spin axis Dec rate (deg/century)：要填值或数据，取实例值或占位符
    _v = _get(values, "Spin axis Dec rate (deg/century)")
    if _v in (None, ''):
        parts.append("中心天体自旋轴的赤纬变化率 = -0.0609")
    else:
        parts.append("中心天体自旋轴的赤纬变化率 = " + _one(_v))
    # Initial rotation angle at J2000：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial rotation angle at J2000")
    if _v in (None, ''):
        parts.append("中心天体 x 轴旋转角 = 176.630")
    else:
        parts.append("中心天体 x 轴旋转角 = " + _one(_v))
    # Rotation rate (deg/day)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotation rate (deg/day)")
    if _v in (None, ''):
        parts.append("中心天体 x 轴旋转速率 = 350.89198226")
    else:
        parts.append("中心天体 x 轴旋转速率 = " + _one(_v))
    # Equatorial radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Equatorial radius")
    if _v in (None, ''):
        parts.append("赤道半径 = 3.3962e6")
    else:
        parts.append("赤道半径 = " + _one(_v))
    # Flattening：要填值或数据，取实例值或占位符
    _v = _get(values, "Flattening")
    if _v in (None, ''):
        parts.append("行星扁率 = 0.00589")
    else:
        parts.append("行星扁率 = " + _one(_v))
    # Gravitational parameter：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravitational parameter")
    if _v in (None, ''):
        parts.append("引力参数 = 4.305e13")
    else:
        parts.append("引力参数 = " + _one(_v))
    # Second degree zonal harmonic (J2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Second degree zonal harmonic (J2)")
    if _v in (None, ''):
        parts.append("最显著的或最大的球谐项 = 1.0826269e-03")
    else:
        parts.append("最显著的或最大的球谐项 = " + _one(_v))
    # Include atmospheric drag：开关量，if/else 分支
    _v = _get(values, "Include atmospheric drag")
    if _v is None:
        parts.append("包括大气阻力的选项 = 关")
    elif _on(_v):
        parts.append("包括大气阻力的选项 = 开")
    else:
        parts.append("包括大气阻力的选项 = 关")
    # Atmospheric density source：选择量，按文档取值分支
    _v = _get(values, "Atmospheric density source")
    if _v is None:
        parts.append("大气密度值的来源 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("大气密度值的来源 = Dialog")
    elif _same(_v, "Port"):
        parts.append("大气密度值的来源 = Port")
    else:
        parts.append("大气密度值的来源 = " + _one(_v))
    # Atmospheric model：要填值或数据，取实例值或占位符
    _v = _get(values, "Atmospheric model")
    if _v not in (None, ''):
        parts.append("大气模型 NRLMSISE-00 = " + _one(_v))
    # Flux source：选择量，按文档取值分支
    _v = _get(values, "Flux source")
    if _v is None:
        parts.append("空间天气数据的来源 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("空间天气数据的来源 = Dialog")
    elif _same(_v, "Port"):
        parts.append("空间天气数据的来源 = Port")
    else:
        parts.append("空间天气数据的来源 = " + _one(_v))
    # Space weather data file：选择量，按文档取值分支
    _v = _get(values, "Space weather data file")
    if _v is None:
        parts.append("空间天气数据的 = MAT 文件 aeroSpaceWeatherData.mat")
    elif _same(_v, "aeroSpaceWeatherData.mat"):
        parts.append("空间天气数据的 = MAT 文件 aeroSpaceWeatherData.mat")
    elif _same(_v, "MAT file name"):
        parts.append("空间天气数据的 = MAT file name")
    else:
        parts.append("空间天气数据的 = " + _one(_v))
    # F10.7 extrapolation method：选择量，按文档取值分支
    _v = _get(values, "F10.7 extrapolation method")
    if _v is None:
        parts.append("f107Average 和 f107Daily 的外插方法 = None - clip")
    elif _same(_v, "None - clip"):
        parts.append("f107Average 和 f107Daily 的外插方法 = None - clip")
    elif _same(_v, "Constant"):
        parts.append("f107Average 和 f107Daily 的外插方法 = Constant")
    elif _same(_v, "Least squares fit"):
        parts.append("f107Average 和 f107Daily 的外插方法 = Least squares fit")
    else:
        parts.append("f107Average 和 f107Daily 的外插方法 = " + _one(_v))
    # Magnetic index extrapolation method：选择量，按文档取值分支
    _v = _get(values, "Magnetic index extrapolation method")
    if _v is None:
        parts.append("地磁指数信息的外插方法 = None - clip")
    elif _same(_v, "None - clip"):
        parts.append("地磁指数信息的外插方法 = None - clip")
    elif _same(_v, "Constant"):
        parts.append("地磁指数信息的外插方法 = Constant")
    elif _same(_v, "IGRF"):
        parts.append("地磁指数信息的外插方法 = IGRF")
    else:
        parts.append("地磁指数信息的外插方法 = " + _one(_v))
    # Flags source：选择量，按文档取值分支
    _v = _get(values, "Flags source")
    if _v is None:
        parts.append("变化标志源 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("变化标志源 = Dialog")
    elif _same(_v, "Port"):
        parts.append("变化标志源 = Port")
    else:
        parts.append("变化标志源 = " + _one(_v))
    # Flags：要填值或数据，取实例值或占位符
    _v = _get(values, "Flags")
    if _v not in (None, ''):
        parts.append("变化标志 ones(1,23) = " + _one(_v))
    # Include anomalous oxygen in density calculation：开关量，if/else 分支
    _v = _get(values, "Include anomalous oxygen in density calculation")
    if _v is None:
        parts.append("在密度计算中包含异常氧的选项 = 关")
    elif _on(_v):
        parts.append("在密度计算中包含异常氧的选项 = 开")
    else:
        parts.append("在密度计算中包含异常氧的选项 = 关")
    # Drag coefficient source：选择量，按文档取值分支
    _v = _get(values, "Drag coefficient source")
    if _v is None:
        parts.append("阻力系数的来源 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("阻力系数的来源 = Dialog")
    elif _same(_v, "Port"):
        parts.append("阻力系数的来源 = Port")
    else:
        parts.append("阻力系数的来源 = " + _one(_v))
    # Drag coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Drag coefficient")
    if _v in (None, ''):
        parts.append("航天器阻力系数 = 2.179")
    else:
        parts.append("航天器阻力系数 = " + _one(_v))
    # Drag area source：选择量，按文档取值分支
    _v = _get(values, "Drag area source")
    if _v is None:
        parts.append("阻力面积的来源 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("阻力面积的来源 = Dialog")
    elif _same(_v, "Port"):
        parts.append("阻力面积的来源 = Port")
    else:
        parts.append("阻力面积的来源 = " + _one(_v))
    # Drag area：要填值或数据，取实例值或占位符
    _v = _get(values, "Drag area")
    if _v in (None, ''):
        parts.append("用于计算由大气阻力引起的加速度的面积 = 1.0")
    else:
        parts.append("用于计算由大气阻力引起的加速度的面积 = " + _one(_v))
    # Ephemeris model：选择量，按文档取值分支
    _v = _get(values, "Ephemeris model")
    if _v is None:
        parts.append("星历模型 = DE405")
    elif _same(_v, "DE405"):
        parts.append("星历模型 = DE405")
    elif _same(_v, "DE421"):
        parts.append("星历模型 = DE421")
    elif _same(_v, "DE423"):
        parts.append("星历模型 = DE423")
    elif _same(_v, "DE430"):
        parts.append("星历模型 = DE430")
    elif _same(_v, "DE432t"):
        parts.append("星历模型 = DE432t")
    else:
        parts.append("星历模型 = " + _one(_v))
    # Limit ephemerides date range：开关量，if/else 分支
    _v = _get(values, "Limit ephemerides date range")
    if _v is None:
        parts.append("用于启用星历数据范围起始和结束的选项 = 关")
    elif _on(_v):
        parts.append("用于启用星历数据范围起始和结束的选项 = 开")
    else:
        parts.append("用于启用星历数据范围起始和结束的选项 = 关")
    # Start date (JD)：选择量，按文档取值分支
    _v = _get(values, "Start date (JD)")
    if _v is None:
        parts.append("星历日期范围的起始日期 juliandate(2020, 1 = 1)")
    elif _same(_v, "1)"):
        parts.append("星历日期范围的起始日期 juliandate(2020, 1 = 1)")
    elif _same(_v, "Julian date"):
        parts.append("星历日期范围的起始日期 juliandate(2020, 1 = Julian date")
    else:
        parts.append("星历日期范围的起始日期 juliandate(2020, 1 = " + _one(_v))
    # End date (JD)：选择量，按文档取值分支
    _v = _get(values, "End date (JD)")
    if _v is None:
        parts.append("星历日期范围的结束日期 juliandate(2050, 1 = 1)")
    elif _same(_v, "1)"):
        parts.append("星历日期范围的结束日期 juliandate(2050, 1 = 1)")
    elif _same(_v, "Julian date"):
        parts.append("星历日期范围的结束日期 juliandate(2050, 1 = Julian date")
    else:
        parts.append("星历日期范围的结束日期 juliandate(2050, 1 = " + _one(_v))
    # Include third body gravity：开关量，if/else 分支
    _v = _get(values, "Include third body gravity")
    if _v is None:
        parts.append("由第三体引力引起的加速度 = 关")
    elif _on(_v):
        parts.append("由第三体引力引起的加速度 = 开")
    else:
        parts.append("由第三体引力引起的加速度 = 关")
    # Sun：开关量，if/else 分支
    _v = _get(values, "Sun")
    if _v is None:
        parts.append("包括由太阳引起的引力加速度 = 开")
    elif _on(_v):
        parts.append("包括由太阳引起的引力加速度 = 开")
    else:
        parts.append("包括由太阳引起的引力加速度 = 关")
    # Sun gravity model：选择量，按文档取值分支
    _v = _get(values, "Sun gravity model")
    if _v is None:
        parts.append("太阳的第三体引力模型 = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("太阳的第三体引力模型 = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("太阳的第三体引力模型 = Oblate ellipsoid (J2)")
    else:
        parts.append("太阳的第三体引力模型 = " + _one(_v))
    # Mercury：开关量，if/else 分支
    _v = _get(values, "Mercury")
    if _v is None:
        parts.append("包括由水星引起的引力加速度 = 关")
    elif _on(_v):
        parts.append("包括由水星引起的引力加速度 = 开")
    else:
        parts.append("包括由水星引起的引力加速度 = 关")
    # Mercury gravity model：选择量，按文档取值分支
    _v = _get(values, "Mercury gravity model")
    if _v is None:
        parts.append("水星引力模型 = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("水星引力模型 = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("水星引力模型 = Oblate ellipsoid (J2)")
    else:
        parts.append("水星引力模型 = " + _one(_v))
    # Venus：开关量，if/else 分支
    _v = _get(values, "Venus")
    if _v is None:
        parts.append("包括由金星引起的引力加速度 = 关")
    elif _on(_v):
        parts.append("包括由金星引起的引力加速度 = 开")
    else:
        parts.append("包括由金星引起的引力加速度 = 关")
    # Venus gravity model：选择量，按文档取值分支
    _v = _get(values, "Venus gravity model")
    if _v is None:
        parts.append("金星引力模型 = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("金星引力模型 = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("金星引力模型 = Oblate ellipsoid (J2)")
    else:
        parts.append("金星引力模型 = " + _one(_v))
    # Earth：开关量，if/else 分支
    _v = _get(values, "Earth")
    if _v is None:
        parts.append("包括由地球引起的引力加速度 = 开")
    elif _on(_v):
        parts.append("包括由地球引起的引力加速度 = 开")
    else:
        parts.append("包括由地球引起的引力加速度 = 关")
    # Earth gravity model：选择量，按文档取值分支
    _v = _get(values, "Earth gravity model")
    if _v is None:
        parts.append("地球引力模型 = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("地球引力模型 = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("地球引力模型 = Oblate ellipsoid (J2)")
    elif _same(_v, "Spherical harmonics"):
        parts.append("地球引力模型 = Spherical harmonics")
    else:
        parts.append("地球引力模型 = " + _one(_v))
    # Moon：开关量，if/else 分支
    _v = _get(values, "Moon")
    if _v is None:
        parts.append("包括由月球引起的引力加速度 = 开")
    elif _on(_v):
        parts.append("包括由月球引起的引力加速度 = 开")
    else:
        parts.append("包括由月球引起的引力加速度 = 关")
    # Moon gravity model：选择量，按文档取值分支
    _v = _get(values, "Moon gravity model")
    if _v is None:
        parts.append("月球引力模型 = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("月球引力模型 = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("月球引力模型 = Oblate ellipsoid (J2)")
    elif _same(_v, "Spherical harmonics"):
        parts.append("月球引力模型 = Spherical harmonics")
    else:
        parts.append("月球引力模型 = " + _one(_v))
    # Mars：开关量，if/else 分支
    _v = _get(values, "Mars")
    if _v is None:
        parts.append("包括由火星引起的引力加速度 = 关")
    elif _on(_v):
        parts.append("包括由火星引起的引力加速度 = 开")
    else:
        parts.append("包括由火星引起的引力加速度 = 关")
    # Mars gravity model：选择量，按文档取值分支
    _v = _get(values, "Mars gravity model")
    if _v is None:
        parts.append("火星引力模型 = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("火星引力模型 = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("火星引力模型 = Oblate ellipsoid (J2)")
    elif _same(_v, "Spherical harmonics"):
        parts.append("火星引力模型 = Spherical harmonics")
    else:
        parts.append("火星引力模型 = " + _one(_v))
    # Jupiter：开关量，if/else 分支
    _v = _get(values, "Jupiter")
    if _v is None:
        parts.append("包括由木星引起的引力加速度 = 关")
    elif _on(_v):
        parts.append("包括由木星引起的引力加速度 = 开")
    else:
        parts.append("包括由木星引起的引力加速度 = 关")
    # Jupiter gravity model：选择量，按文档取值分支
    _v = _get(values, "Jupiter gravity model")
    if _v is None:
        parts.append("木星引力模型 = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("木星引力模型 = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("木星引力模型 = Oblate ellipsoid (J2)")
    else:
        parts.append("木星引力模型 = " + _one(_v))
    # Saturn：开关量，if/else 分支
    _v = _get(values, "Saturn")
    if _v is None:
        parts.append("包括由土星引起的引力加速度 = 关")
    elif _on(_v):
        parts.append("包括由土星引起的引力加速度 = 开")
    else:
        parts.append("包括由土星引起的引力加速度 = 关")
    # Saturn gravity model：选择量，按文档取值分支
    _v = _get(values, "Saturn gravity model")
    if _v is None:
        parts.append("土星引力模型 = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("土星引力模型 = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("土星引力模型 = Oblate ellipsoid (J2)")
    else:
        parts.append("土星引力模型 = " + _one(_v))
    # Uranus：开关量，if/else 分支
    _v = _get(values, "Uranus")
    if _v is None:
        parts.append("包括由天王星引起的引力加速度 = 关")
    elif _on(_v):
        parts.append("包括由天王星引起的引力加速度 = 开")
    else:
        parts.append("包括由天王星引起的引力加速度 = 关")
    # Uranus gravity model：选择量，按文档取值分支
    _v = _get(values, "Uranus gravity model")
    if _v is None:
        parts.append("Uranus gravity model = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Uranus gravity model = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Uranus gravity model = Oblate ellipsoid (J2)")
    else:
        parts.append("Uranus gravity model = " + _one(_v))
    # Neptune：开关量，if/else 分支
    _v = _get(values, "Neptune")
    if _v is None:
        parts.append("Include gravitational acceleration due to Neptune = 关")
    elif _on(_v):
        parts.append("Include gravitational acceleration due to Neptune = 开")
    else:
        parts.append("Include gravitational acceleration due to Neptune = 关")
    # Neptune gravity model：选择量，按文档取值分支
    _v = _get(values, "Neptune gravity model")
    if _v is None:
        parts.append("Neptune gravity model = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Neptune gravity model = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Neptune gravity model = Oblate ellipsoid (J2)")
    else:
        parts.append("Neptune gravity model = " + _one(_v))
    # Pluto：开关量，if/else 分支
    _v = _get(values, "Pluto")
    if _v is None:
        parts.append("Include gravitational acceleration due to Pluto = 关")
    elif _on(_v):
        parts.append("Include gravitational acceleration due to Pluto = 开")
    else:
        parts.append("Include gravitational acceleration due to Pluto = 关")
    # Pluto gravity model：选择量，按文档取值分支
    _v = _get(values, "Pluto gravity model")
    if _v is None:
        parts.append("Pluto gravity model = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Pluto gravity model = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Pluto gravity model = Oblate ellipsoid (J2)")
    else:
        parts.append("Pluto gravity model = " + _one(_v))
    # Custom：开关量，if/else 分支
    _v = _get(values, "Custom")
    if _v is None:
        parts.append("Include gravitational acceleration due to custom planet = 关")
    elif _on(_v):
        parts.append("Include gravitational acceleration due to custom planet = 开")
    else:
        parts.append("Include gravitational acceleration due to custom planet = 关")
    # Custom gravity model：选择量，按文档取值分支
    _v = _get(values, "Custom gravity model")
    if _v is None:
        parts.append("Custom gravity model = Point-mass")
    elif _same(_v, "Point-mass"):
        parts.append("Custom gravity model = Point-mass")
    elif _same(_v, "Oblate ellipsoid (J2)"):
        parts.append("Custom gravity model = Oblate ellipsoid (J2)")
    elif _same(_v, "Spherical harmonics"):
        parts.append("Custom gravity model = Spherical harmonics")
    else:
        parts.append("Custom gravity model = " + _one(_v))
    # Gravitational parameter (m^3/s^2)：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravitational parameter (m^3/s^2)")
    if _v in (None, ''):
        parts.append("Custom gravitational acceleration = 42.828314258067e12")
    else:
        parts.append("Custom gravitational acceleration = " + _one(_v))
    # Include solar radiation pressure (SRP)：开关量，if/else 分支
    _v = _get(values, "Include solar radiation pressure (SRP)")
    if _v is None:
        parts.append("由太阳辐射压引起的加速度 = 关")
    elif _on(_v):
        parts.append("由太阳辐射压引起的加速度 = 开")
    else:
        parts.append("由太阳辐射压引起的加速度 = 关")
    # Eclipse fraction source：选择量，按文档取值分支
    _v = _get(values, "Eclipse fraction source")
    if _v is None:
        parts.append("Source of eclipse fraction = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Source of eclipse fraction = Dialog")
    elif _same(_v, "Port"):
        parts.append("Source of eclipse fraction = Port")
    else:
        parts.append("Source of eclipse fraction = " + _one(_v))
    # Shadow model：选择量，按文档取值分支
    _v = _get(values, "Shadow model")
    if _v is None:
        parts.append("Shadow model = Dual cone")
    elif _same(_v, "Dual cone"):
        parts.append("Shadow model = Dual cone")
    elif _same(_v, "Cylindrical"):
        parts.append("Shadow model = Cylindrical")
    else:
        parts.append("Shadow model = " + _one(_v))
    # Include Earth：开关量，if/else 分支
    _v = _get(values, "Include Earth")
    if _v is None:
        parts.append("包含 Earth 的选项 = 开")
    elif _on(_v):
        parts.append("包含 Earth 的选项 = 开")
    else:
        parts.append("包含 Earth 的选项 = 关")
    # Include Moon：开关量，if/else 分支
    _v = _get(values, "Include Moon")
    if _v is None:
        parts.append("包含 Moon 的选项 = 开")
    elif _on(_v):
        parts.append("包含 Moon 的选项 = 开")
    else:
        parts.append("包含 Moon 的选项 = 关")
    # Reflectivity coefficient source：选择量，按文档取值分支
    _v = _get(values, "Reflectivity coefficient source")
    if _v is None:
        parts.append("Source for spacecraft coefficient of reflectivity = 'Dialog'")
    elif _same(_v, "'Dialog'"):
        parts.append("Source for spacecraft coefficient of reflectivity = 'Dialog'")
    elif _same(_v, "'Port'"):
        parts.append("Source for spacecraft coefficient of reflectivity = 'Port'")
    else:
        parts.append("Source for spacecraft coefficient of reflectivity = " + _one(_v))
    # Reflectivity coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Reflectivity coefficient")
    if _v in (None, ''):
        parts.append("Spacecraft coefficient of reflectivity = 1.8")
    else:
        parts.append("Spacecraft coefficient of reflectivity = " + _one(_v))
    # SRP area source：选择量，按文档取值分支
    _v = _get(values, "SRP area source")
    if _v is None:
        parts.append("Source for spacecraft solar radiation pressure area = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Source for spacecraft solar radiation pressure area = Dialog")
    elif _same(_v, "Port"):
        parts.append("Source for spacecraft solar radiation pressure area = Port")
    else:
        parts.append("Source for spacecraft solar radiation pressure area = " + _one(_v))
    # SRP area：要填值或数据，取实例值或占位符
    _v = _get(values, "SRP area")
    if _v in (None, ''):
        parts.append("Cross section area of the spacecraft seen by the = Sun 1.0")
    else:
        parts.append("Cross section area of the spacecraft seen by the = " + _one(_v))
    # Solar flux pressure (W*s/m^3)：要填值或数据，取实例值或占位符
    _v = _get(values, "Solar flux pressure (W*s/m^3)")
    if _v in (None, ''):
        parts.append("Spacecraft solar flux pressure = 4.5344321e-6")
    else:
        parts.append("Spacecraft solar flux pressure = " + _one(_v))
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("参数和端口单位 Metric = (m/s)")
    elif _same(_v, "(m/s)"):
        parts.append("参数和端口单位 Metric = (m/s)")
    elif _same(_v, "Metric (km/s)"):
        parts.append("参数和端口单位 Metric = Metric (km/s)")
    elif _same(_v, "Metric (km/h)"):
        parts.append("参数和端口单位 Metric = Metric (km/h)")
    elif _same(_v, "English (ft/s)"):
        parts.append("参数和端口单位 Metric = English (ft/s)")
    elif _same(_v, "English (kts)"):
        parts.append("参数和端口单位 Metric = English (kts)")
    else:
        parts.append("参数和端口单位 Metric = " + _one(_v))
    # Angle units：选择量，按文档取值分支
    _v = _get(values, "Angle units")
    if _v is None:
        parts.append("角度单位 = Degrees")
    elif _same(_v, "Degrees"):
        parts.append("角度单位 = Degrees")
    elif _same(_v, "Radians"):
        parts.append("角度单位 = Radians")
    else:
        parts.append("角度单位 = " + _one(_v))
    # Time format：选择量，按文档取值分支
    _v = _get(values, "Time format")
    if _v is None:
        parts.append("开始日期和时间输出的时间格式 = Julian date")
    elif _same(_v, "Julian date"):
        parts.append("开始日期和时间输出的时间格式 = Julian date")
    elif _same(_v, "Gregorian"):
        parts.append("开始日期和时间输出的时间格式 = Gregorian")
    else:
        parts.append("开始日期和时间输出的时间格式 = " + _one(_v))

