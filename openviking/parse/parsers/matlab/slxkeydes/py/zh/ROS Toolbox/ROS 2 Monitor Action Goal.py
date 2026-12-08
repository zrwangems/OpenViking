# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/ROS Toolbox/ROS 2/Monitor_Action_Goal.md
"""块描述：ROS 2 Monitor Action Goal（ROS Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ROS 2 Monitor Action Goal"
TITLE = "Monitor Action Goal"
TOOLBOX = "ROS Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "ROS Toolbox/ROS 2/Monitor_Action_Goal.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在 ROS 2 网络中监控动作目标"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Monitor Action Goal 模块使您能够监控 ROS 2 网络中活动动作目标的状态、反馈和结果。此模块接受 UUID 输入，作为 unique_identifier_msgs/UUID 消息类型的 Simulink 非虚拟总线。 要使用此模块，您必须具有一个配对的 Send Action Goal 模块，且动作名称和类型匹配。在 Send Action Goal 模块中所做的选择会自动与 Monitor Action Goal 模块同步。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("UUID", "input", "专用于任何目标消息的唯一 ID non-virtual bus"),
    ("StatusCode", "output", "与 UUID 输入对应的动作目标的执行状态 scalar"),
    ("Result", "output", "与特定动作目标关联的结果消息 non-virtual bus"),
    ("Feedback", "output", "与特定动作目标关联的反馈消息 non-virtual bus"),
    ("ErrorCode", "output", "监控动作目标时的错误条件 integer"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Name", "Name", "从配对的 Send Action Goal 模块继承的动作名称 character vector", "value", None),
    ("Type", "Type", "从配对的 Send Action Goal 模块继承的动作类型 character vector", "value", None),
    ("Paired Send Action Goal Block", "Paired Send Action Goal Block", "指向配对的 Send Action Goal 模块的路径 block path", "value", None),
    ("Show Feedback output port", "Show Feedback output port", "启用反馈输出端口", "toggle", "off"),
    ("Show ErrorCode output port", "Show ErrorCode output port", "启用错误代码输出端口", "toggle", "off"),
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
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v not in (None, ''):
        parts.append("从配对的 Send Action Goal 模块继承的动作名称 character vector = " + _one(_v))
    # Type：要填值或数据，取实例值或占位符
    _v = _get(values, "Type")
    if _v not in (None, ''):
        parts.append("从配对的 Send Action Goal 模块继承的动作类型 character vector = " + _one(_v))
    # Paired Send Action Goal Block：要填值或数据，取实例值或占位符
    _v = _get(values, "Paired Send Action Goal Block")
    if _v not in (None, ''):
        parts.append("指向配对的 Send Action Goal 模块的路径 block path = " + _one(_v))
    # Show Feedback output port：开关量，if/else 分支
    _v = _get(values, "Show Feedback output port")
    if _v is None:
        parts.append("启用反馈输出端口 = 关")
    elif _on(_v):
        parts.append("启用反馈输出端口 = 开")
    else:
        parts.append("启用反馈输出端口 = 关")
    # Show ErrorCode output port：开关量，if/else 分支
    _v = _get(values, "Show ErrorCode output port")
    if _v is None:
        parts.append("启用错误代码输出端口 = 关")
    elif _on(_v):
        parts.append("启用错误代码输出端口 = 开")
    else:
        parts.append("启用错误代码输出端口 = 关")

