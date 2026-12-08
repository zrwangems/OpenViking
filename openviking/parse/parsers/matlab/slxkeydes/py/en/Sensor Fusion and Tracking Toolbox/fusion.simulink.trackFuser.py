# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Sensor Fusion and Tracking Toolbox/Multi-Object Tracking Algorithms/Track_To_Track_Fuser.md
"""块描述：fusion.simulink.trackFuser（Sensor Fusion and Tracking Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.simulink.trackFuser"
TITLE = "Track-To-Track Fuser"
TOOLBOX = "Sensor Fusion and Tracking Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Sensor Fusion and Tracking Toolbox/Multi-Object Tracking Algorithms/Track_To_Track_Fuser.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Track-to-Track Fusion"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Track-to-Track Fuser Simulink® block is a multi-source, multi-object, track-level fuser that uses the global nearest neighbor (GNN) association to maintain a single hypothesis about the tracks it fuses."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Tracks", "input", "Track list Simulink bus containing MATLAB ® structure"),
    ("Prediction Time", "input", "Track update time real scalar"),
    ("Source Configurations", "input", "Source configuration list Simulink bus containing MATLAB structure"),
    ("State Parameters", "input", "Track state parameters Simulink bus containing MATLAB structure"),
    ("Confirmed Tracks", "output", "Confirmed tracks Simulink bus containing MATLAB structure"),
    ("Tentative Tracks", "output", "Tentative tracks Simulink bus containing MATLAB structure"),
    ("All Tracks", "output", "Confirmed and tentative tracks Simulink bus containing MATLAB structure"),
    ("Info", "output", "Additional information for analyzing track updates Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Fuser Index", "Fuser Index", "Unique index for track fuser", "value", "1"),
    ("Assignment algorithm name", "Assignment algorithm name", "Assignment algorithm", "choice", "MatchPairs"),
    ("Name of 'Custom' assignment function", "Name of 'Custom' assignment function", "Name of 'Custom' assignment function function name", "value", None),
    ("Threshold for assigning source to central tracks", "Threshold for assigning source to central tracks", "Threshold for assigning source to central tracks", "value", "[1 Inf]*30.0"),
    ("Maximum number of central tracks", "Maximum number of central tracks", "Maximum number of central tracks", "value", "100"),
    ("Maximum number of source configurations", "Maximum number of source configurations", "Maximum number of source configurations", "value", "20"),
    ("Source configurations", "Source configurations", "Configuration of source systems", "value", "struct('SourceIndex',1)"),
    ("Update source configurations with time", "Update source configurations with time", "Update source configurations with time", "toggle", "off"),
    ("Track state parameters", "Track state parameters", "Parameters of track state reference frame", "value", None),
    ("Update track state parameters with time", "Update track state parameters with time", "Update track state parameters with time", "toggle", "off"),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Interpreted execution"),
    ("Confirmation threshold [M N]", "Confirmation threshold [M N]", "Threshold for central track confirmation", "value", "[2 3]"),
    ("Deletion threshold [P Q]", "Deletion threshold [P Q]", "Threshold for central track deletion", "value", "[5 5]"),
    ("Central track state size", "Central track state size", "Central track state size", "value", "6"),
    ("Central track object attributes", "Central track object attributes", "Central track object attributes", "value", None),
    ("State transition function", "State transition function", "State transition function", "choice", "constvel"),
    ("State transition Jacobian function", "State transition Jacobian function", "State transition Jacobian function function name", "value", None),
    ("Process noise matrix", "Process noise matrix", "Process noise matrix", "value", "eye(3)"),
    ("Enable additive process noise", "Enable additive process noise", "Enable additive process noise", "toggle", "off"),
    ("State fusion function", "State fusion function", "State fusion function", "choice", "Cross"),
    ("Name of 'Custom' fusion function", "Name of 'Custom' fusion function", "Name of custom assignment function function name", "value", None),
    ("State fusion parameters source", "State fusion parameters source", "State fusion parameters source", "choice", "Auto"),
    ("Cross covariance factor", "Cross covariance factor", "Cross covariance factor", "value", "0.4"),
    ("Optimize covariance based on", "Optimize covariance based on", "Intersection algorithm criteria", "choice", "det"),
    ("State fusion custom algorithm parameters", "State fusion custom algorithm parameters", "State fusion custom algorithm parameters MATLAB variable", "value", None),
    ("Fuse only confirmed source tracks", "Fuse only confirmed source tracks", "Fuse only confirmed source tracks", "toggle", "on"),
    ("Fuse coasted source tracks", "Fuse coasted source tracks", "Fuse only confirmed source tracks", "toggle", "off"),
    ("Prediction time source", "Prediction time source", "Source of prediction time", "choice", "Auto"),
    ("Enable tentative tracks output", "Enable tentative tracks output", "Enable output port for tentative tracks", "toggle", "off"),
    ("Enable all tracks output", "Enable all tracks output", "Enable output port for all tracks", "toggle", "off"),
    ("Enable information output", "Enable information output", "Enable output port for analysis information", "toggle", "off"),
    ("Source of output bus name", "Source of output bus name", "Source of output track bus name", "choice", "Auto"),
    ("Source of output info bus name", "Source of output info bus name", "Source of output info bus name", "choice", "Auto"),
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
    # Fuser Index：要填值或数据，取实例值或占位符
    _v = _get(values, "Fuser Index")
    if _v in (None, ''):
        parts.append("Unique index for track fuser = 1")
    else:
        parts.append("Unique index for track fuser = " + _one(_v))
    # Assignment algorithm name：选择量，按文档取值分支
    _v = _get(values, "Assignment algorithm name")
    if _v is None:
        parts.append("Assignment algorithm = MatchPairs")
    elif _same(_v, "MatchPairs"):
        parts.append("Assignment algorithm = MatchPairs")
    elif _same(_v, "Munkres"):
        parts.append("Assignment algorithm = Munkres")
    elif _same(_v, "Jonker-Volgenant"):
        parts.append("Assignment algorithm = Jonker-Volgenant")
    elif _same(_v, "Auction"):
        parts.append("Assignment algorithm = Auction")
    elif _same(_v, "Custom"):
        parts.append("Assignment algorithm = Custom")
    else:
        parts.append("Assignment algorithm = " + _one(_v))
    # Name of 'Custom' assignment function：要填值或数据，取实例值或占位符
    _v = _get(values, "Name of 'Custom' assignment function")
    if _v not in (None, ''):
        parts.append("Name of 'Custom' assignment function function name = " + _one(_v))
    # Threshold for assigning source to central tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for assigning source to central tracks")
    if _v in (None, ''):
        parts.append("Threshold for assigning source to central tracks = [1 Inf]*30.0")
    else:
        parts.append("Threshold for assigning source to central tracks = " + _one(_v))
    # Maximum number of central tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of central tracks")
    if _v in (None, ''):
        parts.append("Maximum number of central tracks = 100")
    else:
        parts.append("Maximum number of central tracks = " + _one(_v))
    # Maximum number of source configurations：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of source configurations")
    if _v in (None, ''):
        parts.append("Maximum number of source configurations = 20")
    else:
        parts.append("Maximum number of source configurations = " + _one(_v))
    # Source configurations：要填值或数据，取实例值或占位符
    _v = _get(values, "Source configurations")
    if _v in (None, ''):
        parts.append("Configuration of source systems = struct('SourceIndex',1)")
    else:
        parts.append("Configuration of source systems = " + _one(_v))
    # Update source configurations with time：开关量，if/else 分支
    _v = _get(values, "Update source configurations with time")
    if _v is None:
        parts.append("Update source configurations with time = off")
    elif _on(_v):
        parts.append("Update source configurations with time = on")
    else:
        parts.append("Update source configurations with time = off")
    # Track state parameters：要填值或数据，取实例值或占位符
    _v = _get(values, "Track state parameters")
    if _v not in (None, ''):
        parts.append("Parameters of track state reference frame = " + _one(_v))
    # Update track state parameters with time：开关量，if/else 分支
    _v = _get(values, "Update track state parameters with time")
    if _v is None:
        parts.append("Update track state parameters with time = off")
    elif _on(_v):
        parts.append("Update track state parameters with time = on")
    else:
        parts.append("Update track state parameters with time = off")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    elif _same(_v, "Code Generation"):
        parts.append("Type of simulation to run = Code Generation")
    else:
        parts.append("Type of simulation to run = " + _one(_v))
    # Confirmation threshold [M N]：要填值或数据，取实例值或占位符
    _v = _get(values, "Confirmation threshold [M N]")
    if _v in (None, ''):
        parts.append("Threshold for central track confirmation = [2 3]")
    else:
        parts.append("Threshold for central track confirmation = " + _one(_v))
    # Deletion threshold [P Q]：要填值或数据，取实例值或占位符
    _v = _get(values, "Deletion threshold [P Q]")
    if _v in (None, ''):
        parts.append("Threshold for central track deletion = [5 5]")
    else:
        parts.append("Threshold for central track deletion = " + _one(_v))
    # Central track state size：要填值或数据，取实例值或占位符
    _v = _get(values, "Central track state size")
    if _v in (None, ''):
        parts.append("Central track state size = 6")
    else:
        parts.append("Central track state size = " + _one(_v))
    # Central track object attributes：要填值或数据，取实例值或占位符
    _v = _get(values, "Central track object attributes")
    if _v not in (None, ''):
        parts.append("Central track object attributes = " + _one(_v))
    # State transition function：选择量，按文档取值分支
    _v = _get(values, "State transition function")
    if _v is None:
        parts.append("State transition function = constvel")
    elif _same(_v, "constvel"):
        parts.append("State transition function = constvel")
    elif _same(_v, "function name"):
        parts.append("State transition function = function name")
    else:
        parts.append("State transition function = " + _one(_v))
    # State transition Jacobian function：要填值或数据，取实例值或占位符
    _v = _get(values, "State transition Jacobian function")
    if _v not in (None, ''):
        parts.append("State transition Jacobian function function name = " + _one(_v))
    # Process noise matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Process noise matrix")
    if _v in (None, ''):
        parts.append("Process noise matrix = eye(3)")
    else:
        parts.append("Process noise matrix = " + _one(_v))
    # Enable additive process noise：开关量，if/else 分支
    _v = _get(values, "Enable additive process noise")
    if _v is None:
        parts.append("Enable additive process noise = off")
    elif _on(_v):
        parts.append("Enable additive process noise = on")
    else:
        parts.append("Enable additive process noise = off")
    # State fusion function：选择量，按文档取值分支
    _v = _get(values, "State fusion function")
    if _v is None:
        parts.append("State fusion function = Cross")
    elif _same(_v, "Cross"):
        parts.append("State fusion function = Cross")
    elif _same(_v, "Intersection"):
        parts.append("State fusion function = Intersection")
    elif _same(_v, "Custom"):
        parts.append("State fusion function = Custom")
    else:
        parts.append("State fusion function = " + _one(_v))
    # Name of 'Custom' fusion function：要填值或数据，取实例值或占位符
    _v = _get(values, "Name of 'Custom' fusion function")
    if _v not in (None, ''):
        parts.append("Name of custom assignment function function name = " + _one(_v))
    # State fusion parameters source：选择量，按文档取值分支
    _v = _get(values, "State fusion parameters source")
    if _v is None:
        parts.append("State fusion parameters source = Auto")
    elif _same(_v, "Auto"):
        parts.append("State fusion parameters source = Auto")
    elif _same(_v, "Property"):
        parts.append("State fusion parameters source = Property")
    else:
        parts.append("State fusion parameters source = " + _one(_v))
    # Cross covariance factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Cross covariance factor")
    if _v in (None, ''):
        parts.append("Cross covariance factor = 0.4")
    else:
        parts.append("Cross covariance factor = " + _one(_v))
    # Optimize covariance based on：选择量，按文档取值分支
    _v = _get(values, "Optimize covariance based on")
    if _v is None:
        parts.append("Intersection algorithm criteria = det")
    elif _same(_v, "det"):
        parts.append("Intersection algorithm criteria = det")
    elif _same(_v, "trace"):
        parts.append("Intersection algorithm criteria = trace")
    else:
        parts.append("Intersection algorithm criteria = " + _one(_v))
    # State fusion custom algorithm parameters：要填值或数据，取实例值或占位符
    _v = _get(values, "State fusion custom algorithm parameters")
    if _v not in (None, ''):
        parts.append("State fusion custom algorithm parameters MATLAB variable = " + _one(_v))
    # Fuse only confirmed source tracks：开关量，if/else 分支
    _v = _get(values, "Fuse only confirmed source tracks")
    if _v is None:
        parts.append("Fuse only confirmed source tracks = on")
    elif _on(_v):
        parts.append("Fuse only confirmed source tracks = on")
    else:
        parts.append("Fuse only confirmed source tracks = off")
    # Fuse coasted source tracks：开关量，if/else 分支
    _v = _get(values, "Fuse coasted source tracks")
    if _v is None:
        parts.append("Fuse only confirmed source tracks = off")
    elif _on(_v):
        parts.append("Fuse only confirmed source tracks = on")
    else:
        parts.append("Fuse only confirmed source tracks = off")
    # Prediction time source：选择量，按文档取值分支
    _v = _get(values, "Prediction time source")
    if _v is None:
        parts.append("Source of prediction time = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of prediction time = Auto")
    elif _same(_v, "Input port"):
        parts.append("Source of prediction time = Input port")
    else:
        parts.append("Source of prediction time = " + _one(_v))
    # Enable tentative tracks output：开关量，if/else 分支
    _v = _get(values, "Enable tentative tracks output")
    if _v is None:
        parts.append("Enable output port for tentative tracks = off")
    elif _on(_v):
        parts.append("Enable output port for tentative tracks = on")
    else:
        parts.append("Enable output port for tentative tracks = off")
    # Enable all tracks output：开关量，if/else 分支
    _v = _get(values, "Enable all tracks output")
    if _v is None:
        parts.append("Enable output port for all tracks = off")
    elif _on(_v):
        parts.append("Enable output port for all tracks = on")
    else:
        parts.append("Enable output port for all tracks = off")
    # Enable information output：开关量，if/else 分支
    _v = _get(values, "Enable information output")
    if _v is None:
        parts.append("Enable output port for analysis information = off")
    elif _on(_v):
        parts.append("Enable output port for analysis information = on")
    else:
        parts.append("Enable output port for analysis information = off")
    # Source of output bus name：选择量，按文档取值分支
    _v = _get(values, "Source of output bus name")
    if _v is None:
        parts.append("Source of output track bus name = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of output track bus name = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of output track bus name = Property")
    else:
        parts.append("Source of output track bus name = " + _one(_v))
    # Source of output info bus name：选择量，按文档取值分支
    _v = _get(values, "Source of output info bus name")
    if _v is None:
        parts.append("Source of output info bus name = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of output info bus name = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of output info bus name = Property")
    else:
        parts.append("Source of output info bus name = " + _one(_v))

