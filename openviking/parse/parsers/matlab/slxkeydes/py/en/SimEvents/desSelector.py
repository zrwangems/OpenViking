# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/SimEvents/Entity_Selector.md
"""块描述：desSelector（SimEvents，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "desSelector"
TITLE = "Entity Selector"
TOOLBOX = "SimEvents"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "SimEvents/Entity_Selector.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Select entities"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Entity Selector block selects entities from multiple streams of ready-to-leave entities, and matches them to a reference entity. You can use this block for modeling scenarios which involve items to be matched based on input."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Key", "input", "Incoming reference entity scalar | vector | matrix"),
    ("Port_1", "input", "Incoming entity scalar | vector | matrix"),
    ("Port_1", "output", "Exiting reference entity scalar | vector | matrix"),
    ("Port_2", "output", "Exiting matched entity scalar | vector | matrix"),
    ("Port_d", "output", "Number of entities that have departed the block scalar"),
    ("Port_n", "output", "Number of entities that have not yet departed the block scalar"),
    ("Port_ex", "output", "Number of entities extracted scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of matching streams", "Number of matching streams", "Determine how many input entity streams the block accepts", "choice", "1"),
    ("Key entity attribute Name", "Key entity attribute Name", "Specify name of reference attribute", "value", "（'ID'）"),
    ("Matching entity attribute name(s)", "Matching entity attribute name(s)", "Specify name of selected attribute names", "value", "（'Type'）"),
    ("Number of entities source", "Number of entities source", "Source to determine the number of entities to be matched", "choice", "Dialog"),
    ("Number of entities to select", "Number of entities to select", "Number of entities to select from each of the incoming entity streams", "value", "1"),
    ("Key attribute for number of entities", "Key attribute for number of entities", "Key attribute name that determines the number of entities to be matched", "value", "Name"),
    ("Number of entities departed, d", "Number of entities departed, d", "Outputs the number of entities that have departed the block", "toggle", "off"),
    ("Number of entities in block, n", "Number of entities in block, n", "Outputs the number of entities present in the block, which have yet to depart", "toggle", "off"),
    ("Number of entities extracted, ex", "Number of entities extracted, ex", "Outputs the number of entities extracted from the block", "toggle", "off"),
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
    # Number of matching streams：选择量，按文档取值分支
    _v = _get(values, "Number of matching streams")
    if _v is None:
        parts.append("Determine how many input entity streams the block accepts = 1")
    elif _same(_v, "1"):
        parts.append("Determine how many input entity streams the block accepts = 1")
    elif _same(_v, "numerical"):
        parts.append("Determine how many input entity streams the block accepts = numerical")
    else:
        parts.append("Determine how many input entity streams the block accepts = " + _one(_v))
    # Key entity attribute Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Key entity attribute Name")
    if _v in (None, ''):
        parts.append("Specify name of reference attribute = （'ID'）")
    else:
        parts.append("Specify name of reference attribute = " + _one(_v))
    # Matching entity attribute name(s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Matching entity attribute name(s)")
    if _v in (None, ''):
        parts.append("Specify name of selected attribute names = （'Type'）")
    else:
        parts.append("Specify name of selected attribute names = " + _one(_v))
    # Number of entities source：选择量，按文档取值分支
    _v = _get(values, "Number of entities source")
    if _v is None:
        parts.append("Source to determine the number of entities to be matched = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Source to determine the number of entities to be matched = Dialog")
    elif _same(_v, "Attribute"):
        parts.append("Source to determine the number of entities to be matched = Attribute")
    else:
        parts.append("Source to determine the number of entities to be matched = " + _one(_v))
    # Number of entities to select：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of entities to select")
    if _v in (None, ''):
        parts.append("Number of entities to select from each of the incoming entity streams = 1")
    else:
        parts.append("Number of entities to select from each of the incoming entity streams = " + _one(_v))
    # Key attribute for number of entities：要填值或数据，取实例值或占位符
    _v = _get(values, "Key attribute for number of entities")
    if _v in (None, ''):
        parts.append("Key attribute name that determines the number of entities to be matched = Name")
    else:
        parts.append("Key attribute name that determines the number of entities to be matched = " + _one(_v))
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
        parts.append("Outputs the number of entities present in the block, which have yet to depart = off")
    elif _on(_v):
        parts.append("Outputs the number of entities present in the block, which have yet to depart = on")
    else:
        parts.append("Outputs the number of entities present in the block, which have yet to depart = off")
    # Number of entities extracted, ex：开关量，if/else 分支
    _v = _get(values, "Number of entities extracted, ex")
    if _v is None:
        parts.append("Outputs the number of entities extracted from the block = off")
    elif _on(_v):
        parts.append("Outputs the number of entities extracted from the block = on")
    else:
        parts.append("Outputs the number of entities extracted from the block = off")

