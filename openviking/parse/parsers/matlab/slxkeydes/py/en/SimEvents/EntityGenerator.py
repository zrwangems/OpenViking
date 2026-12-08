# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/SimEvents/Entity_Generator.md
"""块描述：EntityGenerator（SimEvents，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "EntityGenerator"
TITLE = "Entity Generator"
TOOLBOX = "SimEvents"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "SimEvents/Entity_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate entities"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Entity Generator block generates entities. Entities are discrete items of interest that you can define in a discrete-event simulation. An entity can carry scalar, bus, or vector data. The meaning of an entity depends on the model."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input to trigger entity generation upon arrival of events scalar | vector | matrix"),
    ("Port_2", "input", "Input for the signal that determines the intergeneration time value for the next entity generation scalar | vector | matrix"),
    ("Port_1", "output", "Output generated entity scalar | vector | matrix"),
    ("Port_d", "output", "Number of entities that have departed the block scalar"),
    ("Port_pe", "output", "Pending entity in block off | on"),
    ("Port_w", "output", "Average intergeneration time off | on"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Generation method", "Generation method", "Select the method of entity generation", "choice", "Time-based"),
    ("Time source", "Time source", "Select the source of the intergeneration time", "choice", "Dialog"),
    ("Period", "Period", "Define the period between the generation of entities", "value", "1"),
    ("Intergeneration time action", "Intergeneration time action", "Specify the time between entity generations dt =", "choice", "rand(1,1)"),
    ("Generate entity at simulation start", "Generate entity at simulation start", "Generate an entity at the start of the simulation", "toggle", "on"),
    ("Entity type", "Entity type", "Choose the type of entity to generate", "value", None),
    ("Entity priority", "Entity priority", "Specify the priority of the generated entity", "value", "300"),
    ("Entity type name", "Entity type name", "Specify the name of the generated entity", "value", "Entity"),
    ("Data initial value", "Data initial value", "Specify the initial value of anonymous entity data", "value", "0"),
    ("Attribute Name", "Attribute Name", "Define the name of the generated entity attribute", "value", "Attribute1"),
    ("Attribute Initial Value", "Attribute Initial Value", "Define the generated entity attribute initial value", "value", "1"),
    ("Event actions", "Event actions", "Specify the behavior of the entity on certain events", "choice", "Generate"),
    ("Number of entities departed, d", "Number of entities departed, d", "Outputs the number of entities that have departed the block", "toggle", "off"),
    ("Pending entity present in block, pe", "Pending entity present in block, pe", "Pending entities", "toggle", "off"),
    ("Average intergeneration time, w", "Average intergeneration time, w", "Average time between generation of entities", "toggle", "off"),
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
    # Generation method：选择量，按文档取值分支
    _v = _get(values, "Generation method")
    if _v is None:
        parts.append("Select the method of entity generation = Time-based")
    elif _same(_v, "Time-based"):
        parts.append("Select the method of entity generation = Time-based")
    elif _same(_v, "Event-based"):
        parts.append("Select the method of entity generation = Event-based")
    else:
        parts.append("Select the method of entity generation = " + _one(_v))
    # Time source：选择量，按文档取值分支
    _v = _get(values, "Time source")
    if _v is None:
        parts.append("Select the source of the intergeneration time = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Select the source of the intergeneration time = Dialog")
    elif _same(_v, "Signal port"):
        parts.append("Select the source of the intergeneration time = Signal port")
    elif _same(_v, "MATLAB action"):
        parts.append("Select the source of the intergeneration time = MATLAB action")
    else:
        parts.append("Select the source of the intergeneration time = " + _one(_v))
    # Period：要填值或数据，取实例值或占位符
    _v = _get(values, "Period")
    if _v in (None, ''):
        parts.append("Define the period between the generation of entities = 1")
    else:
        parts.append("Define the period between the generation of entities = " + _one(_v))
    # Intergeneration time action：选择量，按文档取值分支
    _v = _get(values, "Intergeneration time action")
    if _v is None:
        parts.append("Specify the time between entity generations dt = = rand(1,1)")
    elif _same(_v, "rand(1,1)"):
        parts.append("Specify the time between entity generations dt = = rand(1,1)")
    elif _same(_v, "MATLAB code"):
        parts.append("Specify the time between entity generations dt = = MATLAB code")
    else:
        parts.append("Specify the time between entity generations dt = = " + _one(_v))
    # Generate entity at simulation start：开关量，if/else 分支
    _v = _get(values, "Generate entity at simulation start")
    if _v is None:
        parts.append("Generate an entity at the start of the simulation = on")
    elif _on(_v):
        parts.append("Generate an entity at the start of the simulation = on")
    else:
        parts.append("Generate an entity at the start of the simulation = off")
    # Entity type：要填值或数据，取实例值或占位符
    _v = _get(values, "Entity type")
    if _v not in (None, ''):
        parts.append("Choose the type of entity to generate = " + _one(_v))
    # Entity priority：要填值或数据，取实例值或占位符
    _v = _get(values, "Entity priority")
    if _v in (None, ''):
        parts.append("Specify the priority of the generated entity = 300")
    else:
        parts.append("Specify the priority of the generated entity = " + _one(_v))
    # Entity type name：要填值或数据，取实例值或占位符
    _v = _get(values, "Entity type name")
    if _v in (None, ''):
        parts.append("Specify the name of the generated entity = Entity")
    else:
        parts.append("Specify the name of the generated entity = " + _one(_v))
    # Data initial value：要填值或数据，取实例值或占位符
    _v = _get(values, "Data initial value")
    if _v in (None, ''):
        parts.append("Specify the initial value of anonymous entity data = 0")
    else:
        parts.append("Specify the initial value of anonymous entity data = " + _one(_v))
    # Attribute Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Attribute Name")
    if _v in (None, ''):
        parts.append("Define the name of the generated entity attribute = Attribute1")
    else:
        parts.append("Define the name of the generated entity attribute = " + _one(_v))
    # Attribute Initial Value：要填值或数据，取实例值或占位符
    _v = _get(values, "Attribute Initial Value")
    if _v in (None, ''):
        parts.append("Define the generated entity attribute initial value = 1")
    else:
        parts.append("Define the generated entity attribute initial value = " + _one(_v))
    # Event actions：选择量，按文档取值分支
    _v = _get(values, "Event actions")
    if _v is None:
        parts.append("Specify the behavior of the entity on certain events = Generate")
    elif _same(_v, "Generate"):
        parts.append("Specify the behavior of the entity on certain events = Generate")
    elif _same(_v, "Exit"):
        parts.append("Specify the behavior of the entity on certain events = Exit")
    else:
        parts.append("Specify the behavior of the entity on certain events = " + _one(_v))
    # Number of entities departed, d：开关量，if/else 分支
    _v = _get(values, "Number of entities departed, d")
    if _v is None:
        parts.append("Outputs the number of entities that have departed the block = off")
    elif _on(_v):
        parts.append("Outputs the number of entities that have departed the block = on")
    else:
        parts.append("Outputs the number of entities that have departed the block = off")
    # Pending entity present in block, pe：开关量，if/else 分支
    _v = _get(values, "Pending entity present in block, pe")
    if _v is None:
        parts.append("Pending entities = off")
    elif _on(_v):
        parts.append("Pending entities = on")
    else:
        parts.append("Pending entities = off")
    # Average intergeneration time, w：开关量，if/else 分支
    _v = _get(values, "Average intergeneration time, w")
    if _v is None:
        parts.append("Average time between generation of entities = off")
    elif _on(_v):
        parts.append("Average time between generation of entities = on")
    else:
        parts.append("Average time between generation of entities = off")

