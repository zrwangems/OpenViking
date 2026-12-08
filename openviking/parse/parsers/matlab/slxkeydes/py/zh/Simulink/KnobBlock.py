# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Dashboard/Knob.md
"""块描述：KnobBlock（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "KnobBlock"
TITLE = "Knob"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Dashboard/Knob.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "用刻度盘调节参数值"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "在仿真过程中，Knob 模块调节连接的模块参数的值。例如，您可以将 Knob 模块连接到模型中的 Gain 模块，并在仿真过程中调整其值。您可以修改 Knob 模块的刻度范围以适合您的数据。将 Knob 模块与其他 Dashboard 模块结合使用，可以创建交互式仪表板来控制您的模型。 Dashboard 模块不使用端口来连接到模型元素。要连接 Dashboard 模块，请使用连接模式。要在未连接的模块上进入连接模式，请将鼠标在要连接的模块上暂停并点击连接按钮 。"

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Connection", "连接", "要连接的模块参数值 参数值连接选项", "value", None),
    ("Scale Type", "刻度类型", "刻度的类型", "choice", "Linear"),
    ("Minimum", "最小", "最小刻度线值", "value", "0"),
    ("Maximum", "最大", "最大刻度线值", "value", "100"),
    ("Tick Interval", "刻度间隔", "主刻度线之间的间隔", "value", "auto"),
    ("Label", "标签", "模块标签位置", "choice", "Top"),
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
    # 连接：要填值或数据，取实例值或占位符
    _v = _get(values, "Connection")
    if _v not in (None, ''):
        parts.append("要连接的模块参数值 参数值连接选项 = " + _one(_v))
    # 刻度类型：选择量，按文档取值分支
    _v = _get(values, "Scale Type")
    if _v is None:
        parts.append("刻度的类型 = Linear")
    elif _same(_v, "Linear"):
        parts.append("刻度的类型 = Linear")
    elif _same(_v, "Log"):
        parts.append("刻度的类型 = Log")
    else:
        parts.append("刻度的类型 = " + _one(_v))
    # 最小：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("最小刻度线值 = 0")
    else:
        parts.append("最小刻度线值 = " + _one(_v))
    # 最大：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("最大刻度线值 = 100")
    else:
        parts.append("最大刻度线值 = " + _one(_v))
    # 刻度间隔：要填值或数据，取实例值或占位符
    _v = _get(values, "Tick Interval")
    if _v in (None, ''):
        parts.append("主刻度线之间的间隔 = auto")
    else:
        parts.append("主刻度线之间的间隔 = " + _one(_v))
    # 标签：选择量，按文档取值分支
    _v = _get(values, "Label")
    if _v is None:
        parts.append("模块标签位置 = Top")
    elif _same(_v, "Top"):
        parts.append("模块标签位置 = Top")
    elif _same(_v, "Bottom"):
        parts.append("模块标签位置 = Bottom")
    elif _same(_v, "Hide"):
        parts.append("模块标签位置 = Hide")
    else:
        parts.append("模块标签位置 = " + _one(_v))

