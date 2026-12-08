# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/SimEvents/Entity_Find.md
"""块描述：FindEntity（SimEvents，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FindEntity"
TITLE = "Entity Find"
TOOLBOX = "SimEvents"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "SimEvents/Entity_Find.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Find entities"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Entity Find block finds entities that use a specific resource. The block receives a trigger entity from its input port."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input entities to trigger finding entities scalar | vector | matrix"),
    ("Port_1", "output", "Output found entity scalar | vector | matrix"),
    ("Port_f", "output", "Number of entities found scalar"),
    ("Port_d", "output", "Number of entities that have departed the block scalar"),
    ("Port_n", "output", "Number of found entities that have not yet departed the block scalar"),
    ("Port_w", "output", "Average wait time for found entities in the block scalar"),
    ("Port_l", "output", "Average length of the found entity queue scalar"),
    ("Port_ex", "output", "Number of entities extracted scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Resource", "Resource", "Specify the name of the reference resource the entities use", "value", "Resource1"),
    ("Extract found entities", "Extract found entities", "Extract and reroute found entities", "toggle", "off"),
    ("Additional filtering condition", "Additional filtering condition", "Add optional filtering condition", "toggle", "off"),
    ("Matching condition", "Matching condition", "Define the matching condition match = true;", "value", None),
    ("Event actions", "Event actions", "Specify the event action", "choice", "OnFound"),
    ("Number of entities found, f", "Number of entities found, f", "Outputs the number of entities that are found", "toggle", "off"),
    ("Number of entities departed, d", "Number of entities departed, d", "Outputs the number of entities that have departed the block", "toggle", "off"),
    ("Number of found entities in block, n", "Number of found entities in block, n", "Outputs the number of found entities that are yet to depart", "toggle", "off"),
    ("Average wait, w", "Average wait, w", "Outputs the average wait time", "toggle", "off"),
    ("Average queue length, l", "Average queue length, l", "Outputs the average length of the entity queue", "toggle", "off"),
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
    # Resource：要填值或数据，取实例值或占位符
    _v = _get(values, "Resource")
    if _v in (None, ''):
        parts.append("Specify the name of the reference resource the entities use = Resource1")
    else:
        parts.append("Specify the name of the reference resource the entities use = " + _one(_v))
    # Extract found entities：开关量，if/else 分支
    _v = _get(values, "Extract found entities")
    if _v is None:
        parts.append("Extract and reroute found entities = off")
    elif _on(_v):
        parts.append("Extract and reroute found entities = on")
    else:
        parts.append("Extract and reroute found entities = off")
    # Additional filtering condition：开关量，if/else 分支
    _v = _get(values, "Additional filtering condition")
    if _v is None:
        parts.append("Add optional filtering condition = off")
    elif _on(_v):
        parts.append("Add optional filtering condition = on")
    else:
        parts.append("Add optional filtering condition = off")
    # Matching condition：要填值或数据，取实例值或占位符
    _v = _get(values, "Matching condition")
    if _v not in (None, ''):
        parts.append("Define the matching condition match = true; = " + _one(_v))
    # Event actions：选择量，按文档取值分支
    _v = _get(values, "Event actions")
    if _v is None:
        parts.append("Specify the event action = OnFound")
    elif _same(_v, "OnFound"):
        parts.append("Specify the event action = OnFound")
    elif _same(_v, "Entry"):
        parts.append("Specify the event action = Entry")
    elif _same(_v, "Exit"):
        parts.append("Specify the event action = Exit")
    elif _same(_v, "Blocked"):
        parts.append("Specify the event action = Blocked")
    else:
        parts.append("Specify the event action = " + _one(_v))
    # Number of entities found, f：开关量，if/else 分支
    _v = _get(values, "Number of entities found, f")
    if _v is None:
        parts.append("Outputs the number of entities that are found = off")
    elif _on(_v):
        parts.append("Outputs the number of entities that are found = on")
    else:
        parts.append("Outputs the number of entities that are found = off")
    # Number of entities departed, d：开关量，if/else 分支
    _v = _get(values, "Number of entities departed, d")
    if _v is None:
        parts.append("Outputs the number of entities that have departed the block = off")
    elif _on(_v):
        parts.append("Outputs the number of entities that have departed the block = on")
    else:
        parts.append("Outputs the number of entities that have departed the block = off")
    # Number of found entities in block, n：开关量，if/else 分支
    _v = _get(values, "Number of found entities in block, n")
    if _v is None:
        parts.append("Outputs the number of found entities that are yet to depart = off")
    elif _on(_v):
        parts.append("Outputs the number of found entities that are yet to depart = on")
    else:
        parts.append("Outputs the number of found entities that are yet to depart = off")
    # Average wait, w：开关量，if/else 分支
    _v = _get(values, "Average wait, w")
    if _v is None:
        parts.append("Outputs the average wait time = off")
    elif _on(_v):
        parts.append("Outputs the average wait time = on")
    else:
        parts.append("Outputs the average wait time = off")
    # Average queue length, l：开关量，if/else 分支
    _v = _get(values, "Average queue length, l")
    if _v is None:
        parts.append("Outputs the average length of the entity queue = off")
    elif _on(_v):
        parts.append("Outputs the average length of the entity queue = on")
    else:
        parts.append("Outputs the average length of the entity queue = off")
    # Number of entities extracted, ex：开关量，if/else 分支
    _v = _get(values, "Number of entities extracted, ex")
    if _v is None:
        parts.append("Number of entities extracted from this block = off")
    elif _on(_v):
        parts.append("Number of entities extracted from this block = on")
    else:
        parts.append("Number of entities extracted from this block = off")

