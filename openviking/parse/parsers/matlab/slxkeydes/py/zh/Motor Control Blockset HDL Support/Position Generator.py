# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset HDL Support/Controls/Control Reference/Position_Generator.md
"""块描述：Position Generator（Motor Control Blockset HDL Support，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Position Generator"
TITLE = "Position Generator"
TOOLBOX = "Motor Control Blockset HDL Support"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset HDL Support/Controls/Control Reference/Position_Generator.md",
    "Motor Control Blockset/Controls/Control Reference/Position_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成固定频率的位置斜坡"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Position Generator 模块使用参考信号的位置增量值生成位置斜坡信号（其频率与参考电压信号的频率相同）。 我们建议您对该模块使用定步长离散求解器，以实现代码生成并确保精确仿真。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("∆θ", "input", "位置增量值 标量"),
    ("θ 0", "input", "初始位置信号 标量"),
    ("Reset", "input", "外部重置信号 标量"),
    ("θ e", "output", "参考电压位置 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Theta Units", "Theta 单位", "θ 的单位", "choice", "Per-unit"),
    ("Initial state", "初始状态", "指定如何提供 θ 的初始值", "choice", "Specify via dialog"),
    ("Initial theta value", "初始 theta 值", "θ e 的初始值", "value", "0"),
    ("External reset", "外部重置", "重置时的输出值", "choice", "none"),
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
    # Theta 单位：选择量，按文档取值分支
    _v = _get(values, "Theta Units")
    if _v is None:
        parts.append("θ 的单位 = 标幺")
    elif _same(_v, "Per-unit"):
        parts.append("θ 的单位 = 标幺")
    elif _same(_v, "Radians"):
        parts.append("θ 的单位 = 弧度")
    elif _same(_v, "Degrees"):
        parts.append("θ 的单位 = 度")
    else:
        parts.append("θ 的单位 = " + _one(_v))
    # 初始状态：选择量，按文档取值分支
    _v = _get(values, "Initial state")
    if _v is None:
        parts.append("指定如何提供 θ 的初始值 = 通过对话框指定")
    elif _same(_v, "Specify via dialog"):
        parts.append("指定如何提供 θ 的初始值 = 通过对话框指定")
    elif _same(_v, "Input port"):
        parts.append("指定如何提供 θ 的初始值 = 输入端口")
    else:
        parts.append("指定如何提供 θ 的初始值 = " + _one(_v))
    # 初始 theta 值：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial theta value")
    if _v in (None, ''):
        parts.append("θ e 的初始值 = 0")
    else:
        parts.append("θ e 的初始值 = " + _one(_v))
    # 外部重置：选择量，按文档取值分支
    _v = _get(values, "External reset")
    if _v is None:
        parts.append("重置时的输出值 = 无")
    elif _same(_v, "none"):
        parts.append("重置时的输出值 = 无")
    elif _same(_v, "active high resets to zero"):
        parts.append("重置时的输出值 = 高电平重置为零")
    elif _same(_v, "active high resets to initial condition"):
        parts.append("重置时的输出值 = 高电平重置为初始条件")
    else:
        parts.append("重置时的输出值 = " + _one(_v))

