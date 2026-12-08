# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Signal Routing/Goto.md
"""块描述：Goto（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Goto"
TITLE = "Goto"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Signal Routing/Goto.md",
    "HDL Coder/Signal Routing/Goto.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将模块输入传递给 From 模块"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Goto 模块将其输入传递给其对应的 From 模块。输入可以是任何数据类型的实数值或复数值信号或向量。From 和 Goto 模块允许您将信号从一个模块传递给另一个模块，而无需实际连接它们。 一个 Goto 模块可将其输入信号传递到多个 From 模块，尽管一个 From 模块只能接收来自一个 Goto 模块的信号。Goto 模块的输入传递到与它关联的 From 模块，就像两个模块进行了物理连接一样。 例如，此模型使用 Goto 模块和 From 模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 标量 | 向量 | 矩阵 | N 维数组"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Goto tag", "Goto 标记", "模块标识符", "choice", "A"),
    ("Tag visibility", "标记可见性", "Goto 模块标记的作用域", "choice", "Goto block tag local"),
    ("Icon display", "图标显示", "要在模块图标上显示的文本", "choice", "Tag"),
    ("Rename All", "全部重命名", "在整个模型中传播名称 按钮", "action", None),
    ("Corresponding blocks", "对应的模块", "连接到此", "choice", "Goto block block path"),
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
    _v = _get(values, "Goto tag")
    if _v is None:
        parts.append("模块标识符 = A")
    elif _same(_v, "A"):
        parts.append("模块标识符 = A")
    else:
        parts.append("模块标识符 = " + _one(_v))
    # 标记可见性：选择量，按文档取值分支
    _v = _get(values, "Tag visibility")
    if _v is None:
        parts.append("Goto 模块标记的作用域 = 局部")
    elif _same(_v, "Goto block tag local"):
        parts.append("Goto 模块标记的作用域 = 局部")
    elif _same(_v, "scoped"):
        parts.append("Goto 模块标记的作用域 = 限定作用域")
    elif _same(_v, "global"):
        parts.append("Goto 模块标记的作用域 = 全局")
    else:
        parts.append("Goto 模块标记的作用域 = " + _one(_v))
    # 图标显示：选择量，按文档取值分支
    _v = _get(values, "Icon display")
    if _v is None:
        parts.append("要在模块图标上显示的文本 = 标记")
    elif _same(_v, "Tag"):
        parts.append("要在模块图标上显示的文本 = 标记")
    elif _same(_v, "Signal name"):
        parts.append("要在模块图标上显示的文本 = 信号名称")
    elif _same(_v, "Tag and signal name"):
        parts.append("要在模块图标上显示的文本 = 标记和信号名称")
    else:
        parts.append("要在模块图标上显示的文本 = " + _one(_v))
    # 全部重命名：按钮型，只有帮助说明
    parts.append("在整个模型中传播名称")
    # 对应的模块：选择量，按文档取值分支
    _v = _get(values, "Corresponding blocks")
    if _v is None:
        parts.append("连接到此 = Goto 模块的模块 模块路径")
    elif _same(_v, "Goto block block path"):
        parts.append("连接到此 = Goto 模块的模块 模块路径")
    else:
        parts.append("连接到此 = " + _one(_v))

