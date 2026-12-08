# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Signal Routing/From.md
"""块描述：From（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "From"
TITLE = "From"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Signal Routing/From.md",
    "HDL Coder/Signal Routing/From.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "接受来自 Goto 模块的输入"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "From 模块从对应的 Goto 模块接受信号，然后将其作为输出传递出去。输出的数据类型与来自 Goto 模块的输入的数据类型相同。From 和 Goto 模块允许您将信号从一个模块传递到另一个模块，而无需实际连接它们。 例如，此模型使用 Goto 模块和 From 模块。 等效模型将 Sine Wave 模块信号直接传递给 Gain 模块。 一个 From 模块只能接收来自一个 Goto 模块的信号，尽管 Goto 模块可以将其信号传递给多个 From 模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "来自连接的 Goto 模块的信号 标量 | 向量 | 矩阵 | N 维数组"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Goto Tag", "Goto 标记", "将信号转发给此模块的 Goto 模块的标记", "choice", "A"),
    ("Update Tags", "更新标记", "更新可见标记的列表 按钮", "action", None),
    ("Goto Source", "Goto 源", "所连接的 Goto 模块的路径 模块路径", "value", None),
    ("Icon Display", "图标显示", "要在模块图标上显示的文本", "choice", "Tag"),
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
    # Goto 标记：选择量，按文档取值分支
    _v = _get(values, "Goto Tag")
    if _v is None:
        parts.append("将信号转发给此模块的 Goto 模块的标记 = A")
    elif _same(_v, "A"):
        parts.append("将信号转发给此模块的 Goto 模块的标记 = A")
    else:
        parts.append("将信号转发给此模块的 Goto 模块的标记 = " + _one(_v))
    # 更新标记：按钮型，只有帮助说明
    parts.append("更新可见标记的列表")
    # Goto 源：要填值或数据，取实例值或占位符
    _v = _get(values, "Goto Source")
    if _v not in (None, ''):
        parts.append("所连接的 Goto 模块的路径 模块路径 = " + _one(_v))
    # 图标显示：选择量，按文档取值分支
    _v = _get(values, "Icon Display")
    if _v is None:
        parts.append("要在模块图标上显示的文本 = 标记")
    elif _same(_v, "Tag"):
        parts.append("要在模块图标上显示的文本 = 标记")
    elif _same(_v, "Tag and signal name"):
        parts.append("要在模块图标上显示的文本 = 标记和信号名称")
    elif _same(_v, "Signal name"):
        parts.append("要在模块图标上显示的文本 = 信号名称")
    else:
        parts.append("要在模块图标上显示的文本 = " + _one(_v))

