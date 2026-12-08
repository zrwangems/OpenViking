# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Line_of_Sight_Access.md
"""块描述：LineOfSightAccess（Aerospace Blockset，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "LineOfSightAccess"
TITLE = "Line of Sight Access"
TOOLBOX = "Aerospace Blockset"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Spacecraft/Spacecraft Dynamics/Line_of_Sight_Access.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "确定一个或多个源位置与一个或多个目标位置之间是否存在视线（LOS）访问"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Line of Sight Access 模块确定在当前时间步，从一个或多个源位置到一个或多个目标位置之间是否存在视线（LOS）访问。 Line of Sight Access 模块允许你相对于不同的中心天体定义源和目标。不能为源和目标 Central body 参数设置相同的中心天体。如果要对源和目标使用相同的中心天体，请在 Target 选项卡中选中 Use same central body as Source 参数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("T JD", "input", "儒略日 scalar"),
    ("T0 JD", "input", "儒略日历元 scalar"),
    ("ΔT JD", "input", "相对于 T0 JD 的经过儒略时间 scalar"),
    ("Src position", "input", "源位置 3-element vector | 4-element vector | M -by-3 array | M -by-4 array"),
    ("Src attitude", "input", "源姿态 3-element vector | M -by-3 array"),
    ("Src FOV orientation", "input", "源视场朝向 4-element vector | 3-element vector"),
    ("Tgt position", "input", "目标位置 3-element vector | M -by-3 array"),
    ("Tgt attitude", "input", "目标姿态 3-element vector | M -by-3 array"),
    ("Tgt FOV orientation", "input", "目标视场朝向 4-element vector | 3-element vector"),
    ("R ss bary, cb", "input", "自定义中心天体位置 3-by-1 array"),
    ("φθψ", "input", "月球天平动角 3-element vector"),
    ("Access", "output", "总组合视线访问状态 0 (false) | 1 (true)"),
    ("Access source CB", "output", "源中心天体的视线访问状态 0 (false) | 1 (true)"),
    ("Access Earth/Moon", "output", "地球或月球的视线访问状态 0 (false) | 1 (true)"),
    ("Access target CB", "output", "目标中心天体的视线访问状态 0 (false) | 1 (true)"),
    ("Access Src FOV", "output", "源视场的从源到目标视线访问状态 0 (false) | 1 (true)"),
    ("Access Tgt FOV", "output", "目标视场的从源到目标视线访问状态 0 (false) | 1 (true)"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "参数和端口单位 Metric", "choice", "(m)"),
    ("Time source", "Time source", "Time source method", "choice", "Dialog"),
    ("Start date/time (JD)", "Start date/time (JD)", "仿真的初始开始日期和时间 juliandate(2020, 1", "value", "1)"),
    ("Access calculation type", "Access calculation type", "控制访问类型的方法", "choice", "Cumulative"),
    ("Output access status for each occulting body", "Output access status for each occulting body", "为每个掩星体输出访问状态", "toggle", "off"),
    ("Ephemeris model", "Ephemeris model", "星历模型", "choice", "DE405"),
    ("Limit ephemerides date range", "Limit ephemerides date range", "用于启用星历数据范围起始和结束的选项", "toggle", "on"),
    ("Start date (JD)", "Start date (JD)", "星历日期范围的起始日期 juliandate(2020, 1", "choice", "1)"),
    ("End date (JD)", "End date (JD)", "星历日期范围的结束日期 juliandate(2035, 1", "choice", "1)"),
    ("Action for out-of-range input", "Action for out-of-range input", "超出范围时的模块行为", "choice", "Warning"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "启用过零检测", "toggle", "off"),
    ("Central body", "Central body", "用于源位置的天体中心天体", "value", "Earth"),
    ("Include Moon", "Include Moon", "包含 Moon 的选项", "toggle", "off"),
    ("Include Earth", "Include Earth", "包含 Earth 的选项", "toggle", "off"),
    ("Position coordinate frame", "Position coordinate frame", "位置坐标系", "choice", "ICRF"),
    ("Minimum elevation angle (deg)", "Minimum elevation angle (deg)", "最小仰角", "value", "0"),
    ("Input Moon libration angles", "Input Moon libration angles", "月球天平动", "toggle", "off"),
    ("Use Earth orientation parameters (EOPs)", "Use Earth orientation parameters (EOPs)", "用于使用地球定向参数的选项", "toggle", "on"),
    ("IERS EOP data file", "IERS EOP data file", "地球定向数据", "choice", "aeroiersdata.mat"),
    ("Equatorial radius", "Equatorial radius", "自定义赤道半径", "value", "3.3962e6"),
    ("Use field of view (FOV)", "Use field of view (FOV)", "用于指定视场的选项", "toggle", "off"),
    ("FOV half angle (deg)", "FOV half angle (deg)", "视场半角", "value", "22.5"),
    ("Attitude representation", "Attitude representation", "姿态表示", "choice", "Quaternion"),
    ("FOV orientation source", "FOV orientation source", "视场方向来源方法", "choice", "Dialog"),
    ("FOV orientation", "FOV orientation", "视场方向 4-element", "value", None),
    ("Attitude reference coordinate frame", "Attitude reference coordinate frame", "姿态参考坐标系", "choice", "ICRF"),
    ("Angle rotation order", "Angle rotation order", "角度旋转顺序", "value", "ZYX"),
    ("Use same central body as Source", "Use same central body as Source", "用于使用与为源天体指定的相同中心天体的选项", "toggle", "on"),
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
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("参数和端口单位 Metric = (m)")
    elif _same(_v, "(m)"):
        parts.append("参数和端口单位 Metric = (m)")
    elif _same(_v, "Metric (km)"):
        parts.append("参数和端口单位 Metric = Metric (km)")
    elif _same(_v, "English (ft)"):
        parts.append("参数和端口单位 Metric = English (ft)")
    elif _same(_v, "English (M)"):
        parts.append("参数和端口单位 Metric = English (M)")
    else:
        parts.append("参数和端口单位 Metric = " + _one(_v))
    # Time source：选择量，按文档取值分支
    _v = _get(values, "Time source")
    if _v is None:
        parts.append("Time source method = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Time source method = Dialog")
    elif _same(_v, "Port (Julian date)"):
        parts.append("Time source method = Port (Julian date)")
    elif _same(_v, "Port (T0 and elapsed Julian time)"):
        parts.append("Time source method = Port (T0 and elapsed Julian time)")
    else:
        parts.append("Time source method = " + _one(_v))
    # Start date/time (JD)：要填值或数据，取实例值或占位符
    _v = _get(values, "Start date/time (JD)")
    if _v in (None, ''):
        parts.append("仿真的初始开始日期和时间 juliandate(2020, 1 = 1)")
    else:
        parts.append("仿真的初始开始日期和时间 juliandate(2020, 1 = " + _one(_v))
    # Access calculation type：选择量，按文档取值分支
    _v = _get(values, "Access calculation type")
    if _v is None:
        parts.append("控制访问类型的方法 = Cumulative")
    elif _same(_v, "Cumulative"):
        parts.append("控制访问类型的方法 = Cumulative")
    elif _same(_v, "Element-wise"):
        parts.append("控制访问类型的方法 = Element-wise")
    else:
        parts.append("控制访问类型的方法 = " + _one(_v))
    # Output access status for each occulting body：开关量，if/else 分支
    _v = _get(values, "Output access status for each occulting body")
    if _v is None:
        parts.append("为每个掩星体输出访问状态 = 关")
    elif _on(_v):
        parts.append("为每个掩星体输出访问状态 = 开")
    else:
        parts.append("为每个掩星体输出访问状态 = 关")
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
        parts.append("用于启用星历数据范围起始和结束的选项 = 开")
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
        parts.append("星历日期范围的结束日期 juliandate(2035, 1 = 1)")
    elif _same(_v, "1)"):
        parts.append("星历日期范围的结束日期 juliandate(2035, 1 = 1)")
    elif _same(_v, "Julian date"):
        parts.append("星历日期范围的结束日期 juliandate(2035, 1 = Julian date")
    else:
        parts.append("星历日期范围的结束日期 juliandate(2035, 1 = " + _one(_v))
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
    # Enable zero-crossing detection：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("启用过零检测 = 关")
    elif _on(_v):
        parts.append("启用过零检测 = 开")
    else:
        parts.append("启用过零检测 = 关")
    # Central body：要填值或数据，取实例值或占位符
    _v = _get(values, "Central body")
    if _v in (None, ''):
        parts.append("用于源位置的天体中心天体 = Earth")
    else:
        parts.append("用于源位置的天体中心天体 = " + _one(_v))
    # Include Moon：开关量，if/else 分支
    _v = _get(values, "Include Moon")
    if _v is None:
        parts.append("包含 Moon 的选项 = 关")
    elif _on(_v):
        parts.append("包含 Moon 的选项 = 开")
    else:
        parts.append("包含 Moon 的选项 = 关")
    # Include Earth：开关量，if/else 分支
    _v = _get(values, "Include Earth")
    if _v is None:
        parts.append("包含 Earth 的选项 = 关")
    elif _on(_v):
        parts.append("包含 Earth 的选项 = 开")
    else:
        parts.append("包含 Earth 的选项 = 关")
    # Position coordinate frame：选择量，按文档取值分支
    _v = _get(values, "Position coordinate frame")
    if _v is None:
        parts.append("位置坐标系 = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("位置坐标系 = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("位置坐标系 = Fixed-frame")
    elif _same(_v, "Latitude, Longitude, Altitude"):
        parts.append("位置坐标系 = Latitude, Longitude, Altitude")
    else:
        parts.append("位置坐标系 = " + _one(_v))
    # Minimum elevation angle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum elevation angle (deg)")
    if _v in (None, ''):
        parts.append("最小仰角 = 0")
    else:
        parts.append("最小仰角 = " + _one(_v))
    # Input Moon libration angles：开关量，if/else 分支
    _v = _get(values, "Input Moon libration angles")
    if _v is None:
        parts.append("月球天平动 = 关")
    elif _on(_v):
        parts.append("月球天平动 = 开")
    else:
        parts.append("月球天平动 = 关")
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
    # Equatorial radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Equatorial radius")
    if _v in (None, ''):
        parts.append("自定义赤道半径 = 3.3962e6")
    else:
        parts.append("自定义赤道半径 = " + _one(_v))
    # Use field of view (FOV)：开关量，if/else 分支
    _v = _get(values, "Use field of view (FOV)")
    if _v is None:
        parts.append("用于指定视场的选项 = 关")
    elif _on(_v):
        parts.append("用于指定视场的选项 = 开")
    else:
        parts.append("用于指定视场的选项 = 关")
    # FOV half angle (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "FOV half angle (deg)")
    if _v in (None, ''):
        parts.append("视场半角 = 22.5")
    else:
        parts.append("视场半角 = " + _one(_v))
    # Attitude representation：选择量，按文档取值分支
    _v = _get(values, "Attitude representation")
    if _v is None:
        parts.append("姿态表示 = Quaternion")
    elif _same(_v, "Quaternion"):
        parts.append("姿态表示 = Quaternion")
    elif _same(_v, "Euler angles"):
        parts.append("姿态表示 = Euler angles")
    else:
        parts.append("姿态表示 = " + _one(_v))
    # FOV orientation source：选择量，按文档取值分支
    _v = _get(values, "FOV orientation source")
    if _v is None:
        parts.append("视场方向来源方法 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("视场方向来源方法 = Dialog")
    elif _same(_v, "Port"):
        parts.append("视场方向来源方法 = Port")
    else:
        parts.append("视场方向来源方法 = " + _one(_v))
    # FOV orientation：要填值或数据，取实例值或占位符
    _v = _get(values, "FOV orientation")
    if _v not in (None, ''):
        parts.append("视场方向 4-element = " + _one(_v))
    # Attitude reference coordinate frame：选择量，按文档取值分支
    _v = _get(values, "Attitude reference coordinate frame")
    if _v is None:
        parts.append("姿态参考坐标系 = ICRF")
    elif _same(_v, "ICRF"):
        parts.append("姿态参考坐标系 = ICRF")
    elif _same(_v, "Fixed-frame"):
        parts.append("姿态参考坐标系 = Fixed-frame")
    elif _same(_v, "NED"):
        parts.append("姿态参考坐标系 = NED")
    else:
        parts.append("姿态参考坐标系 = " + _one(_v))
    # Angle rotation order：要填值或数据，取实例值或占位符
    _v = _get(values, "Angle rotation order")
    if _v in (None, ''):
        parts.append("角度旋转顺序 = ZYX")
    else:
        parts.append("角度旋转顺序 = " + _one(_v))
    # Use same central body as Source：开关量，if/else 分支
    _v = _get(values, "Use same central body as Source")
    if _v is None:
        parts.append("用于使用与为源天体指定的相同中心天体的选项 = 开")
    elif _on(_v):
        parts.append("用于使用与为源天体指定的相同中心天体的选项 = 开")
    else:
        parts.append("用于使用与为源天体指定的相同中心天体的选项 = 关")

