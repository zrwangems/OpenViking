# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Automated Driving Toolbox/Simulation 3D/Simulation_3D_Scene_Configuration.md
"""块描述：Simulation 3D Scene Configuration（Automated Driving Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulation 3D Scene Configuration"
TITLE = "Simulation 3D Scene Configuration"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Simulation 3D/Simulation_3D_Scene_Configuration.md",
    "Robotics System Toolbox/Simulation 3D/Simulation_3D_Scene_Configuration.md",
    "UAV Toolbox/Simulation 3D/Simulation_3D_Scene_Configuration.md",
    "Aerospace Blockset/Animation/Simulation 3D/Simulation_3D_Scene_Configuration.md",
    "Simulink 3D Animation/Simulation 3D/Environment/Simulation_3D_Scene_Configuration.md",
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Sim3D/Sim3D Core/Simulation_3D_Scene_Configuration.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Scene configuration for 3D simulation environment"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Note Simulating models with the Simulation 3D Scene Configuration block requires Simulink® 3D Animation™."

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Scene source", "Scene source", "Source of scene Default", "choice", "Scenes"),
    ("Scene name", "Scene name", "Name of prebuilt 3D scene Empty", "choice", "Grass"),
    ("Project name", "Project name", "Name of Unreal Engine executable file", "choice", "VehicleSimulation.exe"),
    ("Select ASAM OpenDRIVE file", "Select ASAM OpenDRIVE file", "Specify an ASAM OpenDRIVE ® file", "toggle", "off"),
    ("Scene", "Scene", "Name of scene from executable file", "choice", "/Game/Maps/HwStrght"),
    ("Project", "Project", "Name of Unreal Engine project file or RoadRunner file valid project file name", "value", None),
    ("Scene view", "Scene view", "Placement of virtual camera that displays scene Scene", "choice", "Origin"),
    ("Name", "Name", "Name of custom viewpoint", "value", "custom"),
    ("Translation", "Translation", "Viewpoint translation", "value", "[0 0 0]"),
    ("Rotation", "Rotation", "Viewpoint rotation", "value", "[0 0 0]"),
    ("Viewer relative translation [X, Y, Z] (m)", "Viewer relative translation [X, Y, Z] (m)", "Viewpoint translation relative to actor", "value", "[0 0 0]"),
    ("Viewer relative rotation [Roll, Pitch, Yaw] (deg)", "Viewer relative rotation [Roll, Pitch, Yaw] (deg)", "Viewpoint rotation relative to actor", "value", "[0 0 0]"),
    ("Sample time", "Sample time", "Sample time of visualization engine", "value", "1/60"),
    ("Display 3D simulation window", "Display 3D simulation window", "Unreal Engine visualization", "toggle", "on"),
    ("Override scene weather", "Override scene weather", "Option to control the scene weather and sun position", "toggle", "off"),
    ("Sun azimuth", "Sun azimuth", "Azimuth angle from south to horizontal projection of the sun ray", "choice", "90"),
    ("Sun altitude", "Sun altitude", "Altitude angle between sun and horizon", "choice", "40"),
    ("Enable geospatial sun", "Enable geospatial sun", "Option to enable geospatial sun", "toggle", "off"),
    ("Latitude", "Latitude", "Latitude of geolocation on earth", "value", "0"),
    ("Longitude", "Longitude", "Longitude of geolocation on earth", "value", "0"),
    ("Date (YYYY-MM-DD)", "Date (YYYY-MM-DD)", "Date", "value", "2023-01-01"),
    ("Time (HH:MM:SS)", "Time (HH:MM:SS)", "Time", "value", "10:30:00"),
    ("Time zone", "Time zone", "Time zone", "choice", "-5.0"),
    ("Daylight saving time", "Daylight saving time", "Option to enable daylight saving time", "toggle", "off"),
    ("Cloud speed", "Cloud speed", "Unreal Editor Cloud", "choice", "Speed global actor target value 1"),
    ("Cloud opacity", "Cloud opacity", "Unreal Editor Cloud", "choice", "Opacity global actor target value 10"),
    ("Enable volumetric clouds", "Enable volumetric clouds", "Option to enable volumetric clouds", "toggle", "off"),
    ("Cloud coverage", "Cloud coverage", "Unreal Editor Cloud", "choice", "Density global target value 1.0"),
    ("Cloud layer altitude", "Cloud layer altitude", "Unreal Editor Layer Bottom", "choice", "Altitude global actor target value 6"),
    ("Fog density", "Fog density", "Unreal Editor Set Fog Density and Set Start", "choice", "Distance target values 0"),
    ("Rain density", "Rain density", "Unreal", "value", "Editor local actor controlling rain density, wetness, rain puddles, and ripples 0"),
    ("Enable raindrops on camera lens", "Enable raindrops on camera lens", "Option to enable raindrops on camera lens", "toggle", "off"),
    ("Snow density", "Snow density", "Unreal", "choice", "Editor global actor controlling snow density 0"),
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
    # Scene source：选择量，按文档取值分支
    _v = _get(values, "Scene source")
    if _v is None:
        parts.append("Source of scene Default = Scenes")
    elif _same(_v, "Scenes"):
        parts.append("Source of scene Default = Scenes")
    elif _same(_v, "RoadRunner"):
        parts.append("Source of scene Default = RoadRunner")
    elif _same(_v, "Unreal Executable"):
        parts.append("Source of scene Default = Unreal Executable")
    elif _same(_v, "Unreal Editor"):
        parts.append("Source of scene Default = Unreal Editor")
    else:
        parts.append("Source of scene Default = " + _one(_v))
    # Scene name：选择量，按文档取值分支
    _v = _get(values, "Scene name")
    if _v is None:
        parts.append("Name of prebuilt 3D scene Empty = Grass")
    elif _same(_v, "Grass"):
        parts.append("Name of prebuilt 3D scene Empty = Grass")
    elif _same(_v, "Straight road"):
        parts.append("Name of prebuilt 3D scene Empty = Straight road")
    elif _same(_v, "Curved road"):
        parts.append("Name of prebuilt 3D scene Empty = Curved road")
    elif _same(_v, "US city block"):
        parts.append("Name of prebuilt 3D scene Empty = US city block")
    elif _same(_v, "Large parking lot"):
        parts.append("Name of prebuilt 3D scene Empty = Large parking lot")
    elif _same(_v, "installed scene name"):
        parts.append("Name of prebuilt 3D scene Empty = installed scene name")
    else:
        parts.append("Name of prebuilt 3D scene Empty = " + _one(_v))
    # Project name：选择量，按文档取值分支
    _v = _get(values, "Project name")
    if _v is None:
        parts.append("Name of Unreal Engine executable file = VehicleSimulation.exe")
    elif _same(_v, "VehicleSimulation.exe"):
        parts.append("Name of Unreal Engine executable file = VehicleSimulation.exe")
    elif _same(_v, "valid executable file name"):
        parts.append("Name of Unreal Engine executable file = valid executable file name")
    else:
        parts.append("Name of Unreal Engine executable file = " + _one(_v))
    # Select ASAM OpenDRIVE file：开关量，if/else 分支
    _v = _get(values, "Select ASAM OpenDRIVE file")
    if _v is None:
        parts.append("Specify an ASAM OpenDRIVE ® file = off")
    elif _on(_v):
        parts.append("Specify an ASAM OpenDRIVE ® file = on")
    else:
        parts.append("Specify an ASAM OpenDRIVE ® file = off")
    # Scene：选择量，按文档取值分支
    _v = _get(values, "Scene")
    if _v is None:
        parts.append("Name of scene from executable file = /Game/Maps/HwStrght")
    elif _same(_v, "/Game/Maps/HwStrght"):
        parts.append("Name of scene from executable file = /Game/Maps/HwStrght")
    elif _same(_v, "path to valid scene name"):
        parts.append("Name of scene from executable file = path to valid scene name")
    else:
        parts.append("Name of scene from executable file = " + _one(_v))
    # Project：要填值或数据，取实例值或占位符
    _v = _get(values, "Project")
    if _v not in (None, ''):
        parts.append("Name of Unreal Engine project file or RoadRunner file valid project file name = " + _one(_v))
    # Scene view：选择量，按文档取值分支
    _v = _get(values, "Scene view")
    if _v is None:
        parts.append("Placement of virtual camera that displays scene Scene = Origin")
    elif _same(_v, "Origin"):
        parts.append("Placement of virtual camera that displays scene Scene = Origin")
    elif _same(_v, "Custom"):
        parts.append("Placement of virtual camera that displays scene Scene = Custom")
    elif _same(_v, "vehicle name"):
        parts.append("Placement of virtual camera that displays scene Scene = vehicle name")
    elif _same(_v, "sim3d actor name"):
        parts.append("Placement of virtual camera that displays scene Scene = sim3d actor name")
    elif _same(_v, "viewpoint name"):
        parts.append("Placement of virtual camera that displays scene Scene = viewpoint name")
    else:
        parts.append("Placement of virtual camera that displays scene Scene = " + _one(_v))
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v in (None, ''):
        parts.append("Name of custom viewpoint = custom")
    else:
        parts.append("Name of custom viewpoint = " + _one(_v))
    # Translation：要填值或数据，取实例值或占位符
    _v = _get(values, "Translation")
    if _v in (None, ''):
        parts.append("Viewpoint translation = [0 0 0]")
    else:
        parts.append("Viewpoint translation = " + _one(_v))
    # Rotation：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotation")
    if _v in (None, ''):
        parts.append("Viewpoint rotation = [0 0 0]")
    else:
        parts.append("Viewpoint rotation = " + _one(_v))
    # Viewer relative translation [X, Y, Z] (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Viewer relative translation [X, Y, Z] (m)")
    if _v in (None, ''):
        parts.append("Viewpoint translation relative to actor = [0 0 0]")
    else:
        parts.append("Viewpoint translation relative to actor = " + _one(_v))
    # Viewer relative rotation [Roll, Pitch, Yaw] (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Viewer relative rotation [Roll, Pitch, Yaw] (deg)")
    if _v in (None, ''):
        parts.append("Viewpoint rotation relative to actor = [0 0 0]")
    else:
        parts.append("Viewpoint rotation relative to actor = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("Sample time of visualization engine = 1/60")
    else:
        parts.append("Sample time of visualization engine = " + _one(_v))
    # Display 3D simulation window：开关量，if/else 分支
    _v = _get(values, "Display 3D simulation window")
    if _v is None:
        parts.append("Unreal Engine visualization = on")
    elif _on(_v):
        parts.append("Unreal Engine visualization = on")
    else:
        parts.append("Unreal Engine visualization = off")
    # Override scene weather：开关量，if/else 分支
    _v = _get(values, "Override scene weather")
    if _v is None:
        parts.append("Option to control the scene weather and sun position = off")
    elif _on(_v):
        parts.append("Option to control the scene weather and sun position = on")
    else:
        parts.append("Option to control the scene weather and sun position = off")
    # Sun azimuth：选择量，按文档取值分支
    _v = _get(values, "Sun azimuth")
    if _v is None:
        parts.append("Azimuth angle from south to horizontal projection of the sun ray = 90")
    elif _same(_v, "90"):
        parts.append("Azimuth angle from south to horizontal projection of the sun ray = 90")
    elif _same(_v, "any value between 0 and 360"):
        parts.append("Azimuth angle from south to horizontal projection of the sun ray = any value between 0 and 360")
    else:
        parts.append("Azimuth angle from south to horizontal projection of the sun ray = " + _one(_v))
    # Sun altitude：选择量，按文档取值分支
    _v = _get(values, "Sun altitude")
    if _v is None:
        parts.append("Altitude angle between sun and horizon = 40")
    elif _same(_v, "40"):
        parts.append("Altitude angle between sun and horizon = 40")
    elif _same(_v, "any value between -90 and 90"):
        parts.append("Altitude angle between sun and horizon = any value between -90 and 90")
    else:
        parts.append("Altitude angle between sun and horizon = " + _one(_v))
    # Enable geospatial sun：开关量，if/else 分支
    _v = _get(values, "Enable geospatial sun")
    if _v is None:
        parts.append("Option to enable geospatial sun = off")
    elif _on(_v):
        parts.append("Option to enable geospatial sun = on")
    else:
        parts.append("Option to enable geospatial sun = off")
    # Latitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Latitude")
    if _v in (None, ''):
        parts.append("Latitude of geolocation on earth = 0")
    else:
        parts.append("Latitude of geolocation on earth = " + _one(_v))
    # Longitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitude")
    if _v in (None, ''):
        parts.append("Longitude of geolocation on earth = 0")
    else:
        parts.append("Longitude of geolocation on earth = " + _one(_v))
    # Date (YYYY-MM-DD)：要填值或数据，取实例值或占位符
    _v = _get(values, "Date (YYYY-MM-DD)")
    if _v in (None, ''):
        parts.append("Date = 2023-01-01")
    else:
        parts.append("Date = " + _one(_v))
    # Time (HH:MM:SS)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time (HH:MM:SS)")
    if _v in (None, ''):
        parts.append("Time = 10:30:00")
    else:
        parts.append("Time = " + _one(_v))
    # Time zone：选择量，按文档取值分支
    _v = _get(values, "Time zone")
    if _v is None:
        parts.append("Time zone = -5.0")
    elif _same(_v, "-5.0"):
        parts.append("Time zone = -5.0")
    elif _same(_v, "any value between -12.0 and 12.0"):
        parts.append("Time zone = any value between -12.0 and 12.0")
    else:
        parts.append("Time zone = " + _one(_v))
    # Daylight saving time：开关量，if/else 分支
    _v = _get(values, "Daylight saving time")
    if _v is None:
        parts.append("Option to enable daylight saving time = off")
    elif _on(_v):
        parts.append("Option to enable daylight saving time = on")
    else:
        parts.append("Option to enable daylight saving time = off")
    # Cloud speed：选择量，按文档取值分支
    _v = _get(values, "Cloud speed")
    if _v is None:
        parts.append("Unreal Editor Cloud = Speed global actor target value 1")
    elif _same(_v, "Speed global actor target value 1"):
        parts.append("Unreal Editor Cloud = Speed global actor target value 1")
    elif _same(_v, "any value between -100 and 100"):
        parts.append("Unreal Editor Cloud = any value between -100 and 100")
    else:
        parts.append("Unreal Editor Cloud = " + _one(_v))
    # Cloud opacity：选择量，按文档取值分支
    _v = _get(values, "Cloud opacity")
    if _v is None:
        parts.append("Unreal Editor Cloud = Opacity global actor target value 10")
    elif _same(_v, "Opacity global actor target value 10"):
        parts.append("Unreal Editor Cloud = Opacity global actor target value 10")
    elif _same(_v, "any value between 0 and 100"):
        parts.append("Unreal Editor Cloud = any value between 0 and 100")
    else:
        parts.append("Unreal Editor Cloud = " + _one(_v))
    # Enable volumetric clouds：开关量，if/else 分支
    _v = _get(values, "Enable volumetric clouds")
    if _v is None:
        parts.append("Option to enable volumetric clouds = off")
    elif _on(_v):
        parts.append("Option to enable volumetric clouds = on")
    else:
        parts.append("Option to enable volumetric clouds = off")
    # Cloud coverage：选择量，按文档取值分支
    _v = _get(values, "Cloud coverage")
    if _v is None:
        parts.append("Unreal Editor Cloud = Density global target value 1.0")
    elif _same(_v, "Density global target value 1.0"):
        parts.append("Unreal Editor Cloud = Density global target value 1.0")
    elif _same(_v, "any value between 0 and 100"):
        parts.append("Unreal Editor Cloud = any value between 0 and 100")
    else:
        parts.append("Unreal Editor Cloud = " + _one(_v))
    # Cloud layer altitude：选择量，按文档取值分支
    _v = _get(values, "Cloud layer altitude")
    if _v is None:
        parts.append("Unreal Editor Layer Bottom = Altitude global actor target value 6")
    elif _same(_v, "Altitude global actor target value 6"):
        parts.append("Unreal Editor Layer Bottom = Altitude global actor target value 6")
    elif _same(_v, "any value between 5 and 20"):
        parts.append("Unreal Editor Layer Bottom = any value between 5 and 20")
    else:
        parts.append("Unreal Editor Layer Bottom = " + _one(_v))
    # Fog density：选择量，按文档取值分支
    _v = _get(values, "Fog density")
    if _v is None:
        parts.append("Unreal Editor Set Fog Density and Set Start = Distance target values 0")
    elif _same(_v, "Distance target values 0"):
        parts.append("Unreal Editor Set Fog Density and Set Start = Distance target values 0")
    elif _same(_v, "any value between 0 and 100"):
        parts.append("Unreal Editor Set Fog Density and Set Start = any value between 0 and 100")
    else:
        parts.append("Unreal Editor Set Fog Density and Set Start = " + _one(_v))
    # Rain density：要填值或数据，取实例值或占位符
    _v = _get(values, "Rain density")
    if _v in (None, ''):
        parts.append("Unreal = Editor local actor controlling rain density, wetness, rain puddles, and ripples 0")
    else:
        parts.append("Unreal = " + _one(_v))
    # Enable raindrops on camera lens：开关量，if/else 分支
    _v = _get(values, "Enable raindrops on camera lens")
    if _v is None:
        parts.append("Option to enable raindrops on camera lens = off")
    elif _on(_v):
        parts.append("Option to enable raindrops on camera lens = on")
    else:
        parts.append("Option to enable raindrops on camera lens = off")
    # Snow density：选择量，按文档取值分支
    _v = _get(values, "Snow density")
    if _v is None:
        parts.append("Unreal = Editor global actor controlling snow density 0")
    elif _same(_v, "Editor global actor controlling snow density 0"):
        parts.append("Unreal = Editor global actor controlling snow density 0")
    elif _same(_v, "any value between 0 and 100"):
        parts.append("Unreal = any value between 0 and 100")
    else:
        parts.append("Unreal = " + _one(_v))

