# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/SimEvents/Entity_Server.md
"""块描述：EntityServer（SimEvents，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "EntityServer"
TITLE = "Entity Server"
TOOLBOX = "SimEvents"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "SimEvents/Entity_Server.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "服务实体"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Entity Server 模块在实体到达时为其提供服务。在离散事件仿真中，服务器会将实体存储一段时间，这段时间称为*服务时间*，然后尝试输出该实体。在服务期间，称该模块正在*服务*其存储的实体。该模块可以同时服务多个实体，并通过输出端口输出每个实体，除非该端口被阻塞。当该模块允许抢占时，服务器中的实体可以通过第二个端口提前离开。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入实体 scalar | vector | matrix"),
    ("Port_2", "input", "服务时间来源的输入信号端口 scalar"),
    ("Port_1", "output", "输出实体 scalar | vector | matrix"),
    ("Port_d", "output", "已离开该模块的实体数 scalar"),
    ("Port_n", "output", "尚未离开该模块的实体数 scalar"),
    ("Port_pe", "output", "模块中的待处理实体 off | on"),
    ("Port_np", "output", "待处理实体数量 off | on"),
    ("Port_w", "output", "实体在该模块中的平均等待时间 scalar"),
    ("Port_util", "output", "输出服务器被占用的平均时间 scalar"),
    ("Port_p", "output", "输出被抢占的实体数量 scalar"),
    ("Port_ex", "output", "已提取的实体数 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Capacity", "Capacity", "指定服务器的容量", "value", "1"),
    ("Service time source", "Service time source", "选择用于指定服务时间的来源", "choice", "Dialog"),
    ("Service time attribute name", "Service time attribute name", "指定服务时间来源属性名称", "value", "ServiceTime"),
    ("Service time value", "Service time value", "指定服务时间的值", "value", "1"),
    ("Service time action", "Service time action", "指定服务时间 dt =", "choice", "rand(1,1)"),
    ("Event action", "Event action", "指定实体在某些事件中的行为", "choice", "Entry"),
    ("Permit preemption based on attribute", "Permit preemption based on attribute", "启用实体抢占", "toggle", "off"),
    ("Sorting attribute name", "Sorting attribute name", "指定用于确定优先级的属性名称", "value", "entity"),
    ("Sorting direction", "Sorting direction", "选择实体的排序方向", "choice", "Ascending"),
    ("Write residual time to attribute", "Write residual time to attribute", "将被抢占实体的剩余服务时间保存到属性", "toggle", "off"),
    ("Residual time attribute name", "Residual time attribute name", "指定用于包含被抢占实体剩余服务时间的属性名称", "value", "ResidualTime"),
    ("Number of entities departed, d", "Number of entities departed, d", "输出已离开该模块的实体数", "toggle", "off"),
    ("Number of entities in block, n", "Number of entities in block, n", "输出模块中存在但尚未离开的实体数", "toggle", "off"),
    ("Pending entity in block, pe", "Pending entity in block, pe", "待处理实体", "toggle", "off"),
    ("Number of pending entities, np", "Number of pending entities, np", "待处理实体数", "toggle", "off"),
    ("Average wait, w", "Average wait, w", "输出平均等待时间", "toggle", "off"),
    ("Utilization, util", "Utilization, util", "输出服务器被占用的平均时间", "toggle", "off"),
    ("Number of entities preempted, p", "Number of entities preempted, p", "输出被抢占的实体数量", "toggle", "off"),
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
    # Capacity：要填值或数据，取实例值或占位符
    _v = _get(values, "Capacity")
    if _v in (None, ''):
        parts.append("指定服务器的容量 = 1")
    else:
        parts.append("指定服务器的容量 = " + _one(_v))
    # Service time source：选择量，按文档取值分支
    _v = _get(values, "Service time source")
    if _v is None:
        parts.append("选择用于指定服务时间的来源 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("选择用于指定服务时间的来源 = Dialog")
    elif _same(_v, "Signal port"):
        parts.append("选择用于指定服务时间的来源 = Signal port")
    elif _same(_v, "Attribute"):
        parts.append("选择用于指定服务时间的来源 = Attribute")
    elif _same(_v, "MATLAB action"):
        parts.append("选择用于指定服务时间的来源 = MATLAB action")
    else:
        parts.append("选择用于指定服务时间的来源 = " + _one(_v))
    # Service time attribute name：要填值或数据，取实例值或占位符
    _v = _get(values, "Service time attribute name")
    if _v in (None, ''):
        parts.append("指定服务时间来源属性名称 = ServiceTime")
    else:
        parts.append("指定服务时间来源属性名称 = " + _one(_v))
    # Service time value：要填值或数据，取实例值或占位符
    _v = _get(values, "Service time value")
    if _v in (None, ''):
        parts.append("指定服务时间的值 = 1")
    else:
        parts.append("指定服务时间的值 = " + _one(_v))
    # Service time action：选择量，按文档取值分支
    _v = _get(values, "Service time action")
    if _v is None:
        parts.append("指定服务时间 dt = = rand(1,1)")
    elif _same(_v, "rand(1,1)"):
        parts.append("指定服务时间 dt = = rand(1,1)")
    elif _same(_v, "MATLAB code"):
        parts.append("指定服务时间 dt = = MATLAB code")
    else:
        parts.append("指定服务时间 dt = = " + _one(_v))
    # Event action：选择量，按文档取值分支
    _v = _get(values, "Event action")
    if _v is None:
        parts.append("指定实体在某些事件中的行为 = Entry")
    elif _same(_v, "Entry"):
        parts.append("指定实体在某些事件中的行为 = Entry")
    elif _same(_v, "Service complete"):
        parts.append("指定实体在某些事件中的行为 = Service complete")
    elif _same(_v, "Exit"):
        parts.append("指定实体在某些事件中的行为 = Exit")
    elif _same(_v, "Blocked"):
        parts.append("指定实体在某些事件中的行为 = Blocked")
    elif _same(_v, "Preempt"):
        parts.append("指定实体在某些事件中的行为 = Preempt")
    else:
        parts.append("指定实体在某些事件中的行为 = " + _one(_v))
    # Permit preemption based on attribute：开关量，if/else 分支
    _v = _get(values, "Permit preemption based on attribute")
    if _v is None:
        parts.append("启用实体抢占 = 关")
    elif _on(_v):
        parts.append("启用实体抢占 = 开")
    else:
        parts.append("启用实体抢占 = 关")
    # Sorting attribute name：要填值或数据，取实例值或占位符
    _v = _get(values, "Sorting attribute name")
    if _v in (None, ''):
        parts.append("指定用于确定优先级的属性名称 = entity")
    else:
        parts.append("指定用于确定优先级的属性名称 = " + _one(_v))
    # Sorting direction：选择量，按文档取值分支
    _v = _get(values, "Sorting direction")
    if _v is None:
        parts.append("选择实体的排序方向 = Ascending")
    elif _same(_v, "Ascending"):
        parts.append("选择实体的排序方向 = Ascending")
    elif _same(_v, "Descending"):
        parts.append("选择实体的排序方向 = Descending")
    else:
        parts.append("选择实体的排序方向 = " + _one(_v))
    # Write residual time to attribute：开关量，if/else 分支
    _v = _get(values, "Write residual time to attribute")
    if _v is None:
        parts.append("将被抢占实体的剩余服务时间保存到属性 = 关")
    elif _on(_v):
        parts.append("将被抢占实体的剩余服务时间保存到属性 = 开")
    else:
        parts.append("将被抢占实体的剩余服务时间保存到属性 = 关")
    # Residual time attribute name：要填值或数据，取实例值或占位符
    _v = _get(values, "Residual time attribute name")
    if _v in (None, ''):
        parts.append("指定用于包含被抢占实体剩余服务时间的属性名称 = ResidualTime")
    else:
        parts.append("指定用于包含被抢占实体剩余服务时间的属性名称 = " + _one(_v))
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
    # Pending entity in block, pe：开关量，if/else 分支
    _v = _get(values, "Pending entity in block, pe")
    if _v is None:
        parts.append("待处理实体 = 关")
    elif _on(_v):
        parts.append("待处理实体 = 开")
    else:
        parts.append("待处理实体 = 关")
    # Number of pending entities, np：开关量，if/else 分支
    _v = _get(values, "Number of pending entities, np")
    if _v is None:
        parts.append("待处理实体数 = 关")
    elif _on(_v):
        parts.append("待处理实体数 = 开")
    else:
        parts.append("待处理实体数 = 关")
    # Average wait, w：开关量，if/else 分支
    _v = _get(values, "Average wait, w")
    if _v is None:
        parts.append("输出平均等待时间 = 关")
    elif _on(_v):
        parts.append("输出平均等待时间 = 开")
    else:
        parts.append("输出平均等待时间 = 关")
    # Utilization, util：开关量，if/else 分支
    _v = _get(values, "Utilization, util")
    if _v is None:
        parts.append("输出服务器被占用的平均时间 = 关")
    elif _on(_v):
        parts.append("输出服务器被占用的平均时间 = 开")
    else:
        parts.append("输出服务器被占用的平均时间 = 关")
    # Number of entities preempted, p：开关量，if/else 分支
    _v = _get(values, "Number of entities preempted, p")
    if _v is None:
        parts.append("输出被抢占的实体数量 = 关")
    elif _on(_v):
        parts.append("输出被抢占的实体数量 = 开")
    else:
        parts.append("输出被抢占的实体数量 = 关")
    # Number of entities extracted, ex：开关量，if/else 分支
    _v = _get(values, "Number of entities extracted, ex")
    if _v is None:
        parts.append("从该模块中提取的实体数 = 关")
    elif _on(_v):
        parts.append("从该模块中提取的实体数 = 开")
    else:
        parts.append("从该模块中提取的实体数 = 关")

