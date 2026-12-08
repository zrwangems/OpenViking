# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Navigation Toolbox/Control Algorithms/Timed_Elastic_Band_TEB.md
"""块描述：nav.slalgs.internal.TimedElasticBand（Navigation Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "nav.slalgs.internal.TimedElasticBand"
TITLE = "Timed Elastic Band (TEB)"
TOOLBOX = "Navigation Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Navigation Toolbox/Control Algorithms/Timed_Elastic_Band_TEB.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "规划路径以避开障碍物并生成时间最优轨迹"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Timed Elastic Band (TEB) 模块计算一条避开障碍物的可行路径，同时引导车辆朝向指定的参考路径。该参考路径通常使用 plannerRRTStar 等全局路径规划器计算。 该局部路径规划器在优化行驶时间的同时平滑路径，并与全局规划器已知或未知的障碍物保持安全距离。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Pose", "input", "机器人当前位姿 three-element vector of form [ x y theta ]"),
    ("Vel", "input", "机器人当前速度 two-element vector of form [ v w ]"),
    ("MapInfo", "input", "局部地图信息 bus"),
    ("RefPath", "input", "要跟随的参考路径 N -by-3 matrix"),
    ("MaxVel", "input", "线速度和角速度的最大限值 [0.8, 1.6] | two-element positive vector"),
    ("MaxRevVel", "input", "反向运动的最大速度 NaN | positive scalar"),
    ("MaxAccel", "input", "线加速度和角加速度的最大限值 [2.4, 4.8] | two-element positive vector"),
    ("MinTurnRad", "input", "车辆在优化路径上的最小转弯半径 0 | nonnegative scalar"),
    ("TimeWeight", "input", "时间权重 10 | positive scalar"),
    ("SmoothWeight", "input", "平滑运动权重 1000 | positive scalar"),
    ("ObstWeight", "input", "与障碍物保持安全距离的权重 50 | positive scalar"),
    ("ObstMargin", "input", "机器人与障碍物之间的安全距离 0.5 | positive scalar"),
    ("NumIter", "input", "优化轨迹的迭代次数 2 | positive integer"),
    ("LookAheadTime", "input", "前视时间 5 | positive scalar"),
    ("GoalTol", "input", "目标位姿周围的容差 [0.1,0.1,0.1] | three-element column vector"),
    ("RefDelTime", "input", "参考时间增量 0.3 | positive scalar"),
    ("VelCmds", "output", "速度命令 N -by-2 matrix"),
    ("Timestamps", "output", "与速度命令对应的时间戳 N -element column vector"),
    ("OptPath", "output", "优化后的路径 N -by-3 matrix"),
    ("SolnInfo", "output", "额外信息 bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Sample time (s)", "Sample time (s)", "控制器的采样时间", "value", "1"),
    ("Specify lookahead time using input port", "Specify lookahead time using input port", "为前瞻时间添加输入端口", "toggle", "off"),
    ("Lookahead time (s)", "Lookahead time (s)", "前视时间", "value", "5"),
    ("Specify goal tolerance using input port", "Specify goal tolerance using input port", "为目标容差添加输入端口", "toggle", "off"),
    ("Goal tolerance ([m m rad])", "Goal tolerance ([m m rad])", "目标位姿周围的容差", "value", "[0.1, 0.1, 0.1]"),
    ("Shape", "Shape", "机器人形状", "choice", "Rectangle"),
    ("Dimension ([m m])", "Dimension ([m m])", "机器人尺寸", "value", "[1, 0.67]"),
    ("Fixed transform ([m m rad])", "Fixed transform ([m m rad])", "变换矩阵", "value", "se2"),
    ("Specify obstacle safety margin using input port", "Specify obstacle safety margin using input port", "为障碍物安全裕量添加输入端口", "toggle", "off"),
    ("Obstacle safety margin (m)", "Obstacle safety margin (m)", "机器人与障碍物之间的安全距离", "value", "0.5"),
    ("Specify max velocity using input port", "Specify max velocity using input port", "为最大速度添加输入端口", "toggle", "off"),
    ("Maximum velocity ([m/s rad/s])", "Maximum velocity ([m/s rad/s])", "线速度和角速度的最大限值", "value", "[0.8, 1.6]"),
    ("Specify max reverse velocity using input port", "Specify max reverse velocity using input port", "为最大倒车速度添加输入端口", "toggle", "off"),
    ("Maximum reverse velocity (m/s)", "Maximum reverse velocity (m/s)", "反向运动的最大速度", "value", "NaN"),
    ("Specify max acceleration using input port", "Specify max acceleration using input port", "为最大加速度添加输入端口", "toggle", "off"),
    ("Maximum acceleration ([m/s^2 rad/s^2])", "Maximum acceleration ([m/s^2 rad/s^2])", "线加速度和角加速度的最大限值", "value", "[2.4,4.8]"),
    ("Specify min turning radius using input port", "Specify min turning radius using input port", "为最小转弯半径添加输入端口", "toggle", "off"),
    ("Minimum turning radius (m)", "Minimum turning radius (m)", "车辆在优化路径上的最小转弯半径", "value", "0"),
    ("Specify reference delta time using input port", "Specify reference delta time using input port", "为参考时间增量添加输入端口", "toggle", "off"),
    ("Reference delta time (s)", "Reference delta time (s)", "参考时间增量", "value", "0.3"),
    ("Specify number of iterations using input port", "Specify number of iterations using input port", "添加用于迭代次数的输入端口", "toggle", "off"),
    ("Number of iterations", "Number of iterations", "优化轨迹的迭代次数", "value", "2"),
    ("Specify time weight using input port", "Specify time weight using input port", "添加时间权重的输入端口", "toggle", "off"),
    ("Time weight", "Time weight", "时间代价函数权重", "value", "10"),
    ("Specify smoothness weight using input port", "Specify smoothness weight using input port", "添加平滑度权重的输入端口", "toggle", "off"),
    ("Smoothness weight", "Smoothness weight", "平滑运动权重", "value", "1000"),
    ("Specify obstacle weight using input port", "Specify obstacle weight using input port", "添加障碍物权重的输入端口", "toggle", "off"),
    ("Obstacle weight", "Obstacle weight", "与障碍物保持安全距离的权重", "value", "50"),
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
    # Sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (s)")
    if _v in (None, ''):
        parts.append("控制器的采样时间 = 1")
    else:
        parts.append("控制器的采样时间 = " + _one(_v))
    # Specify lookahead time using input port：开关量，if/else 分支
    _v = _get(values, "Specify lookahead time using input port")
    if _v is None:
        parts.append("为前瞻时间添加输入端口 = 关")
    elif _on(_v):
        parts.append("为前瞻时间添加输入端口 = 开")
    else:
        parts.append("为前瞻时间添加输入端口 = 关")
    # Lookahead time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lookahead time (s)")
    if _v in (None, ''):
        parts.append("前视时间 = 5")
    else:
        parts.append("前视时间 = " + _one(_v))
    # Specify goal tolerance using input port：开关量，if/else 分支
    _v = _get(values, "Specify goal tolerance using input port")
    if _v is None:
        parts.append("为目标容差添加输入端口 = 关")
    elif _on(_v):
        parts.append("为目标容差添加输入端口 = 开")
    else:
        parts.append("为目标容差添加输入端口 = 关")
    # Goal tolerance ([m m rad])：要填值或数据，取实例值或占位符
    _v = _get(values, "Goal tolerance ([m m rad])")
    if _v in (None, ''):
        parts.append("目标位姿周围的容差 = [0.1, 0.1, 0.1]")
    else:
        parts.append("目标位姿周围的容差 = " + _one(_v))
    # Shape：选择量，按文档取值分支
    _v = _get(values, "Shape")
    if _v is None:
        parts.append("机器人形状 = Rectangle")
    elif _same(_v, "Rectangle"):
        parts.append("机器人形状 = Rectangle")
    elif _same(_v, "Point"):
        parts.append("机器人形状 = Point")
    else:
        parts.append("机器人形状 = " + _one(_v))
    # Dimension ([m m])：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimension ([m m])")
    if _v in (None, ''):
        parts.append("机器人尺寸 = [1, 0.67]")
    else:
        parts.append("机器人尺寸 = " + _one(_v))
    # Fixed transform ([m m rad])：要填值或数据，取实例值或占位符
    _v = _get(values, "Fixed transform ([m m rad])")
    if _v in (None, ''):
        parts.append("变换矩阵 = se2")
    else:
        parts.append("变换矩阵 = " + _one(_v))
    # Specify obstacle safety margin using input port：开关量，if/else 分支
    _v = _get(values, "Specify obstacle safety margin using input port")
    if _v is None:
        parts.append("为障碍物安全裕量添加输入端口 = 关")
    elif _on(_v):
        parts.append("为障碍物安全裕量添加输入端口 = 开")
    else:
        parts.append("为障碍物安全裕量添加输入端口 = 关")
    # Obstacle safety margin (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Obstacle safety margin (m)")
    if _v in (None, ''):
        parts.append("机器人与障碍物之间的安全距离 = 0.5")
    else:
        parts.append("机器人与障碍物之间的安全距离 = " + _one(_v))
    # Specify max velocity using input port：开关量，if/else 分支
    _v = _get(values, "Specify max velocity using input port")
    if _v is None:
        parts.append("为最大速度添加输入端口 = 关")
    elif _on(_v):
        parts.append("为最大速度添加输入端口 = 开")
    else:
        parts.append("为最大速度添加输入端口 = 关")
    # Maximum velocity ([m/s rad/s])：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum velocity ([m/s rad/s])")
    if _v in (None, ''):
        parts.append("线速度和角速度的最大限值 = [0.8, 1.6]")
    else:
        parts.append("线速度和角速度的最大限值 = " + _one(_v))
    # Specify max reverse velocity using input port：开关量，if/else 分支
    _v = _get(values, "Specify max reverse velocity using input port")
    if _v is None:
        parts.append("为最大倒车速度添加输入端口 = 关")
    elif _on(_v):
        parts.append("为最大倒车速度添加输入端口 = 开")
    else:
        parts.append("为最大倒车速度添加输入端口 = 关")
    # Maximum reverse velocity (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum reverse velocity (m/s)")
    if _v in (None, ''):
        parts.append("反向运动的最大速度 = NaN")
    else:
        parts.append("反向运动的最大速度 = " + _one(_v))
    # Specify max acceleration using input port：开关量，if/else 分支
    _v = _get(values, "Specify max acceleration using input port")
    if _v is None:
        parts.append("为最大加速度添加输入端口 = 关")
    elif _on(_v):
        parts.append("为最大加速度添加输入端口 = 开")
    else:
        parts.append("为最大加速度添加输入端口 = 关")
    # Maximum acceleration ([m/s^2 rad/s^2])：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum acceleration ([m/s^2 rad/s^2])")
    if _v in (None, ''):
        parts.append("线加速度和角加速度的最大限值 = [2.4,4.8]")
    else:
        parts.append("线加速度和角加速度的最大限值 = " + _one(_v))
    # Specify min turning radius using input port：开关量，if/else 分支
    _v = _get(values, "Specify min turning radius using input port")
    if _v is None:
        parts.append("为最小转弯半径添加输入端口 = 关")
    elif _on(_v):
        parts.append("为最小转弯半径添加输入端口 = 开")
    else:
        parts.append("为最小转弯半径添加输入端口 = 关")
    # Minimum turning radius (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum turning radius (m)")
    if _v in (None, ''):
        parts.append("车辆在优化路径上的最小转弯半径 = 0")
    else:
        parts.append("车辆在优化路径上的最小转弯半径 = " + _one(_v))
    # Specify reference delta time using input port：开关量，if/else 分支
    _v = _get(values, "Specify reference delta time using input port")
    if _v is None:
        parts.append("为参考时间增量添加输入端口 = 关")
    elif _on(_v):
        parts.append("为参考时间增量添加输入端口 = 开")
    else:
        parts.append("为参考时间增量添加输入端口 = 关")
    # Reference delta time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference delta time (s)")
    if _v in (None, ''):
        parts.append("参考时间增量 = 0.3")
    else:
        parts.append("参考时间增量 = " + _one(_v))
    # Specify number of iterations using input port：开关量，if/else 分支
    _v = _get(values, "Specify number of iterations using input port")
    if _v is None:
        parts.append("添加用于迭代次数的输入端口 = 关")
    elif _on(_v):
        parts.append("添加用于迭代次数的输入端口 = 开")
    else:
        parts.append("添加用于迭代次数的输入端口 = 关")
    # Number of iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of iterations")
    if _v in (None, ''):
        parts.append("优化轨迹的迭代次数 = 2")
    else:
        parts.append("优化轨迹的迭代次数 = " + _one(_v))
    # Specify time weight using input port：开关量，if/else 分支
    _v = _get(values, "Specify time weight using input port")
    if _v is None:
        parts.append("添加时间权重的输入端口 = 关")
    elif _on(_v):
        parts.append("添加时间权重的输入端口 = 开")
    else:
        parts.append("添加时间权重的输入端口 = 关")
    # Time weight：要填值或数据，取实例值或占位符
    _v = _get(values, "Time weight")
    if _v in (None, ''):
        parts.append("时间代价函数权重 = 10")
    else:
        parts.append("时间代价函数权重 = " + _one(_v))
    # Specify smoothness weight using input port：开关量，if/else 分支
    _v = _get(values, "Specify smoothness weight using input port")
    if _v is None:
        parts.append("添加平滑度权重的输入端口 = 关")
    elif _on(_v):
        parts.append("添加平滑度权重的输入端口 = 开")
    else:
        parts.append("添加平滑度权重的输入端口 = 关")
    # Smoothness weight：要填值或数据，取实例值或占位符
    _v = _get(values, "Smoothness weight")
    if _v in (None, ''):
        parts.append("平滑运动权重 = 1000")
    else:
        parts.append("平滑运动权重 = " + _one(_v))
    # Specify obstacle weight using input port：开关量，if/else 分支
    _v = _get(values, "Specify obstacle weight using input port")
    if _v is None:
        parts.append("添加障碍物权重的输入端口 = 关")
    elif _on(_v):
        parts.append("添加障碍物权重的输入端口 = 开")
    else:
        parts.append("添加障碍物权重的输入端口 = 关")
    # Obstacle weight：要填值或数据，取实例值或占位符
    _v = _get(values, "Obstacle weight")
    if _v in (None, ''):
        parts.append("与障碍物保持安全距离的权重 = 50")
    else:
        parts.append("与障碍物保持安全距离的权重 = " + _one(_v))

