# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/SimEvents/Resource_Pool.md
"""块描述：EntityResourcePool（SimEvents，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "EntityResourcePool"
TITLE = "Resource Pool"
TOOLBOX = "SimEvents"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "SimEvents/Resource_Pool.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Pool entity resources"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Resource Pool block defines resources that entities can use during model simulation. Use the Resource Acquirer and Resource Releaser blocks to work with these resources."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Change resource amount scalar | vector | matrix"),
    ("Port_u", "output", "Outputs the number of resources that are in use scalar"),
    ("Port_util", "output", "Outputs the average time the pool is utilized scalar"),
    ("Port_avail", "output", "Outputs the number of resources that are available scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Resource name", "Resource name", "Name for the resources in the pool", "value", "Resource1"),
    ("Resource granularity", "Resource granularity", "Select granularity of resource use", "choice", "Discrete unit"),
    ("Reusable upon release", "Reusable upon release", "Specify if the resource is reusable upon release", "toggle", "off"),
    ("Resource amount source", "Resource amount source", "Select resource amount source", "choice", "Dialog"),
    ("Resource amount", "Resource amount", "Set the amount of resource", "value", "10"),
    ("Initial resource amount", "Initial resource amount", "Enter initial amount of resource", "value", "10"),
    ("Resource visibility", "Resource visibility", "Select the availability of the resources", "choice", "Global"),
    ("Amount in use, u", "Amount in use, u", "Number of resources that are in use", "toggle", "off"),
    ("Average utilization, util", "Average utilization, util", "Outputs the average resource utilization", "toggle", "off"),
    ("Amount available, avail", "Amount available, avail", "Outputs the amount of resources available", "toggle", "off"),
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
    # Resource name：要填值或数据，取实例值或占位符
    _v = _get(values, "Resource name")
    if _v in (None, ''):
        parts.append("Name for the resources in the pool = Resource1")
    else:
        parts.append("Name for the resources in the pool = " + _one(_v))
    # Resource granularity：选择量，按文档取值分支
    _v = _get(values, "Resource granularity")
    if _v is None:
        parts.append("Select granularity of resource use = Discrete unit")
    elif _same(_v, "Discrete unit"):
        parts.append("Select granularity of resource use = Discrete unit")
    elif _same(_v, "Fractional amount"):
        parts.append("Select granularity of resource use = Fractional amount")
    else:
        parts.append("Select granularity of resource use = " + _one(_v))
    # Reusable upon release：开关量，if/else 分支
    _v = _get(values, "Reusable upon release")
    if _v is None:
        parts.append("Specify if the resource is reusable upon release = off")
    elif _on(_v):
        parts.append("Specify if the resource is reusable upon release = on")
    else:
        parts.append("Specify if the resource is reusable upon release = off")
    # Resource amount source：选择量，按文档取值分支
    _v = _get(values, "Resource amount source")
    if _v is None:
        parts.append("Select resource amount source = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Select resource amount source = Dialog")
    elif _same(_v, "Change amount through control port"):
        parts.append("Select resource amount source = Change amount through control port")
    else:
        parts.append("Select resource amount source = " + _one(_v))
    # Resource amount：要填值或数据，取实例值或占位符
    _v = _get(values, "Resource amount")
    if _v in (None, ''):
        parts.append("Set the amount of resource = 10")
    else:
        parts.append("Set the amount of resource = " + _one(_v))
    # Initial resource amount：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial resource amount")
    if _v in (None, ''):
        parts.append("Enter initial amount of resource = 10")
    else:
        parts.append("Enter initial amount of resource = " + _one(_v))
    # Resource visibility：选择量，按文档取值分支
    _v = _get(values, "Resource visibility")
    if _v is None:
        parts.append("Select the availability of the resources = Global")
    elif _same(_v, "Global"):
        parts.append("Select the availability of the resources = Global")
    elif _same(_v, "Scoped"):
        parts.append("Select the availability of the resources = Scoped")
    else:
        parts.append("Select the availability of the resources = " + _one(_v))
    # Amount in use, u：开关量，if/else 分支
    _v = _get(values, "Amount in use, u")
    if _v is None:
        parts.append("Number of resources that are in use = off")
    elif _on(_v):
        parts.append("Number of resources that are in use = on")
    else:
        parts.append("Number of resources that are in use = off")
    # Average utilization, util：开关量，if/else 分支
    _v = _get(values, "Average utilization, util")
    if _v is None:
        parts.append("Outputs the average resource utilization = off")
    elif _on(_v):
        parts.append("Outputs the average resource utilization = on")
    else:
        parts.append("Outputs the average resource utilization = off")
    # Amount available, avail：开关量，if/else 分支
    _v = _get(values, "Amount available, avail")
    if _v is None:
        parts.append("Outputs the amount of resources available = off")
    elif _on(_v):
        parts.append("Outputs the amount of resources available = on")
    else:
        parts.append("Outputs the amount of resources available = off")

