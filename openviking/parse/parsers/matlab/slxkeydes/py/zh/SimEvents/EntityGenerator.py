# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/SimEvents/Entity_Generator.md
"""块描述：EntityGenerator（SimEvents，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "EntityGenerator"
TITLE = "Entity Generator"
TOOLBOX = "SimEvents"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "SimEvents/Entity_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Entity Generator 模块生成实体。实体是离散事件仿真中可以定义的离散关注项。实体可以携带标量、总线或向量数据。实体的含义取决于模型。实体可以表示排队系统中的客户、从远程控制器发送到执行器的数据包，或你定义的任何离散项。 默认情况下，模块的实体生成方法为 Time-based。在此方法中，模块使用由 Period 指定的生成间隔时间（来自输入信号或统计分布）生成实体。有关创建基于时间的实体和随机实体的详细信息，请参阅 Entities in a SimEvents Model。 该模块还可以创建基于事件的实体。选择 Event-based 作为 Generation Method，以便由外部事件指定实体生成间隔时间。有关示例，请参阅 Generate Entities When Events Occur。 若要在生成实体或实体离开模块时自定义操作，请在 Event actions 选项卡的 Generate action 或 Exit action 字段中输入 MATLAB® 代码。有关详细信息，请参阅 Events and Event Actions。"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Entity Generator 模块生成实体。实体是可在离散事件仿真中定义的离散关注项。实体可以携带标量、总线或向量数据。实体的含义取决于模型。实体可以表示排队系统中的顾客、从远程控制器到执行器的数据包，或你定义的任何离散项。 默认情况下，模块的实体生成方法为 Time-based。在此方法中，模块使用由 Period 指定的、来自输入信号或统计分布的生成间隔时间来生成实体。有关创建基于时间的实体和随机化实体的详细信息，请参阅 SimEvents 模型中的实体。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "用于在事件到达时触发实体生成的输入 scalar | vector | matrix"),
    ("Port_2", "input", "用于确定下一次实体生成的生成间隔时间值的信号输入 scalar | vector | matrix"),
    ("Port_1", "output", "输出生成的实体 scalar | vector | matrix"),
    ("Port_d", "output", "已离开该模块的实体数 scalar"),
    ("Port_pe", "output", "模块中的待处理实体 off | on"),
    ("Port_w", "output", "平均生成间隔时间 off | on"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Generation method", "Generation method", "选择实体生成方法", "choice", "Time-based"),
    ("Time source", "Time source", "选择生成间隔时间的来源", "choice", "Dialog"),
    ("Period", "Period", "定义实体生成之间的周期", "value", "1"),
    ("Intergeneration time action", "Intergeneration time action", "指定实体生成之间的时间 dt =", "choice", "rand(1,1)"),
    ("Generate entity at simulation start", "Generate entity at simulation start", "在仿真开始时生成实体", "toggle", "on"),
    ("Entity type", "Entity type", "选择要生成的实体类型", "value", None),
    ("Entity priority", "Entity priority", "指定生成的实体的优先级", "value", "300"),
    ("Entity type name", "Entity type name", "指定生成的实体的名称", "value", "Entity"),
    ("Data initial value", "Data initial value", "指定匿名实体数据的初始值", "value", "0"),
    ("Attribute Name", "Attribute Name", "定义生成的实体属性的名称", "value", "Attribute1"),
    ("Attribute Initial Value", "Attribute Initial Value", "定义生成的实体属性的初始值", "value", "1"),
    ("Event actions", "Event actions", "指定实体在特定事件发生时的行为", "choice", "Generate"),
    ("Number of entities departed, d", "Number of entities departed, d", "输出已离开该模块的实体数", "toggle", "off"),
    ("Pending entity present in block, pe", "Pending entity present in block, pe", "待处理实体", "toggle", "off"),
    ("Average intergeneration time, w", "Average intergeneration time, w", "实体生成之间的平均时间", "toggle", "off"),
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
        parts.append("选择实体生成方法 = Time-based")
    elif _same(_v, "Time-based"):
        parts.append("选择实体生成方法 = Time-based")
    elif _same(_v, "Event-based"):
        parts.append("选择实体生成方法 = Event-based")
    else:
        parts.append("选择实体生成方法 = " + _one(_v))
    # Time source：选择量，按文档取值分支
    _v = _get(values, "Time source")
    if _v is None:
        parts.append("选择生成间隔时间的来源 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("选择生成间隔时间的来源 = Dialog")
    elif _same(_v, "Signal port"):
        parts.append("选择生成间隔时间的来源 = Signal port")
    elif _same(_v, "MATLAB action"):
        parts.append("选择生成间隔时间的来源 = MATLAB action")
    else:
        parts.append("选择生成间隔时间的来源 = " + _one(_v))
    # Period：要填值或数据，取实例值或占位符
    _v = _get(values, "Period")
    if _v in (None, ''):
        parts.append("定义实体生成之间的周期 = 1")
    else:
        parts.append("定义实体生成之间的周期 = " + _one(_v))
    # Intergeneration time action：选择量，按文档取值分支
    _v = _get(values, "Intergeneration time action")
    if _v is None:
        parts.append("指定实体生成之间的时间 dt = = rand(1,1)")
    elif _same(_v, "rand(1,1)"):
        parts.append("指定实体生成之间的时间 dt = = rand(1,1)")
    elif _same(_v, "MATLAB code"):
        parts.append("指定实体生成之间的时间 dt = = MATLAB code")
    else:
        parts.append("指定实体生成之间的时间 dt = = " + _one(_v))
    # Generate entity at simulation start：开关量，if/else 分支
    _v = _get(values, "Generate entity at simulation start")
    if _v is None:
        parts.append("在仿真开始时生成实体 = 开")
    elif _on(_v):
        parts.append("在仿真开始时生成实体 = 开")
    else:
        parts.append("在仿真开始时生成实体 = 关")
    # Entity type：要填值或数据，取实例值或占位符
    _v = _get(values, "Entity type")
    if _v not in (None, ''):
        parts.append("选择要生成的实体类型 = " + _one(_v))
    # Entity priority：要填值或数据，取实例值或占位符
    _v = _get(values, "Entity priority")
    if _v in (None, ''):
        parts.append("指定生成的实体的优先级 = 300")
    else:
        parts.append("指定生成的实体的优先级 = " + _one(_v))
    # Entity type name：要填值或数据，取实例值或占位符
    _v = _get(values, "Entity type name")
    if _v in (None, ''):
        parts.append("指定生成的实体的名称 = Entity")
    else:
        parts.append("指定生成的实体的名称 = " + _one(_v))
    # Data initial value：要填值或数据，取实例值或占位符
    _v = _get(values, "Data initial value")
    if _v in (None, ''):
        parts.append("指定匿名实体数据的初始值 = 0")
    else:
        parts.append("指定匿名实体数据的初始值 = " + _one(_v))
    # Attribute Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Attribute Name")
    if _v in (None, ''):
        parts.append("定义生成的实体属性的名称 = Attribute1")
    else:
        parts.append("定义生成的实体属性的名称 = " + _one(_v))
    # Attribute Initial Value：要填值或数据，取实例值或占位符
    _v = _get(values, "Attribute Initial Value")
    if _v in (None, ''):
        parts.append("定义生成的实体属性的初始值 = 1")
    else:
        parts.append("定义生成的实体属性的初始值 = " + _one(_v))
    # Event actions：选择量，按文档取值分支
    _v = _get(values, "Event actions")
    if _v is None:
        parts.append("指定实体在特定事件发生时的行为 = Generate")
    elif _same(_v, "Generate"):
        parts.append("指定实体在特定事件发生时的行为 = Generate")
    elif _same(_v, "Exit"):
        parts.append("指定实体在特定事件发生时的行为 = Exit")
    else:
        parts.append("指定实体在特定事件发生时的行为 = " + _one(_v))
    # Number of entities departed, d：开关量，if/else 分支
    _v = _get(values, "Number of entities departed, d")
    if _v is None:
        parts.append("输出已离开该模块的实体数 = 关")
    elif _on(_v):
        parts.append("输出已离开该模块的实体数 = 开")
    else:
        parts.append("输出已离开该模块的实体数 = 关")
    # Pending entity present in block, pe：开关量，if/else 分支
    _v = _get(values, "Pending entity present in block, pe")
    if _v is None:
        parts.append("待处理实体 = 关")
    elif _on(_v):
        parts.append("待处理实体 = 开")
    else:
        parts.append("待处理实体 = 关")
    # Average intergeneration time, w：开关量，if/else 分支
    _v = _get(values, "Average intergeneration time, w")
    if _v is None:
        parts.append("实体生成之间的平均时间 = 关")
    elif _on(_v):
        parts.append("实体生成之间的平均时间 = 开")
    else:
        parts.append("实体生成之间的平均时间 = 关")

