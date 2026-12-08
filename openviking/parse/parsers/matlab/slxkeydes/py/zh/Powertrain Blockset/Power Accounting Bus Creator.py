# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Powertrain Blockset/Utilities/Power Accounting/Power_Accounting_Bus_Creator.md
"""块描述：Power Accounting Bus Creator（Powertrain Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Power Accounting Bus Creator"
TITLE = "Power Accounting Bus Creator"
TOOLBOX = "Powertrain Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Powertrain Blockset/Utilities/Power Accounting/Power_Accounting_Bus_Creator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "创建功率信息总线"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "创建用于报告系统功率和能量消耗的功率信息总线。您可以将该模块关联到父系统，选择要跟踪的功率信号类型，并添加信号描述。如果要生成功率和能量报告，必须使用此模块记录 plant 模型模块中的功率信号。Powertrain Blockset™ 的 plant 模块使用 Power Accounting Bus Creator 记录功率信号。每个模块的文档都包含有关所记录的功率总线信号的信息。 系统级功率和能量核算满足能量守恒。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("PwrTrnsfrd", "input", "模块之间传输的功率 bus"),
    ("PwrNotTrnsfrd", "input", "跨越模块边界但未传输的功率 bus"),
    ("PwrStored", "input", "储能变化率 bus"),
    ("PwrInfo", "output", "功率信息总线 bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Associated block", "Associated block", "关联模块", "choice", "Parent"),
    ("Library block name", "Library block name", "模块名称 Block name", "value", None),
    ("Transferred power", "Transferred power", "模块之间传输的功率", "toggle", "on"),
    ("Not transferred power", "Not transferred power", "跨越模块边界的功率", "toggle", "on"),
    ("Stored power", "Stored power", "储能变化率", "toggle", "on"),
    ("Signal name", "Signal name", "信号名称 char", "value", None),
    ("Associated Port", "Associated Port", "传递功率的端口名称 （'PortA','PortB','PortC'）", "value", None),
    ("Description", "Description", "信号描述 char", "value", None),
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
    # Associated block：选择量，按文档取值分支
    _v = _get(values, "Associated block")
    if _v is None:
        parts.append("关联模块 = Parent")
    elif _same(_v, "Parent"):
        parts.append("关联模块 = Parent")
    elif _same(_v, "Parent reference block"):
        parts.append("关联模块 = Parent reference block")
    else:
        parts.append("关联模块 = " + _one(_v))
    # Library block name：要填值或数据，取实例值或占位符
    _v = _get(values, "Library block name")
    if _v not in (None, ''):
        parts.append("模块名称 Block name = " + _one(_v))
    # Transferred power：开关量，if/else 分支
    _v = _get(values, "Transferred power")
    if _v is None:
        parts.append("模块之间传输的功率 = 开")
    elif _on(_v):
        parts.append("模块之间传输的功率 = 开")
    else:
        parts.append("模块之间传输的功率 = 关")
    # Not transferred power：开关量，if/else 分支
    _v = _get(values, "Not transferred power")
    if _v is None:
        parts.append("跨越模块边界的功率 = 开")
    elif _on(_v):
        parts.append("跨越模块边界的功率 = 开")
    else:
        parts.append("跨越模块边界的功率 = 关")
    # Stored power：开关量，if/else 分支
    _v = _get(values, "Stored power")
    if _v is None:
        parts.append("储能变化率 = 开")
    elif _on(_v):
        parts.append("储能变化率 = 开")
    else:
        parts.append("储能变化率 = 关")
    # Signal name：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal name")
    if _v not in (None, ''):
        parts.append("信号名称 char = " + _one(_v))
    # Associated Port：要填值或数据，取实例值或占位符
    _v = _get(values, "Associated Port")
    if _v not in (None, ''):
        parts.append("传递功率的端口名称 （'PortA','PortB','PortC'） = " + _one(_v))
    # Description：要填值或数据，取实例值或占位符
    _v = _get(values, "Description")
    if _v not in (None, ''):
        parts.append("信号描述 char = " + _one(_v))

