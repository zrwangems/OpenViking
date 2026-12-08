# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Automated Driving Toolbox/RoadRunner Scenario/RoadRunner_Scenario_Reader.md
"""块描述：RoadRunner Scenario Reader（Automated Driving Toolbox，中文）。

key 由块本身算出（source_block）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "RoadRunner Scenario Reader"
TITLE = "RoadRunner Scenario Reader"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_block"
LANG = "zh"
SOURCE_DOCS = (
    "Automated Driving Toolbox/RoadRunner Scenario/RoadRunner_Scenario_Reader.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从 RoadRunner 场景读取所选主题"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "RoadRunner Scenario Reader 模块从 RoadRunner 场景读取所选主题。您可以将 Topic Category 参数设置为 Actor、Action、Sensor 或 Event。该模块以消息形式输出数据。 当您选择 Actor 主题时，模块输出与参与者关联的数据，例如 Actor Specifications 和 Actor Pose。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "参与者 ID scalar"),
    ("Message", "output", "来自场景的状态信息 Simulink message"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Topic Category", "Topic Category", "主题类别", "choice", "Actor"),
    ("Actor Type", "Actor Type", "场景中的 actor 类型 All", "choice", "Types"),
    ("Action Type", "Action Type", "动作类型 Path", "value", "Following"),
    ("Sensor View", "Sensor View", "从场景真值派生的传感器数据 Target", "choice", "Poses"),
    ("Event Type", "Event Type", "事件类型 User-Defined", "value", None),
    ("Topic", "Topic", "actor 数据，或通过传感器视图捕获的车道边界数据 Actor", "choice", "Specifications"),
    ("Filter", "Filter", "筛选条件", "choice", "Self"),
    ("Additional Relationship", "Additional Relationship", "与筛选后的实体的关系", "choice", "None"),
    ("Sensor ID", "Sensor ID", "传感器的唯一索引", "value", "1"),
    ("Sample Time", "Sample Time", "仿真的采样时间 positive real scalar", "value", None),
    ("Event Name", "Event Name", "事件名称 string", "value", None),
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
    # Topic Category：选择量，按文档取值分支
    _v = _get(values, "Topic Category")
    if _v is None:
        parts.append("主题类别 = Actor")
    elif _same(_v, "Actor"):
        parts.append("主题类别 = Actor")
    elif _same(_v, "Action"):
        parts.append("主题类别 = Action")
    elif _same(_v, "Sensor"):
        parts.append("主题类别 = Sensor")
    elif _same(_v, "Event"):
        parts.append("主题类别 = Event")
    else:
        parts.append("主题类别 = " + _one(_v))
    # Actor Type：选择量，按文档取值分支
    _v = _get(values, "Actor Type")
    if _v is None:
        parts.append("场景中的 actor 类型 All = Types")
    elif _same(_v, "Types"):
        parts.append("场景中的 actor 类型 All = Types")
    elif _same(_v, "Vehicle"):
        parts.append("场景中的 actor 类型 All = Vehicle")
    elif _same(_v, "Traffic Signal"):
        parts.append("场景中的 actor 类型 All = Traffic Signal")
    elif _same(_v, "Traffic Signal Controller"):
        parts.append("场景中的 actor 类型 All = Traffic Signal Controller")
    else:
        parts.append("场景中的 actor 类型 All = " + _one(_v))
    # Action Type：要填值或数据，取实例值或占位符
    _v = _get(values, "Action Type")
    if _v in (None, ''):
        parts.append("动作类型 Path = Following")
    else:
        parts.append("动作类型 Path = " + _one(_v))
    # Sensor View：选择量，按文档取值分支
    _v = _get(values, "Sensor View")
    if _v is None:
        parts.append("从场景真值派生的传感器数据 Target = Poses")
    elif _same(_v, "Poses"):
        parts.append("从场景真值派生的传感器数据 Target = Poses")
    elif _same(_v, "Target Poses For Host"):
        parts.append("从场景真值派生的传感器数据 Target = Target Poses For Host")
    elif _same(_v, "Lane Boundaries"):
        parts.append("从场景真值派生的传感器数据 Target = Lane Boundaries")
    elif _same(_v, "Target Poses And Lane Boundaries"):
        parts.append("从场景真值派生的传感器数据 Target = Target Poses And Lane Boundaries")
    else:
        parts.append("从场景真值派生的传感器数据 Target = " + _one(_v))
    # Event Type：要填值或数据，取实例值或占位符
    _v = _get(values, "Event Type")
    if _v not in (None, ''):
        parts.append("事件类型 User-Defined = " + _one(_v))
    # Topic：选择量，按文档取值分支
    _v = _get(values, "Topic")
    if _v is None:
        parts.append("actor 数据，或通过传感器视图捕获的车道边界数据 Actor = Specifications")
    elif _same(_v, "Specifications"):
        parts.append("actor 数据，或通过传感器视图捕获的车道边界数据 Actor = Specifications")
    elif _same(_v, "Actor Pose"):
        parts.append("actor 数据，或通过传感器视图捕获的车道边界数据 Actor = Actor Pose")
    elif _same(_v, "Actor Pose (Driving Scenario compatible)"):
        parts.append("actor 数据，或通过传感器视图捕获的车道边界数据 Actor = Actor Pose (Driving Scenario compatible)")
    elif _same(_v, "Actor Lane Location"):
        parts.append("actor 数据，或通过传感器视图捕获的车道边界数据 Actor = Actor Lane Location")
    elif _same(_v, "Vehicle Specifications"):
        parts.append("actor 数据，或通过传感器视图捕获的车道边界数据 Actor = Vehicle Specifications")
    else:
        parts.append("actor 数据，或通过传感器视图捕获的车道边界数据 Actor = " + _one(_v))
    # Filter：选择量，按文档取值分支
    _v = _get(values, "Filter")
    if _v is None:
        parts.append("筛选条件 = Self")
    elif _same(_v, "Self"):
        parts.append("筛选条件 = Self")
    elif _same(_v, "None"):
        parts.append("筛选条件 = None")
    elif _same(_v, "Actor ID (provided by input)"):
        parts.append("筛选条件 = Actor ID (provided by input)")
    else:
        parts.append("筛选条件 = " + _one(_v))
    # Additional Relationship：选择量，按文档取值分支
    _v = _get(values, "Additional Relationship")
    if _v is None:
        parts.append("与筛选后的实体的关系 = None")
    elif _same(_v, "None"):
        parts.append("与筛选后的实体的关系 = None")
    elif _same(_v, "Parent"):
        parts.append("与筛选后的实体的关系 = Parent")
    elif _same(_v, "Children"):
        parts.append("与筛选后的实体的关系 = Children")
    else:
        parts.append("与筛选后的实体的关系 = " + _one(_v))
    # Sensor ID：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor ID")
    if _v in (None, ''):
        parts.append("传感器的唯一索引 = 1")
    else:
        parts.append("传感器的唯一索引 = " + _one(_v))
    # Sample Time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample Time")
    if _v not in (None, ''):
        parts.append("仿真的采样时间 positive real scalar = " + _one(_v))
    # Event Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Event Name")
    if _v not in (None, ''):
        parts.append("事件名称 string = " + _one(_v))

