# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Messages & Events/Queue.md
"""块描述：Queue（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Queue"
TITLE = "Queue"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Messages & Events/Queue.md",
    "SimEvents/Entity_Queue.md",
    "DSP System Toolbox/Signal Management/Buffers/Queue.md",
    "SimEvents/Multicast_Receive_Queue.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将消息和实体排入队列"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "此模块根据实体或消息的到达顺序或优先级，将它们存储在队列中。队列头部的每个元素在下游模块准备好接收时离开。 您可以指定队列的容量以及队列已满时的策略。该模块支持三种不同的消息或队列排序策略：先进先出 (FIFO)、后进先出 (LIFO) 和优先级。仅当清除 Overwrite the oldest element if queue is full 复选框时，才能使用优先级队列。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入实体或消息 scalar | vector | matrix"),
    ("Port_1", "output", "输出实体或消息 scalar | vector | matrix"),
    ("Port_d", "output", "已离开该模块的实体数 scalar"),
    ("Port_n", "output", "尚未离开该模块的实体数 scalar"),
    ("Port_w", "output", "实体在该模块中的平均等待时间 scalar"),
    ("Port_l", "output", "实体队列的平均长度 scalar"),
    ("Port_ex", "output", "已提取的实体数 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Overwrite the oldest element if queue is full", "Overwrite the oldest element if queue is full", "指定队列覆盖策略 on", "choice", "(default for Simulink ® )"),
    ("Capacity", "Capacity", "指定队列的容量", "value", "25"),
    ("Queue type", "Queue type", "选择队列类型", "choice", "FIFO"),
    ("Multicast tag", "Multicast tag", "指定在接受通过多播源广播的实体时使用的标签", "value", "A"),
    ("Priority source", "Priority source", "指定实体的哪个属性决定其优先级 character", "value", None),
    ("Sorting direction", "Sorting direction", "选择基于优先级的排序方向", "choice", "Ascending"),
    ("Entity arrival source", "Entity arrival source", "选择实体的到达源", "choice", "Input port"),
    ("Event action", "Event action", "指定实体在某些事件中的行为", "choice", "Entry"),
    ("Number of entities departed, d", "Number of entities departed, d", "输出已离开该模块的实体数", "toggle", "off"),
    ("Number of entities in block, n", "Number of entities in block, n", "输出模块中存在但尚未离开的实体数", "toggle", "off"),
    ("Average wait, w", "Average wait, w", "输出平均等待时间", "toggle", "off"),
    ("Average queue length, l", "Average queue length, l", "输出实体队列的平均长度", "toggle", "off"),
    ("Number of entities extracted, ex", "Number of entities extracted, ex", "从该模块中提取的实体数", "toggle", "off"),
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
    # Overwrite the oldest element if queue is full：选择量，按文档取值分支
    _v = _get(values, "Overwrite the oldest element if queue is full")
    if _v is None:
        parts.append("指定队列覆盖策略 on = (default for Simulink ® )")
    elif _same(_v, "(default for Simulink ® )"):
        parts.append("指定队列覆盖策略 on = (default for Simulink ® )")
    elif _same(_v, "off (default for SimEvents ® )"):
        parts.append("指定队列覆盖策略 on = off (default for SimEvents ® )")
    else:
        parts.append("指定队列覆盖策略 on = " + _one(_v))
    # Capacity：要填值或数据，取实例值或占位符
    _v = _get(values, "Capacity")
    if _v in (None, ''):
        parts.append("指定队列的容量 = 25")
    else:
        parts.append("指定队列的容量 = " + _one(_v))
    # Queue type：选择量，按文档取值分支
    _v = _get(values, "Queue type")
    if _v is None:
        parts.append("选择队列类型 = FIFO")
    elif _same(_v, "FIFO"):
        parts.append("选择队列类型 = FIFO")
    elif _same(_v, "LIFO"):
        parts.append("选择队列类型 = LIFO")
    elif _same(_v, "Priority"):
        parts.append("选择队列类型 = Priority")
    else:
        parts.append("选择队列类型 = " + _one(_v))
    # Multicast tag：要填值或数据，取实例值或占位符
    _v = _get(values, "Multicast tag")
    if _v in (None, ''):
        parts.append("指定在接受通过多播源广播的实体时使用的标签 = A")
    else:
        parts.append("指定在接受通过多播源广播的实体时使用的标签 = " + _one(_v))
    # Priority source：要填值或数据，取实例值或占位符
    _v = _get(values, "Priority source")
    if _v not in (None, ''):
        parts.append("指定实体的哪个属性决定其优先级 character = " + _one(_v))
    # Sorting direction：选择量，按文档取值分支
    _v = _get(values, "Sorting direction")
    if _v is None:
        parts.append("选择基于优先级的排序方向 = Ascending")
    elif _same(_v, "Ascending"):
        parts.append("选择基于优先级的排序方向 = Ascending")
    elif _same(_v, "Descending"):
        parts.append("选择基于优先级的排序方向 = Descending")
    else:
        parts.append("选择基于优先级的排序方向 = " + _one(_v))
    # Entity arrival source：选择量，按文档取值分支
    _v = _get(values, "Entity arrival source")
    if _v is None:
        parts.append("选择实体的到达源 = Input port")
    elif _same(_v, "Input port"):
        parts.append("选择实体的到达源 = Input port")
    elif _same(_v, "Multicast"):
        parts.append("选择实体的到达源 = Multicast")
    else:
        parts.append("选择实体的到达源 = " + _one(_v))
    # Event action：选择量，按文档取值分支
    _v = _get(values, "Event action")
    if _v is None:
        parts.append("指定实体在某些事件中的行为 = Entry")
    elif _same(_v, "Entry"):
        parts.append("指定实体在某些事件中的行为 = Entry")
    elif _same(_v, "Exit"):
        parts.append("指定实体在某些事件中的行为 = Exit")
    elif _same(_v, "Blocked"):
        parts.append("指定实体在某些事件中的行为 = Blocked")
    else:
        parts.append("指定实体在某些事件中的行为 = " + _one(_v))
    # Number of entities departed, d：开关量，if/else 分支
    _v = _get(values, "Number of entities departed, d")
    if _v is None:
        parts.append("输出已离开该模块的实体数 = 关")
    elif _on(_v):
        parts.append("输出已离开该模块的实体数 = 开")
    else:
        parts.append("输出已离开该模块的实体数 = 关")
    # Number of entities in block, n：开关量，if/else 分支
    _v = _get(values, "Number of entities in block, n")
    if _v is None:
        parts.append("输出模块中存在但尚未离开的实体数 = 关")
    elif _on(_v):
        parts.append("输出模块中存在但尚未离开的实体数 = 开")
    else:
        parts.append("输出模块中存在但尚未离开的实体数 = 关")
    # Average wait, w：开关量，if/else 分支
    _v = _get(values, "Average wait, w")
    if _v is None:
        parts.append("输出平均等待时间 = 关")
    elif _on(_v):
        parts.append("输出平均等待时间 = 开")
    else:
        parts.append("输出平均等待时间 = 关")
    # Average queue length, l：开关量，if/else 分支
    _v = _get(values, "Average queue length, l")
    if _v is None:
        parts.append("输出实体队列的平均长度 = 关")
    elif _on(_v):
        parts.append("输出实体队列的平均长度 = 开")
    else:
        parts.append("输出实体队列的平均长度 = 关")
    # Number of entities extracted, ex：开关量，if/else 分支
    _v = _get(values, "Number of entities extracted, ex")
    if _v is None:
        parts.append("从该模块中提取的实体数 = 关")
    elif _on(_v):
        parts.append("从该模块中提取的实体数 = 开")
    else:
        parts.append("从该模块中提取的实体数 = 关")

