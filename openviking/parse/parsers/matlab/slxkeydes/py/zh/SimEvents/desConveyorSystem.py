# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/SimEvents/Conveyor_System.md
"""块描述：desConveyorSystem（SimEvents，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "desConveyorSystem"
TITLE = "Conveyor System"
TOOLBOX = "SimEvents"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "SimEvents/Conveyor_System.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "传输实体"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Conveyor System 模块在输送机表面上运输实体。实体通过滑入输送机表面进入模块，并通过滑出输送机表面离开模块。您可以指定输送机的速度。如果输送机速度是可变的，则模块上会出现第二个输入端口，用于接受携带数据以指定新输送机速度的匿名实体。使用此模块对涉及生产系统或物流系统的运输应用进行建模。 在 Conveyor System 模块中： 您可以指定输送机的速度和表面长度。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "传入实体 scalar | vector | matrix"),
    ("S", "input", "传入匿名实体 scalar"),
    ("Port_1", "output", "离开实体 scalar | vector | matrix"),
    ("Port_d", "output", "已离开实体数量 off | on"),
    ("Port_n", "output", "模块中的实体数量 off | on"),
    ("Port_pe", "output", "模块中的待处理实体 off | on"),
    ("Port_s", "output", "输送机速度 off | on"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Conveyor length", "Conveyor length", "表面长度", "choice", "100"),
    ("Conveyor speed", "Conveyor speed", "输送机表面的速度", "choice", "1000"),
    ("Minimum distance between entities", "Minimum distance between entities", "最小物理间距", "choice", "0"),
    ("Entity length source", "Entity length source", "实体长度来源", "choice", "Dialog"),
    ("Entity length value", "Entity length value", "实体长度", "choice", "1"),
    ("Entity length attribute name", "Entity length attribute name", "实体长度属性名称", "value", "Length"),
    ("Blocked output behavior", "Blocked output behavior", "输出阻塞时的行为", "choice", "Accumulate"),
    ("Error if conveyor full", "Error if conveyor full", "达到最大实体数量时的输送机行为", "toggle", "on"),
    ("Variable conveyor speed", "Variable conveyor speed", "恒定或可变输送机速度", "toggle", "off"),
    ("Number of entities departed, d", "Number of entities departed, d", "已离开实体数量", "toggle", "off"),
    ("Number of entities in block, n", "Number of entities in block, n", "现有实体数量", "toggle", "off"),
    ("Pending entity in block, pe", "Pending entity in block, pe", "待处理实体", "toggle", "off"),
    ("Number of entities extracted, ex", "Number of entities extracted, ex", "从该模块中提取的实体数", "toggle", "off"),
    ("Conveyor speed, s", "Conveyor speed, s", "仿真持续期间的传送带速度", "toggle", "off"),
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
    # Conveyor length：选择量，按文档取值分支
    _v = _get(values, "Conveyor length")
    if _v is None:
        parts.append("表面长度 = 100")
    elif _same(_v, "100"):
        parts.append("表面长度 = 100")
    elif _same(_v, "numeric"):
        parts.append("表面长度 = numeric")
    else:
        parts.append("表面长度 = " + _one(_v))
    # Conveyor speed：选择量，按文档取值分支
    _v = _get(values, "Conveyor speed")
    if _v is None:
        parts.append("输送机表面的速度 = 1000")
    elif _same(_v, "1000"):
        parts.append("输送机表面的速度 = 1000")
    elif _same(_v, "numeric"):
        parts.append("输送机表面的速度 = numeric")
    else:
        parts.append("输送机表面的速度 = " + _one(_v))
    # Minimum distance between entities：选择量，按文档取值分支
    _v = _get(values, "Minimum distance between entities")
    if _v is None:
        parts.append("最小物理间距 = 0")
    elif _same(_v, "0"):
        parts.append("最小物理间距 = 0")
    elif _same(_v, "numeric"):
        parts.append("最小物理间距 = numeric")
    else:
        parts.append("最小物理间距 = " + _one(_v))
    # Entity length source：选择量，按文档取值分支
    _v = _get(values, "Entity length source")
    if _v is None:
        parts.append("实体长度来源 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("实体长度来源 = Dialog")
    elif _same(_v, "Attribute"):
        parts.append("实体长度来源 = Attribute")
    else:
        parts.append("实体长度来源 = " + _one(_v))
    # Entity length value：选择量，按文档取值分支
    _v = _get(values, "Entity length value")
    if _v is None:
        parts.append("实体长度 = 1")
    elif _same(_v, "1"):
        parts.append("实体长度 = 1")
    elif _same(_v, "numeric"):
        parts.append("实体长度 = numeric")
    else:
        parts.append("实体长度 = " + _one(_v))
    # Entity length attribute name：要填值或数据，取实例值或占位符
    _v = _get(values, "Entity length attribute name")
    if _v in (None, ''):
        parts.append("实体长度属性名称 = Length")
    else:
        parts.append("实体长度属性名称 = " + _one(_v))
    # Blocked output behavior：选择量，按文档取值分支
    _v = _get(values, "Blocked output behavior")
    if _v is None:
        parts.append("输出阻塞时的行为 = Accumulate")
    elif _same(_v, "Accumulate"):
        parts.append("输出阻塞时的行为 = Accumulate")
    elif _same(_v, "Pause"):
        parts.append("输出阻塞时的行为 = Pause")
    elif _same(_v, "Error"):
        parts.append("输出阻塞时的行为 = Error")
    else:
        parts.append("输出阻塞时的行为 = " + _one(_v))
    # Error if conveyor full：开关量，if/else 分支
    _v = _get(values, "Error if conveyor full")
    if _v is None:
        parts.append("达到最大实体数量时的输送机行为 = 开")
    elif _on(_v):
        parts.append("达到最大实体数量时的输送机行为 = 开")
    else:
        parts.append("达到最大实体数量时的输送机行为 = 关")
    # Variable conveyor speed：开关量，if/else 分支
    _v = _get(values, "Variable conveyor speed")
    if _v is None:
        parts.append("恒定或可变输送机速度 = 关")
    elif _on(_v):
        parts.append("恒定或可变输送机速度 = 开")
    else:
        parts.append("恒定或可变输送机速度 = 关")
    # Number of entities departed, d：开关量，if/else 分支
    _v = _get(values, "Number of entities departed, d")
    if _v is None:
        parts.append("已离开实体数量 = 关")
    elif _on(_v):
        parts.append("已离开实体数量 = 开")
    else:
        parts.append("已离开实体数量 = 关")
    # Number of entities in block, n：开关量，if/else 分支
    _v = _get(values, "Number of entities in block, n")
    if _v is None:
        parts.append("现有实体数量 = 关")
    elif _on(_v):
        parts.append("现有实体数量 = 开")
    else:
        parts.append("现有实体数量 = 关")
    # Pending entity in block, pe：开关量，if/else 分支
    _v = _get(values, "Pending entity in block, pe")
    if _v is None:
        parts.append("待处理实体 = 关")
    elif _on(_v):
        parts.append("待处理实体 = 开")
    else:
        parts.append("待处理实体 = 关")
    # Number of entities extracted, ex：开关量，if/else 分支
    _v = _get(values, "Number of entities extracted, ex")
    if _v is None:
        parts.append("从该模块中提取的实体数 = 关")
    elif _on(_v):
        parts.append("从该模块中提取的实体数 = 开")
    else:
        parts.append("从该模块中提取的实体数 = 关")
    # Conveyor speed, s：开关量，if/else 分支
    _v = _get(values, "Conveyor speed, s")
    if _v is None:
        parts.append("仿真持续期间的传送带速度 = 关")
    elif _on(_v):
        parts.append("仿真持续期间的传送带速度 = 开")
    else:
        parts.append("仿真持续期间的传送带速度 = 关")

