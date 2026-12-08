# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Sensor Fusion and Tracking Toolbox/Multi-Object Tracking Algorithms/Track_Oriented_Multi_Hypothesis_Tracker.md
"""块描述：fusion.simulink.trackerTOMHT（Sensor Fusion and Tracking Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.simulink.trackerTOMHT"
TITLE = "Track-Oriented Multi-Hypothesis Tracker"
TOOLBOX = "Sensor Fusion and Tracking Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Sensor Fusion and Tracking Toolbox/Multi-Object Tracking Algorithms/Track_Oriented_Multi_Hypothesis_Tracker.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Track-Oriented Multi-Hypothesis Tracker"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Track-Oriented Multi-Hypothesis Tracker block processes detections of multi targets from multiple sensors. The tracker block initializes, confirms, predicts, corrects, and deletes tracks."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Detections", "input", "Detection list Simulink ® bus containing MATLAB ® structure"),
    ("Prediction Time", "input", "Track update time real scalar"),
    ("Cost Matrix", "input", "Cost matrix real-valued N -by- M matrix"),
    ("Detectable BranchIDs", "input", "Detectable Branch IDs real-valued M -by-1 vector | real-valued M -by-2 matrix"),
    ("State Parameters", "input", "Track state parameters Simulink bus containing MATLAB structure"),
    ("Confirmed Tracks", "output", "Confirmed tracks Simulink bus containing MATLAB structure"),
    ("Tentative Tracks", "output", "Tentative tracks Simulink bus containing MATLAB structure"),
    ("All Tracks", "output", "Confirmed and tentative tracks Simulink bus containing MATLAB structure"),
    ("Info", "output", "Additional information for analyzing track updates Simulink bus containing MATLAB structure"),
    ("All Branches", "output", "All branches Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Tracker identifier", "Tracker identifier", "Unique tracker identifier", "value", "0"),
    ("Filter initialization function", "Filter initialization function", "Filter initialization function", "choice", "@initcvekf"),
    ("Threshold for assigning detections to tracks", "Threshold for assigning detections to tracks", "Threshold for assigning detections to tracks 30*[0.3 0.7 1", "value", "Inf]"),
    ("Maximum number of tracks", "Maximum number of tracks", "Maximum number of tracks", "value", "100"),
    ("Maximum number of sensors", "Maximum number of sensors", "Maximum number of sensors", "value", "20"),
    ("Out-of-sequence measurements handling", "Out-of-sequence measurements handling", "Out-of-sequence measurements handling", "choice", "Terminate"),
    ("Track state parameters", "Track state parameters", "Parameters of track state reference frame", "value", None),
    ("Update track state parameters with time", "Update track state parameters with time", "Update track state parameters with time", "toggle", "off"),
    ("Track output method", "Track output method", "Track output method", "choice", "'Tracks'"),
    ("Simulate using", "Simulate using", "Type of simulation to run Interpreted", "choice", "Execution"),
    ("Maximum number of hypotheses to be maintained", "Maximum number of hypotheses to be maintained", "Maximum number of hypotheses to be maintained", "value", "5"),
    ("Maximum number of track branches per track", "Maximum number of track branches per track", "Maximum number of track branches per track", "value", "3"),
    ("Maximum number of scans maintained in the branch history", "Maximum number of scans maintained in the branch history", "Maximum number of scans maintained in the branch history", "value", "4"),
    ("Minimum probability required to keep a branch", "Minimum probability required to keep a branch", "Minimum probability required to keep a branch", "value", ".001"),
    ("N-scan pruning method", "N-scan pruning method", "N-scan pruning method", "choice", "'None'"),
    ("Confirmation threshold [positive scalar]", "Confirmation threshold [positive scalar]", "Minimum score required to confirm track", "value", "20"),
    ("Deletion threshold [negative scalar]", "Deletion threshold [negative scalar]", "Maximum score drop for track deletion", "value", "-7"),
    ("Probability of detection used for track score", "Probability of detection used for track score", "Probability of detection used for track score", "value", "0.9"),
    ("Rate of false positives used for track score", "Rate of false positives used for track score", "Probability of false alarm used for track score", "value", "1e-6"),
    ("Volume of the sensor's detection bin", "Volume of the sensor's detection bin", "Volume of sensor measurement bin", "value", "1"),
    ("Rate of new tracks per unit volume", "Rate of new tracks per unit volume", "Rate of new tracks per unit volume", "value", "1"),
    ("Prediction time source", "Prediction time source", "Source of prediction time", "choice", "Auto"),
    ("Enable cost matrix input", "Enable cost matrix input", "Enable input port for cost matrix", "toggle", "off"),
    ("Enable detectable branch IDs input", "Enable detectable branch IDs input", "Enable detectable branch IDs input", "toggle", "off"),
    ("Enable tentative tracks output", "Enable tentative tracks output", "Enable output port for tentative tracks", "toggle", "off"),
    ("Enable all tracks output", "Enable all tracks output", "Enable output port for all tracks", "toggle", "off"),
    ("Enable information output", "Enable information output", "Enable output port for analysis information", "toggle", "off"),
    ("Enable all branches output", "Enable all branches output", "Enable output port for all branches", "toggle", "off"),
    ("Source of output bus name", "Source of output bus name", "Source of output track bus name", "choice", "Auto"),
    ("Source of output info bus name", "Source of output info bus name", "Source of output information bus name", "choice", "Auto"),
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
    # Filter initialization function：选择量，按文档取值分支
    _v = _get(values, "Filter initialization function")
    if _v is None:
        parts.append("Filter initialization function = @initcvekf")
    elif _same(_v, "@initcvekf"):
        parts.append("Filter initialization function = @initcvekf")
    elif _same(_v, "function name"):
        parts.append("Filter initialization function = function name")
    else:
        parts.append("Filter initialization function = " + _one(_v))
    # Threshold for assigning detections to tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for assigning detections to tracks")
    if _v in (None, ''):
        parts.append("Threshold for assigning detections to tracks 30*[0.3 0.7 1 = Inf]")
    else:
        parts.append("Threshold for assigning detections to tracks 30*[0.3 0.7 1 = " + _one(_v))
    # Maximum number of tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of tracks")
    if _v in (None, ''):
        parts.append("Maximum number of tracks = 100")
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
    # Track output method：选择量，按文档取值分支
    _v = _get(values, "Track output method")
    if _v is None:
        parts.append("Track output method = 'Tracks'")
    elif _same(_v, "'Tracks'"):
        parts.append("Track output method = 'Tracks'")
    elif _same(_v, "'Hypothesis'"):
        parts.append("Track output method = 'Hypothesis'")
    elif _same(_v, "'Clusters'"):
        parts.append("Track output method = 'Clusters'")
    else:
        parts.append("Track output method = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("Type of simulation to run Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("Type of simulation to run Interpreted = Code Generation")
    else:
        parts.append("Type of simulation to run Interpreted = " + _one(_v))
    # Maximum number of hypotheses to be maintained：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of hypotheses to be maintained")
    if _v in (None, ''):
        parts.append("Maximum number of hypotheses to be maintained = 5")
    else:
        parts.append("Maximum number of hypotheses to be maintained = " + _one(_v))
    # Maximum number of track branches per track：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of track branches per track")
    if _v in (None, ''):
        parts.append("Maximum number of track branches per track = 3")
    else:
        parts.append("Maximum number of track branches per track = " + _one(_v))
    # Maximum number of scans maintained in the branch history：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of scans maintained in the branch history")
    if _v in (None, ''):
        parts.append("Maximum number of scans maintained in the branch history = 4")
    else:
        parts.append("Maximum number of scans maintained in the branch history = " + _one(_v))
    # Minimum probability required to keep a branch：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum probability required to keep a branch")
    if _v in (None, ''):
        parts.append("Minimum probability required to keep a branch = .001")
    else:
        parts.append("Minimum probability required to keep a branch = " + _one(_v))
    # N-scan pruning method：选择量，按文档取值分支
    _v = _get(values, "N-scan pruning method")
    if _v is None:
        parts.append("N-scan pruning method = 'None'")
    elif _same(_v, "'None'"):
        parts.append("N-scan pruning method = 'None'")
    elif _same(_v, "'Hypothesis'"):
        parts.append("N-scan pruning method = 'Hypothesis'")
    else:
        parts.append("N-scan pruning method = " + _one(_v))
    # Confirmation threshold [positive scalar]：要填值或数据，取实例值或占位符
    _v = _get(values, "Confirmation threshold [positive scalar]")
    if _v in (None, ''):
        parts.append("Minimum score required to confirm track = 20")
    else:
        parts.append("Minimum score required to confirm track = " + _one(_v))
    # Deletion threshold [negative scalar]：要填值或数据，取实例值或占位符
    _v = _get(values, "Deletion threshold [negative scalar]")
    if _v in (None, ''):
        parts.append("Maximum score drop for track deletion = -7")
    else:
        parts.append("Maximum score drop for track deletion = " + _one(_v))
    # Probability of detection used for track score：要填值或数据，取实例值或占位符
    _v = _get(values, "Probability of detection used for track score")
    if _v in (None, ''):
        parts.append("Probability of detection used for track score = 0.9")
    else:
        parts.append("Probability of detection used for track score = " + _one(_v))
    # Rate of false positives used for track score：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate of false positives used for track score")
    if _v in (None, ''):
        parts.append("Probability of false alarm used for track score = 1e-6")
    else:
        parts.append("Probability of false alarm used for track score = " + _one(_v))
    # Volume of the sensor's detection bin：要填值或数据，取实例值或占位符
    _v = _get(values, "Volume of the sensor's detection bin")
    if _v in (None, ''):
        parts.append("Volume of sensor measurement bin = 1")
    else:
        parts.append("Volume of sensor measurement bin = " + _one(_v))
    # Rate of new tracks per unit volume：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate of new tracks per unit volume")
    if _v in (None, ''):
        parts.append("Rate of new tracks per unit volume = 1")
    else:
        parts.append("Rate of new tracks per unit volume = " + _one(_v))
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
    # Enable cost matrix input：开关量，if/else 分支
    _v = _get(values, "Enable cost matrix input")
    if _v is None:
        parts.append("Enable input port for cost matrix = off")
    elif _on(_v):
        parts.append("Enable input port for cost matrix = on")
    else:
        parts.append("Enable input port for cost matrix = off")
    # Enable detectable branch IDs input：开关量，if/else 分支
    _v = _get(values, "Enable detectable branch IDs input")
    if _v is None:
        parts.append("Enable detectable branch IDs input = off")
    elif _on(_v):
        parts.append("Enable detectable branch IDs input = on")
    else:
        parts.append("Enable detectable branch IDs input = off")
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
    # Enable all branches output：开关量，if/else 分支
    _v = _get(values, "Enable all branches output")
    if _v is None:
        parts.append("Enable output port for all branches = off")
    elif _on(_v):
        parts.append("Enable output port for all branches = on")
    else:
        parts.append("Enable output port for all branches = off")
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
        parts.append("Source of output information bus name = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source of output information bus name = Auto")
    elif _same(_v, "Property"):
        parts.append("Source of output information bus name = Property")
    else:
        parts.append("Source of output information bus name = " + _one(_v))

