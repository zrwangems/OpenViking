# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Automated Driving Toolbox/Driving Scenario and Sensor Modeling/Scenario_Reader.md
"""块描述：driving.scenario.internal.ScenarioReader（Automated Driving Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "driving.scenario.internal.ScenarioReader"
TITLE = "Scenario Reader"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Driving Scenario and Sensor Modeling/Scenario_Reader.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Read driving scenario into model"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Scenario Reader block reads the roads and actors from a scenario file created using the Driving Scenario Designer app or from a drivingScenario object."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Ego Vehicle", "input", "Ego vehicle pose Simulink bus containing MATLAB ® structure"),
    ("Actors", "output", "Scenario actor poses Simulink bus containing MATLAB structure"),
    ("Lane Boundaries", "output", "Scenario lane boundaries Simulink bus containing MATLAB structure"),
    ("Ego Vehicle Pose", "output", "Ego vehicle pose Simulink bus containing MATLAB structure"),
    ("Ego Vehicle State", "output", "Ego vehicle state Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source of driving scenario", "Source of driving scenario", "Source of driving scenario", "choice", "From file"),
    ("Driving Scenario Designer file name", "Driving Scenario Designer file name", "Scenario file name", "choice", "EgoVehicleGoesStraight.mat"),
    ("MATLAB or model workspace variable name", "MATLAB or model workspace variable name", "Scenario variable name", "choice", "scenario"),
    ("Coordinate system of actors output", "Coordinate system of actors output", "Coordinate system of actors output", "choice", "Vehicle coordinates"),
    ("Source of ego vehicle", "Source of ego vehicle", "Source of ego vehicle", "choice", "Scenario"),
    ("Ego vehicle ActorID", "Ego vehicle ActorID", "Actor", "value", "ID of ego vehicle 1"),
    ("Output ego vehicle pose", "Output ego vehicle pose", "Output pose of ego vehicle", "toggle", "off"),
    ("Output ego vehicle state", "Output ego vehicle state", "Output state of ego vehicle", "toggle", "off"),
    ("Ego vehicle follows ground", "Ego vehicle follows ground", "Orient ego vehicle to follow road surface", "toggle", "off"),
    ("Sample time (s)", "Sample time (s)", "Sample time of simulation", "value", "0.1"),
    ("Lane boundaries to output", "Lane boundaries to output", "Lane boundaries to output", "choice", "None"),
    ("Distances from ego vehicle for computing boundaries (m)", "Distances from ego vehicle for computing boundaries (m)", "Distances from ego vehicle at which to compute lane boundaries", "value", "linspace(-150,150,101)"),
    ("Location of boundaries on lane markings", "Location of boundaries on lane markings", "Lane boundary location", "choice", "Center of lane markings"),
    ("Source of actors bus name", "Source of actors bus name", "Source of name for actor poses bus", "choice", "Auto"),
    ("Actors bus name", "Actors bus name", "Name of actor poses bus valid bus name", "value", None),
    ("Source of maximum number of actors", "Source of maximum number of actors", "Source of maximum number of actors", "choice", "Scenario"),
    ("Maximum number of actors", "Maximum number of actors", "Maximum number of actors", "value", "100"),
    ("Source of lane boundaries bus name", "Source of lane boundaries bus name", "Source of name for lane boundaries bus", "choice", "Auto"),
    ("Lane boundaries bus name", "Lane boundaries bus name", "Name of lane boundaries bus valid bus name", "value", None),
    ("Source of maximum number of lane boundaries", "Source of maximum number of lane boundaries", "Source of maximum number of lane boundaries", "choice", "Scenario"),
    ("Maximum number of lane boundaries", "Maximum number of lane boundaries", "Maximum number of lane boundaries", "value", "10"),
    ("Source of ego vehicle pose bus name", "Source of ego vehicle pose bus name", "Source of name for ego vehicle pose bus", "choice", "Auto"),
    ("Ego vehicle pose bus name", "Ego vehicle pose bus name", "Name of ego vehicle pose bus valid bus name", "value", None),
    ("Source of ego vehicle state bus name", "Source of ego vehicle state bus name", "Source of name for ego vehicle state bus", "choice", "Auto"),
    ("Ego vehicle state bus name", "Ego vehicle state bus name", "Name of ego vehicle state bus valid bus name", "value", None),
    ("Show coordinate labels", "Show coordinate labels", "Display coordinate system of inputs and outputs", "toggle", "on"),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Interpreted execution"),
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
        parts.append("Source of driving scenario = From file")
    elif _same(_v, "From file"):
        parts.append("Source of driving scenario = From file")
    elif _same(_v, "From workspace"):
        parts.append("Source of driving scenario = From workspace")
    else:
        parts.append("Source of driving scenario = " + _one(_v))
    # Driving Scenario Designer file name：选择量，按文档取值分支
    _v = _get(values, "Driving Scenario Designer file name")
    if _v is None:
        parts.append("Scenario file name = EgoVehicleGoesStraight.mat")
    elif _same(_v, "EgoVehicleGoesStraight.mat"):
        parts.append("Scenario file name = EgoVehicleGoesStraight.mat")
    elif _same(_v, "scenario file on MATLAB search path"):
        parts.append("Scenario file name = scenario file on MATLAB search path")
    elif _same(_v, "path to scenario file"):
        parts.append("Scenario file name = path to scenario file")
    else:
        parts.append("Scenario file name = " + _one(_v))
    # MATLAB or model workspace variable name：选择量，按文档取值分支
    _v = _get(values, "MATLAB or model workspace variable name")
    if _v is None:
        parts.append("Scenario variable name = scenario")
    elif _same(_v, "scenario"):
        parts.append("Scenario variable name = scenario")
    elif _same(_v, "drivingScenario object variable name"):
        parts.append("Scenario variable name = drivingScenario object variable name")
    else:
        parts.append("Scenario variable name = " + _one(_v))
    # Coordinate system of actors output：选择量，按文档取值分支
    _v = _get(values, "Coordinate system of actors output")
    if _v is None:
        parts.append("Coordinate system of actors output = Vehicle coordinates")
    elif _same(_v, "Vehicle coordinates"):
        parts.append("Coordinate system of actors output = Vehicle coordinates")
    elif _same(_v, "World coordinates"):
        parts.append("Coordinate system of actors output = World coordinates")
    else:
        parts.append("Coordinate system of actors output = " + _one(_v))
    # Source of ego vehicle：选择量，按文档取值分支
    _v = _get(values, "Source of ego vehicle")
    if _v is None:
        parts.append("Source of ego vehicle = Scenario")
    elif _same(_v, "Scenario"):
        parts.append("Source of ego vehicle = Scenario")
    elif _same(_v, "Input port"):
        parts.append("Source of ego vehicle = Input port")
    else:
        parts.append("Source of ego vehicle = " + _one(_v))
    # Ego vehicle ActorID：要填值或数据，取实例值或占位符
    _v = _get(values, "Ego vehicle ActorID")
    if _v in (None, ''):
        parts.append("Actor = ID of ego vehicle 1")
    else:
        parts.append("Actor = " + _one(_v))
    # Output ego vehicle pose：开关量，if/else 分支
    _v = _get(values, "Output ego vehicle pose")
    if _v is None:
        parts.append("Output pose of ego vehicle = off")
    elif _on(_v):
        parts.append("Output pose of ego vehicle = on")
    else:
        parts.append("Output pose of ego vehicle = off")
    # Output ego vehicle state：开关量，if/else 分支
    _v = _get(values, "Output ego vehicle state")
    if _v is None:
        parts.append("Output state of ego vehicle = off")
    elif _on(_v):
        parts.append("Output state of ego vehicle = on")
    else:
        parts.append("Output state of ego vehicle = off")
    # Ego vehicle follows ground：开关量，if/else 分支
    _v = _get(values, "Ego vehicle follows ground")
    if _v is None:
        parts.append("Orient ego vehicle to follow road surface = off")
    elif _on(_v):
        parts.append("Orient ego vehicle to follow road surface = on")
    else:
        parts.append("Orient ego vehicle to follow road surface = off")
    # Sample time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (s)")
    if _v in (None, ''):
        parts.append("Sample time of simulation = 0.1")
    else:
        parts.append("Sample time of simulation = " + _one(_v))
    # Lane boundaries to output：选择量，按文档取值分支
    _v = _get(values, "Lane boundaries to output")
    if _v is None:
        parts.append("Lane boundaries to output = None")
    elif _same(_v, "None"):
        parts.append("Lane boundaries to output = None")
    elif _same(_v, "Ego vehicle lane boundaries"):
        parts.append("Lane boundaries to output = Ego vehicle lane boundaries")
    elif _same(_v, "All lane boundaries"):
        parts.append("Lane boundaries to output = All lane boundaries")
    else:
        parts.append("Lane boundaries to output = " + _one(_v))
    # Distances from ego vehicle for computing boundaries (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Distances from ego vehicle for computing boundaries (m)")
    if _v in (None, ''):
        parts.append("Distances from ego vehicle at which to compute lane boundaries = linspace(-150,150,101)")
    else:
        parts.append("Distances from ego vehicle at which to compute lane boundaries = " + _one(_v))
    # Location of boundaries on lane markings：选择量，按文档取值分支
    _v = _get(values, "Location of boundaries on lane markings")
    if _v is None:
        parts.append("Lane boundary location = Center of lane markings")
    elif _same(_v, "Center of lane markings"):
        parts.append("Lane boundary location = Center of lane markings")
    elif _same(_v, "Inner edge of lane markings"):
        parts.append("Lane boundary location = Inner edge of lane markings")
    else:
        parts.append("Lane boundary location = " + _one(_v))
    # Source of actors bus name：选择量，按文档取值分支
    _v = _get(values, "Source of actors bus name")
    if _v is None:
        parts.append("Source of name for actor poses bus = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of name for actor poses bus = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of name for actor poses bus = Property")
    else:
        parts.append("Source of name for actor poses bus = " + _one(_v))
    # Actors bus name：要填值或数据，取实例值或占位符
    _v = _get(values, "Actors bus name")
    if _v not in (None, ''):
        parts.append("Name of actor poses bus valid bus name = " + _one(_v))
    # Source of maximum number of actors：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of actors")
    if _v is None:
        parts.append("Source of maximum number of actors = Scenario")
    elif _same(_v, "Scenario"):
        parts.append("Source of maximum number of actors = Scenario")
    elif _same(_v, "Property"):
        parts.append("Source of maximum number of actors = Property")
    else:
        parts.append("Source of maximum number of actors = " + _one(_v))
    # Maximum number of actors：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of actors")
    if _v in (None, ''):
        parts.append("Maximum number of actors = 100")
    else:
        parts.append("Maximum number of actors = " + _one(_v))
    # Source of lane boundaries bus name：选择量，按文档取值分支
    _v = _get(values, "Source of lane boundaries bus name")
    if _v is None:
        parts.append("Source of name for lane boundaries bus = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of name for lane boundaries bus = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of name for lane boundaries bus = Property")
    else:
        parts.append("Source of name for lane boundaries bus = " + _one(_v))
    # Lane boundaries bus name：要填值或数据，取实例值或占位符
    _v = _get(values, "Lane boundaries bus name")
    if _v not in (None, ''):
        parts.append("Name of lane boundaries bus valid bus name = " + _one(_v))
    # Source of maximum number of lane boundaries：选择量，按文档取值分支
    _v = _get(values, "Source of maximum number of lane boundaries")
    if _v is None:
        parts.append("Source of maximum number of lane boundaries = Scenario")
    elif _same(_v, "Scenario"):
        parts.append("Source of maximum number of lane boundaries = Scenario")
    elif _same(_v, "Property"):
        parts.append("Source of maximum number of lane boundaries = Property")
    else:
        parts.append("Source of maximum number of lane boundaries = " + _one(_v))
    # Maximum number of lane boundaries：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of lane boundaries")
    if _v in (None, ''):
        parts.append("Maximum number of lane boundaries = 10")
    else:
        parts.append("Maximum number of lane boundaries = " + _one(_v))
    # Source of ego vehicle pose bus name：选择量，按文档取值分支
    _v = _get(values, "Source of ego vehicle pose bus name")
    if _v is None:
        parts.append("Source of name for ego vehicle pose bus = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of name for ego vehicle pose bus = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of name for ego vehicle pose bus = Property")
    else:
        parts.append("Source of name for ego vehicle pose bus = " + _one(_v))
    # Ego vehicle pose bus name：要填值或数据，取实例值或占位符
    _v = _get(values, "Ego vehicle pose bus name")
    if _v not in (None, ''):
        parts.append("Name of ego vehicle pose bus valid bus name = " + _one(_v))
    # Source of ego vehicle state bus name：选择量，按文档取值分支
    _v = _get(values, "Source of ego vehicle state bus name")
    if _v is None:
        parts.append("Source of name for ego vehicle state bus = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of name for ego vehicle state bus = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of name for ego vehicle state bus = Property")
    else:
        parts.append("Source of name for ego vehicle state bus = " + _one(_v))
    # Ego vehicle state bus name：要填值或数据，取实例值或占位符
    _v = _get(values, "Ego vehicle state bus name")
    if _v not in (None, ''):
        parts.append("Name of ego vehicle state bus valid bus name = " + _one(_v))
    # Show coordinate labels：开关量，if/else 分支
    _v = _get(values, "Show coordinate labels")
    if _v is None:
        parts.append("Display coordinate system of inputs and outputs = on")
    elif _on(_v):
        parts.append("Display coordinate system of inputs and outputs = on")
    else:
        parts.append("Display coordinate system of inputs and outputs = off")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("Type of simulation to run = Code generation")
    else:
        parts.append("Type of simulation to run = " + _one(_v))

