# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/SimEvents/Entity_Server.md
"""块描述：EntityServer（SimEvents，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "EntityServer"
TITLE = "Entity Server"
TOOLBOX = "SimEvents"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "SimEvents/Entity_Server.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Serve entities"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Entity Server block serves entities as they arrive. In a discrete-event simulation, a server stores entities for a length of time, called service time, and then attempts to output the entity."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input entity scalar | vector | matrix"),
    ("Port_2", "input", "Input signal port for service time source scalar"),
    ("Port_1", "output", "Output entity scalar | vector | matrix"),
    ("Port_d", "output", "Number of entities that have departed the block scalar"),
    ("Port_n", "output", "Number of entities that have not yet departed the block scalar"),
    ("Port_pe", "output", "Pending entity in block off | on"),
    ("Port_np", "output", "Number of pending entities off | on"),
    ("Port_w", "output", "Average wait time for entities in the block scalar"),
    ("Port_util", "output", "Outputs the average time the server is occupied scalar"),
    ("Port_p", "output", "Outputs the number of preempted entities scalar"),
    ("Port_ex", "output", "Number of entities extracted scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Capacity", "Capacity", "Specify the capacity of the server", "value", "1"),
    ("Service time source", "Service time source", "Choose the source to specify the service time", "choice", "Dialog"),
    ("Service time attribute name", "Service time attribute name", "Specify service time source attribute name", "value", "ServiceTime"),
    ("Service time value", "Service time value", "Specify the value of the service time", "value", "1"),
    ("Service time action", "Service time action", "Specify service time dt =", "choice", "rand(1,1)"),
    ("Event action", "Event action", "Specify the behavior of the entity in certain events", "choice", "Entry"),
    ("Permit preemption based on attribute", "Permit preemption based on attribute", "Enable preemption of entities", "toggle", "off"),
    ("Sorting attribute name", "Sorting attribute name", "Specify the name of the attribute used to determine the priority", "value", "entity"),
    ("Sorting direction", "Sorting direction", "Choose the direction of sorting the entities", "choice", "Ascending"),
    ("Write residual time to attribute", "Write residual time to attribute", "Save the residual service time from a preempted entity to an attribute", "toggle", "off"),
    ("Residual time attribute name", "Residual time attribute name", "Specify the name of the attribute to contain the residual service time of a preempted entity", "value", "ResidualTime"),
    ("Number of entities departed, d", "Number of entities departed, d", "Outputs the number of entities that have departed the block", "toggle", "off"),
    ("Number of entities in block, n", "Number of entities in block, n", "Outputs the number of entities present in the block, that are yet to depart", "toggle", "off"),
    ("Pending entity in block, pe", "Pending entity in block, pe", "Pending entities", "toggle", "off"),
    ("Number of pending entities, np", "Number of pending entities, np", "Number of Pending entities", "toggle", "off"),
    ("Average wait, w", "Average wait, w", "Outputs the average wait time", "toggle", "off"),
    ("Utilization, util", "Utilization, util", "Outputs the average time the server is occupied", "toggle", "off"),
    ("Number of entities preempted, p", "Number of entities preempted, p", "Outputs the number of preempted entities", "toggle", "off"),
    ("Number of entities extracted, ex", "Number of entities extracted, ex", "Number of entities extracted from this block", "toggle", "off"),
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
    # Capacity：要填值或数据，取实例值或占位符
    _v = _get(values, "Capacity")
    if _v in (None, ''):
        parts.append("Specify the capacity of the server = 1")
    else:
        parts.append("Specify the capacity of the server = " + _one(_v))
    # Service time source：选择量，按文档取值分支
    _v = _get(values, "Service time source")
    if _v is None:
        parts.append("Choose the source to specify the service time = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Choose the source to specify the service time = Dialog")
    elif _same(_v, "Signal port"):
        parts.append("Choose the source to specify the service time = Signal port")
    elif _same(_v, "Attribute"):
        parts.append("Choose the source to specify the service time = Attribute")
    elif _same(_v, "MATLAB action"):
        parts.append("Choose the source to specify the service time = MATLAB action")
    else:
        parts.append("Choose the source to specify the service time = " + _one(_v))
    # Service time attribute name：要填值或数据，取实例值或占位符
    _v = _get(values, "Service time attribute name")
    if _v in (None, ''):
        parts.append("Specify service time source attribute name = ServiceTime")
    else:
        parts.append("Specify service time source attribute name = " + _one(_v))
    # Service time value：要填值或数据，取实例值或占位符
    _v = _get(values, "Service time value")
    if _v in (None, ''):
        parts.append("Specify the value of the service time = 1")
    else:
        parts.append("Specify the value of the service time = " + _one(_v))
    # Service time action：选择量，按文档取值分支
    _v = _get(values, "Service time action")
    if _v is None:
        parts.append("Specify service time dt = = rand(1,1)")
    elif _same(_v, "rand(1,1)"):
        parts.append("Specify service time dt = = rand(1,1)")
    elif _same(_v, "MATLAB code"):
        parts.append("Specify service time dt = = MATLAB code")
    else:
        parts.append("Specify service time dt = = " + _one(_v))
    # Event action：选择量，按文档取值分支
    _v = _get(values, "Event action")
    if _v is None:
        parts.append("Specify the behavior of the entity in certain events = Entry")
    elif _same(_v, "Entry"):
        parts.append("Specify the behavior of the entity in certain events = Entry")
    elif _same(_v, "Service complete"):
        parts.append("Specify the behavior of the entity in certain events = Service complete")
    elif _same(_v, "Exit"):
        parts.append("Specify the behavior of the entity in certain events = Exit")
    elif _same(_v, "Blocked"):
        parts.append("Specify the behavior of the entity in certain events = Blocked")
    elif _same(_v, "Preempt"):
        parts.append("Specify the behavior of the entity in certain events = Preempt")
    else:
        parts.append("Specify the behavior of the entity in certain events = " + _one(_v))
    # Permit preemption based on attribute：开关量，if/else 分支
    _v = _get(values, "Permit preemption based on attribute")
    if _v is None:
        parts.append("Enable preemption of entities = off")
    elif _on(_v):
        parts.append("Enable preemption of entities = on")
    else:
        parts.append("Enable preemption of entities = off")
    # Sorting attribute name：要填值或数据，取实例值或占位符
    _v = _get(values, "Sorting attribute name")
    if _v in (None, ''):
        parts.append("Specify the name of the attribute used to determine the priority = entity")
    else:
        parts.append("Specify the name of the attribute used to determine the priority = " + _one(_v))
    # Sorting direction：选择量，按文档取值分支
    _v = _get(values, "Sorting direction")
    if _v is None:
        parts.append("Choose the direction of sorting the entities = Ascending")
    elif _same(_v, "Ascending"):
        parts.append("Choose the direction of sorting the entities = Ascending")
    elif _same(_v, "Descending"):
        parts.append("Choose the direction of sorting the entities = Descending")
    else:
        parts.append("Choose the direction of sorting the entities = " + _one(_v))
    # Write residual time to attribute：开关量，if/else 分支
    _v = _get(values, "Write residual time to attribute")
    if _v is None:
        parts.append("Save the residual service time from a preempted entity to an attribute = off")
    elif _on(_v):
        parts.append("Save the residual service time from a preempted entity to an attribute = on")
    else:
        parts.append("Save the residual service time from a preempted entity to an attribute = off")
    # Residual time attribute name：要填值或数据，取实例值或占位符
    _v = _get(values, "Residual time attribute name")
    if _v in (None, ''):
        parts.append("Specify the name of the attribute to contain the residual service time of a preempted entity = ResidualTime")
    else:
        parts.append("Specify the name of the attribute to contain the residual service time of a preempted entity = " + _one(_v))
    # Number of entities departed, d：开关量，if/else 分支
    _v = _get(values, "Number of entities departed, d")
    if _v is None:
        parts.append("Outputs the number of entities that have departed the block = off")
    elif _on(_v):
        parts.append("Outputs the number of entities that have departed the block = on")
    else:
        parts.append("Outputs the number of entities that have departed the block = off")
    # Number of entities in block, n：开关量，if/else 分支
    _v = _get(values, "Number of entities in block, n")
    if _v is None:
        parts.append("Outputs the number of entities present in the block, that are yet to depart = off")
    elif _on(_v):
        parts.append("Outputs the number of entities present in the block, that are yet to depart = on")
    else:
        parts.append("Outputs the number of entities present in the block, that are yet to depart = off")
    # Pending entity in block, pe：开关量，if/else 分支
    _v = _get(values, "Pending entity in block, pe")
    if _v is None:
        parts.append("Pending entities = off")
    elif _on(_v):
        parts.append("Pending entities = on")
    else:
        parts.append("Pending entities = off")
    # Number of pending entities, np：开关量，if/else 分支
    _v = _get(values, "Number of pending entities, np")
    if _v is None:
        parts.append("Number of Pending entities = off")
    elif _on(_v):
        parts.append("Number of Pending entities = on")
    else:
        parts.append("Number of Pending entities = off")
    # Average wait, w：开关量，if/else 分支
    _v = _get(values, "Average wait, w")
    if _v is None:
        parts.append("Outputs the average wait time = off")
    elif _on(_v):
        parts.append("Outputs the average wait time = on")
    else:
        parts.append("Outputs the average wait time = off")
    # Utilization, util：开关量，if/else 分支
    _v = _get(values, "Utilization, util")
    if _v is None:
        parts.append("Outputs the average time the server is occupied = off")
    elif _on(_v):
        parts.append("Outputs the average time the server is occupied = on")
    else:
        parts.append("Outputs the average time the server is occupied = off")
    # Number of entities preempted, p：开关量，if/else 分支
    _v = _get(values, "Number of entities preempted, p")
    if _v is None:
        parts.append("Outputs the number of preempted entities = off")
    elif _on(_v):
        parts.append("Outputs the number of preempted entities = on")
    else:
        parts.append("Outputs the number of preempted entities = off")
    # Number of entities extracted, ex：开关量，if/else 分支
    _v = _get(values, "Number of entities extracted, ex")
    if _v is None:
        parts.append("Number of entities extracted from this block = off")
    elif _on(_v):
        parts.append("Number of entities extracted from this block = on")
    else:
        parts.append("Number of entities extracted from this block = off")

