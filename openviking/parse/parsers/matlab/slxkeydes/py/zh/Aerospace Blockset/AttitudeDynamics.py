# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Attitude_Dynamics.md
"""块描述：AttitudeDynamics（Aerospace Blockset，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "AttitudeDynamics"
TITLE = "Attitude Dynamics"
TOOLBOX = "Aerospace Blockset"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Attitude_Dynamics.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对一个或多个航天器的姿态动力学进行建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Attitude Dynamics 模块使用数值积分对航天器的旋转动力学进行建模。该模块使用提供的位置和速度状态，计算一个或多个航天器随时间的姿态和角速度。为获得最准确的结果，请使用具有低容差设置（小于 1e-8）的变步长求解器。要在精度与速度之间进行权衡，请根据任务需求使用较大的容差。 有关 Attitude Dynamics 模块使用的坐标系以及平移和旋转动力学的详细信息，请参阅“算法”部分。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "航天器位置 3-element vector | numSat -by-3 array"),
    ("V", "input", "速度 3-element vector | numSat -by-3 array"),
    ("M b", "input", "外部力矩 3-element vector | numSat -by-3 array"),
    ("dm/dt", "input", "质量变化率 scalar | 1D array of size numSat"),
    ("m", "input", "航天器质量 scalar | 1D array of size numSat"),
    ("I", "input", "航天器惯性张量 3-by-3 array | 3-by-3-by- numSat array"),
    ("dI/dt", "input", "惯性张量矩阵变化率 3-by-3 array | 3-by-3-by- numSat array"),
    ("V re", "input", "相对速度 3-element vector | numSat -by-3 array"),
    ("φθψ", "input", "月球天平动角 3-element vector"),
    ("αδW", "input", "赤经、赤纬和旋转角 3-element vector"),
    ("q body2icrf", "output", "航天器姿态四元数 4-element quaternion | numSat -by-4 array"),
    ("DCM", "output", "航天器姿态方向余弦矩阵 3-by-3 array | numSat -by-3-by-3 array"),
    ("R1,R2,R3", "output", "航天器姿态欧拉角 3-element vector | numSat -by-3 array"),
    ("ω", "output", "航天器角速率 3-element vector | numSat -by-3 array"),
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
    ("Input body moments", "Input body moments", "启用外部力矩的选项", "toggle", "on"),
    ("State vector coordinate frame", "State vector coordinate frame", "位置和速度状态端口坐标系", "choice", "ICRF"),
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
    ("Attitude reference coordinate frame", "Attitude reference coordinate frame", "姿态和角速率坐标系", "choice", "ICRF"),
    ("Attitude representation", "Attitude representation", "方向格式", "choice", "Quaternion"),
    ("Initial body attitude", "Initial body attitude", "航天器初始姿态", "value", "[1, 0, 0, 0]"),
    ("Angle rotation order", "Angle rotation order", "角度旋转顺序", "value", "ZYX"),
    ("Initial body angular rates PQR", "Initial body angular rates PQR", "初始体固连角速率", "value", "[0, 0, 0]"),
    ("Include gravity gradient torque", "Include gravity gradient torque", "用于启用重力梯度力矩的选项", "toggle", "on"),
    ("Central body", "Central body", "航天器环绕运行的天体", "value", "Earth"),
    ("Rotational rate", "Rotational rate", "旋转速率", "value", "4.06124975e-3"),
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
    ("Equatorial radius", "Equatorial radius", "赤道半径", "value", "3396200"),
    ("Flattening", "Flattening", "行星扁率", "value", "0.00589"),
    ("Gravitational parameter", "Gravitational parameter", "引力参数", "value", "4.305e13"),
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
    # Input body moments：开关量，if/else 分支
    _v = _get(values, "Input body moments")
    if _v is None:
        parts.append("启用外部力矩的选项 = 开")
    elif _on(_v):
        parts.append("启用外部力矩的选项 = 开")
    else:
        parts.append("启用外部力矩的选项 = 关")
    # State vector coordinate frame：选择量，按文档取值分支
    _v = _get(values, "State vector coordinate frame")
    if _v is None:
        parts.append("位置和速度状态端口坐标系 = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("位置和速度状态端口坐标系 = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("位置和速度状态端口坐标系 = Fixed-frame")
    else:
        parts.append("位置和速度状态端口坐标系 = " + _one(_v))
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
    # Rotational rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotational rate")
    if _v in (None, ''):
        parts.append("旋转速率 = 4.06124975e-3")
    else:
        parts.append("旋转速率 = " + _one(_v))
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
    elif _same(_v, "MAT-file"):
        parts.append("地球定向数据 = MAT-file")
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
        parts.append("赤道半径 = 3396200")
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

