# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Automated Driving Toolbox/Driving Scenario and Sensor Modeling/Scenario_Reader.md
"""块描述：driving.scenario.internal.ScenarioReader（Automated Driving Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "driving.scenario.internal.ScenarioReader"
TITLE = "Scenario Reader"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Driving Scenario and Sensor Modeling/Scenario_Reader.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将驾驶场景读入模型"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Scenario Reader 模块从使用 Driving Scenario Designer 应用创建的场景文件或从 drivingScenario 对象读取道路和行动者。该模块以自车坐标系或场景的世界坐标输出行动者的位姿。您还可以输出车道边界，或输出自车位姿以用于 3D 仿真环境。该模块还允许输出自车状态，其中包括加速度测量值，以用于传感器模型。 要从输出的行动者位姿和车道边界生成对象检测和车道边界检测，请将位姿和边界输出传递给传感器模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Ego Vehicle", "input", "自车位姿 Simulink bus containing MATLAB ® structure"),
    ("Actors", "output", "场景参与者位姿 Simulink bus containing MATLAB structure"),
    ("Lane Boundaries", "output", "场景车道边界 Simulink bus containing MATLAB structure"),
    ("Ego Vehicle Pose", "output", "自车位姿 Simulink bus containing MATLAB structure"),
    ("Ego Vehicle State", "output", "自车状态 Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source of driving scenario", "Source of driving scenario", "驾驶场景的来源", "choice", "From file"),
    ("Driving Scenario Designer file name", "Driving Scenario Designer file name", "场景文件名", "choice", "EgoVehicleGoesStraight.mat"),
    ("MATLAB or model workspace variable name", "MATLAB or model workspace variable name", "场景变量名", "choice", "scenario"),
    ("Coordinate system of actors output", "Coordinate system of actors output", "参与者输出的坐标系", "choice", "Vehicle coordinates"),
    ("Source of ego vehicle", "Source of ego vehicle", "自车来源", "choice", "Scenario"),
    ("Ego vehicle ActorID", "Ego vehicle ActorID", "自车的 Actor", "value", "ID of ego vehicle 1"),
    ("Output ego vehicle pose", "Output ego vehicle pose", "输出自车位姿", "toggle", "off"),
    ("Output ego vehicle state", "Output ego vehicle state", "输出自车状态", "toggle", "off"),
    ("Ego vehicle follows ground", "Ego vehicle follows ground", "使自车定向以跟随路面", "toggle", "off"),
    ("Sample time (s)", "Sample time (s)", "仿真的采样时间", "value", "0.1"),
    ("Lane boundaries to output", "Lane boundaries to output", "要输出的车道边界", "choice", "None"),
    ("Distances from ego vehicle for computing boundaries (m)", "Distances from ego vehicle for computing boundaries (m)", "计算车道边界时距自车的距离", "value", "linspace(-150,150,101)"),
    ("Location of boundaries on lane markings", "Location of boundaries on lane markings", "车道边界位置", "choice", "Center of lane markings"),
    ("Source of actors bus name", "Source of actors bus name", "目标位姿总线的名称源", "choice", "Auto"),
    ("Actors bus name", "Actors bus name", "目标位姿总线名称 valid bus name", "value", None),
    ("Source of maximum number of actors", "Source of maximum number of actors", "最大目标数量的来源", "choice", "Scenario"),
    ("Maximum number of actors", "Maximum number of actors", "最大目标数量", "value", "100"),
    ("Source of lane boundaries bus name", "Source of lane boundaries bus name", "车道边界总线的名称源", "choice", "Auto"),
    ("Lane boundaries bus name", "Lane boundaries bus name", "车道边界总线名称 valid bus name", "value", None),
    ("Source of maximum number of lane boundaries", "Source of maximum number of lane boundaries", "最大车道边界数量的来源", "choice", "Scenario"),
    ("Maximum number of lane boundaries", "Maximum number of lane boundaries", "最大车道边界数量", "value", "10"),
    ("Source of ego vehicle pose bus name", "Source of ego vehicle pose bus name", "自车位姿总线的名称源", "choice", "Auto"),
    ("Ego vehicle pose bus name", "Ego vehicle pose bus name", "自车姿态总线名称 valid bus name", "value", None),
    ("Source of ego vehicle state bus name", "Source of ego vehicle state bus name", "自车状态总线名称的来源", "choice", "Auto"),
    ("Ego vehicle state bus name", "Ego vehicle state bus name", "自车状态总线名称 valid bus name", "value", None),
    ("Show coordinate labels", "Show coordinate labels", "显示输入和输出的坐标系", "toggle", "on"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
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
    # Source of driving scenario：选择量，按文档取值分支
    _v = _get(values, "Source of driving scenario")
    if _v is None:
        parts.append("驾驶场景的来源 = From file")
    elif _same(_v, "From file"):
        parts.append("驾驶场景的来源 = From file")
    elif _same(_v, "From workspace"):
        parts.append("驾驶场景的来源 = From workspace")
    else:
        parts.append("驾驶场景的来源 = " + _one(_v))
    # Driving Scenario Designer file name：选择量，按文档取值分支
    _v = _get(values, "Driving Scenario Designer file name")
    if _v is None:
        parts.append("场景文件名 = EgoVehicleGoesStraight.mat")
    elif _same(_v, "EgoVehicleGoesStraight.mat"):
        parts.append("场景文件名 = EgoVehicleGoesStraight.mat")
    elif _same(_v, "scenario file on MATLAB search path"):
        parts.append("场景文件名 = scenario file on MATLAB search path")
    elif _same(_v, "path to scenario file"):
        parts.append("场景文件名 = path to scenario file")
    else:
        parts.append("场景文件名 = " + _one(_v))
    # MATLAB or model workspace variable name：选择量，按文档取值分支
    _v = _get(values, "MATLAB or model workspace variable name")
    if _v is None:
        parts.append("场景变量名 = scenario")
    elif _same(_v, "scenario"):
        parts.append("场景变量名 = scenario")
    elif _same(_v, "drivingScenario object variable name"):
        parts.append("场景变量名 = drivingScenario object variable name")
    else:
        parts.append("场景变量名 = " + _one(_v))
    # Coordinate system of actors output：选择量，按文档取值分支
    _v = _get(values, "Coordinate system of actors output")
    if _v is None:
        parts.append("参与者输出的坐标系 = Vehicle coordinates")
    elif _same(_v, "Vehicle coordinates"):
        parts.append("参与者输出的坐标系 = Vehicle coordinates")
    elif _same(_v, "World coordinates"):
        parts.append("参与者输出的坐标系 = World coordinates")
    else:
        parts.append("参与者输出的坐标系 = " + _one(_v))
    # Source of ego vehicle：选择量，按文档取值分支
    _v = _get(values, "Source of ego vehicle")
    if _v is None:
        parts.append("自车来源 = Scenario")
    elif _same(_v, "Scenario"):
        parts.append("自车来源 = Scenario")
    elif _same(_v, "Input port"):
        parts.append("自车来源 = Input port")
    else:
        parts.append("自车来源 = " + _one(_v))
    # Ego vehicle ActorID：要填值或数据，取实例值或占位符
    _v = _get(values, "Ego vehicle ActorID")
    if _v in (None, ''):
        parts.append("自车的 Actor = ID 1")
    else:
        parts.append("自车的 Actor = " + _one(_v))
    # Output ego vehicle pose：开关量，if/else 分支
    _v = _get(values, "Output ego vehicle pose")
    if _v is None:
        parts.append("输出自车位姿 = 关")
    elif _on(_v):
        parts.append("输出自车位姿 = 开")
    else:
        parts.append("输出自车位姿 = 关")
    # Output ego vehicle state：开关量，if/else 分支
    _v = _get(values, "Output ego vehicle state")
    if _v is None:
        parts.append("输出自车状态 = 关")
    elif _on(_v):
        parts.append("输出自车状态 = 开")
    else:
        parts.append("输出自车状态 = 关")
    # Ego vehicle follows ground：开关量，if/else 分支
    _v = _get(values, "Ego vehicle follows ground")
    if _v is None:
        parts.append("使自车定向以跟随路面 = 关")
    elif _on(_v):
        parts.append("使自车定向以跟随路面 = 开")
    else:
        parts.append("使自车定向以跟随路面 = 关")
    # Sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (s)")
    if _v in (None, ''):
        parts.append("仿真的采样时间 = 0.1")
    else:
        parts.append("仿真的采样时间 = " + _one(_v))
    # Lane boundaries to output：选择量，按文档取值分支
    _v = _get(values, "Lane boundaries to output")
    if _v is None:
        parts.append("要输出的车道边界 = None")
    elif _same(_v, "None"):
        parts.append("要输出的车道边界 = None")
    elif _same(_v, "Ego vehicle lane boundaries"):
        parts.append("要输出的车道边界 = Ego vehicle lane boundaries")
    elif _same(_v, "All lane boundaries"):
        parts.append("要输出的车道边界 = All lane boundaries")
    else:
        parts.append("要输出的车道边界 = " + _one(_v))
    # Distances from ego vehicle for computing boundaries (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Distances from ego vehicle for computing boundaries (m)")
    if _v in (None, ''):
        parts.append("计算车道边界时距自车的距离 = linspace(-150,150,101)")
    else:
        parts.append("计算车道边界时距自车的距离 = " + _one(_v))
    # Location of boundaries on lane markings：选择量，按文档取值分支
    _v = _get(values, "Location of boundaries on lane markings")
    if _v is None:
        parts.append("车道边界位置 = Center of lane markings")
    elif _same(_v, "Center of lane markings"):
        parts.append("车道边界位置 = Center of lane markings")
    elif _same(_v, "Inner edge of lane markings"):
        parts.append("车道边界位置 = Inner edge of lane markings")
    else:
        parts.append("车道边界位置 = " + _one(_v))
    # Source of actors bus name：选择量，按文档取值分支
    _v = _get(values, "Source of actors bus name")
    if _v is None:
        parts.append("目标位姿总线的名称源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("目标位姿总线的名称源 = Auto")
    elif _same(_v, "Property"):
        parts.append("目标位姿总线的名称源 = Property")
    else:
        parts.append("目标位姿总线的名称源 = " + _one(_v))
    # Actors bus name：要填值或数据，取实例值或占位符
    _v = _get(values, "Actors bus name")
    if _v not in (None, ''):
        parts.append("目标位姿总线名称 valid bus name = " + _one(_v))
    # Source of maximum number of actors：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of actors")
    if _v is None:
        parts.append("最大目标数量的来源 = Scenario")
    elif _same(_v, "Scenario"):
        parts.append("最大目标数量的来源 = Scenario")
    elif _same(_v, "Property"):
        parts.append("最大目标数量的来源 = Property")
    else:
        parts.append("最大目标数量的来源 = " + _one(_v))
    # Maximum number of actors：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of actors")
    if _v in (None, ''):
        parts.append("最大目标数量 = 100")
    else:
        parts.append("最大目标数量 = " + _one(_v))
    # Source of lane boundaries bus name：选择量，按文档取值分支
    _v = _get(values, "Source of lane boundaries bus name")
    if _v is None:
        parts.append("车道边界总线的名称源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("车道边界总线的名称源 = Auto")
    elif _same(_v, "Property"):
        parts.append("车道边界总线的名称源 = Property")
    else:
        parts.append("车道边界总线的名称源 = " + _one(_v))
    # Lane boundaries bus name：要填值或数据，取实例值或占位符
    _v = _get(values, "Lane boundaries bus name")
    if _v not in (None, ''):
        parts.append("车道边界总线名称 valid bus name = " + _one(_v))
    # Source of maximum number of lane boundaries：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of lane boundaries")
    if _v is None:
        parts.append("最大车道边界数量的来源 = Scenario")
    elif _same(_v, "Scenario"):
        parts.append("最大车道边界数量的来源 = Scenario")
    elif _same(_v, "Property"):
        parts.append("最大车道边界数量的来源 = Property")
    else:
        parts.append("最大车道边界数量的来源 = " + _one(_v))
    # Maximum number of lane boundaries：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of lane boundaries")
    if _v in (None, ''):
        parts.append("最大车道边界数量 = 10")
    else:
        parts.append("最大车道边界数量 = " + _one(_v))
    # Source of ego vehicle pose bus name：选择量，按文档取值分支
    _v = _get(values, "Source of ego vehicle pose bus name")
    if _v is None:
        parts.append("自车位姿总线的名称源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("自车位姿总线的名称源 = Auto")
    elif _same(_v, "Property"):
        parts.append("自车位姿总线的名称源 = Property")
    else:
        parts.append("自车位姿总线的名称源 = " + _one(_v))
    # Ego vehicle pose bus name：要填值或数据，取实例值或占位符
    _v = _get(values, "Ego vehicle pose bus name")
    if _v not in (None, ''):
        parts.append("自车姿态总线名称 valid bus name = " + _one(_v))
    # Source of ego vehicle state bus name：选择量，按文档取值分支
    _v = _get(values, "Source of ego vehicle state bus name")
    if _v is None:
        parts.append("自车状态总线名称的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("自车状态总线名称的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("自车状态总线名称的来源 = Property")
    else:
        parts.append("自车状态总线名称的来源 = " + _one(_v))
    # Ego vehicle state bus name：要填值或数据，取实例值或占位符
    _v = _get(values, "Ego vehicle state bus name")
    if _v not in (None, ''):
        parts.append("自车状态总线名称 valid bus name = " + _one(_v))
    # Show coordinate labels：开关量，if/else 分支
    _v = _get(values, "Show coordinate labels")
    if _v is None:
        parts.append("显示输入和输出的坐标系 = 开")
    elif _on(_v):
        parts.append("显示输入和输出的坐标系 = 开")
    else:
        parts.append("显示输入和输出的坐标系 = 关")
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

