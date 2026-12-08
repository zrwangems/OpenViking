# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Automated Driving Toolbox/Multi_Object_Tracker.md
"""块描述：multiObjectTracker（Automated Driving Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "multiObjectTracker"
TITLE = "Multi-Object Tracker"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Multi_Object_Tracker.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Create and manage tracks of multiple objects"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Multi-Object Tracker block initializes, confirms, predicts, corrects, and deletes the tracks of moving objects."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Detections", "input", "Detection list Simulink bus containing MATLAB ® structure"),
    ("Prediction Time", "input", "Track update time real scalar"),
    ("Cost Matrix", "input", "Cost matrix real-valued N t -by- N d matrix"),
    ("Detectable Track IDs", "input", "Detectable track IDs real-valued M -by-1 vector | real-valued M -by-2 matrix"),
    ("State Parameters", "input", "Track state parameters Simulink bus containing MATLAB structure"),
    ("Confirmed Tracks", "output", "Confirmed tracks Simulink bus containing MATLAB structure"),
    ("Tentative Tracks", "output", "Tentative tracks Simulink bus containing MATLAB structure"),
    ("All Tracks", "output", "All tracks Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Tracker identifier", "Tracker identifier", "Unique tracker identifier", "value", "0"),
    ("Filter initialization function name", "Filter initialization function name", "Kalman filter initialization function", "choice", "initcvkf"),
    ("Threshold for assigning detections to tracks", "Threshold for assigning detections to tracks", "Detection assignment threshold", "value", "30.0"),
    ("M and N for the M-out-of-N confirmation", "M and N for the M-out-of-N confirmation", "Confirmation parameters for track creation", "value", "[2,3]"),
    ("P and R for the P-out-of-R deletion", "P and R for the P-out-of-R deletion", "Track deletion threshold", "value", "[5 5]"),
    ("Maximum number of tracks", "Maximum number of tracks", "Maximum number of tracks", "value", "200"),
    ("Maximum number of sensors", "Maximum number of sensors", "Maximum number of sensors", "value", "20"),
    ("Out-of-sequence measurements handling", "Out-of-sequence measurements handling", "Out-of-sequence measurements handling", "choice", "Terminate"),
    ("Track state parameters", "Track state parameters", "Parameters of track state reference frame", "value", None),
    ("Update track state parameters with time", "Update track state parameters with time", "Update track state parameters with time", "toggle", "off"),
    ("Prediction time source", "Prediction time source", "Source for prediction time", "choice", "Input port"),
    ("Enable cost matrix input", "Enable cost matrix input", "Enable input port for cost matrix", "toggle", "off"),
    ("Enable detectable track IDs input", "Enable detectable track IDs input", "Enable detectable track IDs input", "toggle", "off"),
    ("Source of output bus name", "Source of output bus name", "Source of output bus name", "choice", "Auto"),
    ("Specify an output bus name", "Specify an output bus name", "Name of output bus no default", "value", None),
    ("Enable tentative tracks output", "Enable tentative tracks output", "Enable output port for tentative tracks", "toggle", "off"),
    ("Enable all tracks output", "Enable all tracks output", "Enable output port for all tracks", "toggle", "off"),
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
    # Tracker identifier：要填值或数据，取实例值或占位符
    _v = _get(values, "Tracker identifier")
    if _v in (None, ''):
        parts.append("Unique tracker identifier = 0")
    else:
        parts.append("Unique tracker identifier = " + _one(_v))
    # Filter initialization function name：选择量，按文档取值分支
    _v = _get(values, "Filter initialization function name")
    if _v is None:
        parts.append("Kalman filter initialization function = initcvkf")
    elif _same(_v, "initcvkf"):
        parts.append("Kalman filter initialization function = initcvkf")
    elif _same(_v, "function name"):
        parts.append("Kalman filter initialization function = function name")
    else:
        parts.append("Kalman filter initialization function = " + _one(_v))
    # Threshold for assigning detections to tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for assigning detections to tracks")
    if _v in (None, ''):
        parts.append("Detection assignment threshold = 30.0")
    else:
        parts.append("Detection assignment threshold = " + _one(_v))
    # M and N for the M-out-of-N confirmation：要填值或数据，取实例值或占位符
    _v = _get(values, "M and N for the M-out-of-N confirmation")
    if _v in (None, ''):
        parts.append("Confirmation parameters for track creation = [2,3]")
    else:
        parts.append("Confirmation parameters for track creation = " + _one(_v))
    # P and R for the P-out-of-R deletion：要填值或数据，取实例值或占位符
    _v = _get(values, "P and R for the P-out-of-R deletion")
    if _v in (None, ''):
        parts.append("Track deletion threshold = [5 5]")
    else:
        parts.append("Track deletion threshold = " + _one(_v))
    # Maximum number of tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of tracks")
    if _v in (None, ''):
        parts.append("Maximum number of tracks = 200")
    else:
        parts.append("Maximum number of tracks = " + _one(_v))
    # Maximum number of sensors：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of sensors")
    if _v in (None, ''):
        parts.append("Maximum number of sensors = 20")
    else:
        parts.append("Maximum number of sensors = " + _one(_v))
    # Out-of-sequence measurements handling：选择量，按文档取值分支
    _v = _get(values, "Out-of-sequence measurements handling")
    if _v is None:
        parts.append("Out-of-sequence measurements handling = Terminate")
    elif _same(_v, "Terminate"):
        parts.append("Out-of-sequence measurements handling = Terminate")
    elif _same(_v, "neglect"):
        parts.append("Out-of-sequence measurements handling = neglect")
    else:
        parts.append("Out-of-sequence measurements handling = " + _one(_v))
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
    # Prediction time source：选择量，按文档取值分支
    _v = _get(values, "Prediction time source")
    if _v is None:
        parts.append("Source for prediction time = Input port")
    elif _same(_v, "Input port"):
        parts.append("Source for prediction time = Input port")
    elif _same(_v, "Auto"):
        parts.append("Source for prediction time = Auto")
    else:
        parts.append("Source for prediction time = " + _one(_v))
    # Enable cost matrix input：开关量，if/else 分支
    _v = _get(values, "Enable cost matrix input")
    if _v is None:
        parts.append("Enable input port for cost matrix = off")
    elif _on(_v):
        parts.append("Enable input port for cost matrix = on")
    else:
        parts.append("Enable input port for cost matrix = off")
    # Enable detectable track IDs input：开关量，if/else 分支
    _v = _get(values, "Enable detectable track IDs input")
    if _v is None:
        parts.append("Enable detectable track IDs input = off")
    elif _on(_v):
        parts.append("Enable detectable track IDs input = on")
    else:
        parts.append("Enable detectable track IDs input = off")
    # Source of output bus name：选择量，按文档取值分支
    _v = _get(values, "Source of output bus name")
    if _v is None:
        parts.append("Source of output bus name = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of output bus name = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of output bus name = Property")
    else:
        parts.append("Source of output bus name = " + _one(_v))
    # Specify an output bus name：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify an output bus name")
    if _v not in (None, ''):
        parts.append("Name of output bus no default = " + _one(_v))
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

