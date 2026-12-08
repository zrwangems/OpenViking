# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox/Sequence Operations/Scrambler.md
"""块描述：Scrambler（Communications Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Scrambler"
TITLE = "Scrambler"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox/Sequence Operations/Scrambler.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "加扰输入信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Scrambler 模块对输入数据应用乘法加扰。 加扰的一个目的是减少传输信号中连续 0 或 1 的长度。长串的 0 或 1 可能导致传输同步问题。此示意图展示加扰器的操作。所有加法器执行模 N 加法，其中 N 是由 Calculation base 参数指定的值。 在每个时间步，输入会使寄存器内容依次移位。使用 Scramble polynomial 参数，可以指定加扰器中每个开关的开或关状态。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "输入数据信号 vector"),
    ("Rst", "input", "重置解扰器 scalar"),
    ("ISt", "input", "初始状态 vector"),
    ("Out", "output", "输出加扰数据 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Calculation base", "Calculation base", "Calculation base", "value", "4"),
    ("Scramble polynomial", "Scramble polynomial", "定义加扰器中连接关系的多项式", "value", "'1 + x^-1 + x^-2 + x^-4'"),
    ("Initial states source", "Initial states source", "设置加扰器初始状态的来源 Dialog", "choice", "Parameter"),
    ("Initial states", "Initial states", "加扰器寄存器的初始状态", "value", "[0 1 2 3]"),
    ("Reset on nonzero input via port", "Reset on nonzero input via port", "通过输入端口重置加扰器", "toggle", "off"),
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
    # Calculation base：要填值或数据，取实例值或占位符
    _v = _get(values, "Calculation base")
    if _v in (None, ''):
        parts.append("Calculation base = 4")
    else:
        parts.append("Calculation base = " + _one(_v))
    # Scramble polynomial：要填值或数据，取实例值或占位符
    _v = _get(values, "Scramble polynomial")
    if _v in (None, ''):
        parts.append("定义加扰器中连接关系的多项式 = '1 + x^-1 + x^-2 + x^-4'")
    else:
        parts.append("定义加扰器中连接关系的多项式 = " + _one(_v))
    # Initial states source：选择量，按文档取值分支
    _v = _get(values, "Initial states source")
    if _v is None:
        parts.append("设置加扰器初始状态的来源 Dialog = Parameter")
    elif _same(_v, "Parameter"):
        parts.append("设置加扰器初始状态的来源 Dialog = Parameter")
    elif _same(_v, "Input port"):
        parts.append("设置加扰器初始状态的来源 Dialog = Input port")
    else:
        parts.append("设置加扰器初始状态的来源 Dialog = " + _one(_v))
    # Initial states：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial states")
    if _v in (None, ''):
        parts.append("加扰器寄存器的初始状态 = [0 1 2 3]")
    else:
        parts.append("加扰器寄存器的初始状态 = " + _one(_v))
    # Reset on nonzero input via port：开关量，if/else 分支
    _v = _get(values, "Reset on nonzero input via port")
    if _v is None:
        parts.append("通过输入端口重置加扰器 = 关")
    elif _on(_v):
        parts.append("通过输入端口重置加扰器 = 开")
    else:
        parts.append("通过输入端口重置加扰器 = 关")

