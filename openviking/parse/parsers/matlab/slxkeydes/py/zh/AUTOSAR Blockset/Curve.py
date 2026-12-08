# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/AUTOSAR Blockset/Classic Platform/Library Routines/Interpolation/Curve.md
"""块描述：Curve（AUTOSAR Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Curve"
TITLE = "Curve"
TOOLBOX = "AUTOSAR Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "AUTOSAR Blockset/Classic Platform/Library Routines/Interpolation/Curve.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "近似一维函数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Curve 模块执行一维插值查表，包括索引搜索。该表是函数的采样表示。断点集将输入值关联到表中的位置。您也可以将 Prelookup 和 Prelookup Using Curve 模块一起使用，以执行与此模块相同的操作。 如果为 AUTOSAR 模型选择了 AUTOSAR 4.x 代码替换库 (CRL)，则从此模块生成的代码将替换为在模块参数对话框中配置的 AUTOSAR 库例程。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u1", "input", "第一维输入 scalar | vector | matrix"),
    ("Port_1", "output", "通过查找或估计表值计算得到的输出 scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Targeted Routine Library", "Targeted Routine Library", "指示用于模块代码替换的 AUTOSAR 例程库 IFX", "choice", "(fixed-point)"),
    ("Targeted Routine", "Targeted Routine", "用于代码替换的 AUTOSAR 库例程", "choice", "Ifx_IntIpoCur"),
    ("Data specification", "Data specification", "表和断点的指定方法", "choice", "Table and breakpoints"),
    ("Name", "Name", "查找表对象的名称", "value", "[]"),
    ("Table data", "Table data", "定义输出值表", "value", "[1 2 4]"),
    ("Breakpoints specification", "Breakpoints specification", "断点的指定方法", "choice", "Explicit values"),
    ("Breakpoints", "Breakpoints", "显式断点值，或断点的第一点和间距", "value", "[10,22,31]"),
    ("First point", "First point", "均匀间隔断点数据中的第一个点", "value", "1"),
    ("Spacing", "Spacing", "均匀间隔断点之间的间距", "value", "1"),
    ("Edit table and breakpoints", "Edit table and breakpoints", "启动 Lookup Table Editor 对话框 button", "action", None),
    ("Index search method", "Index search method", "计算表索引的方法", "choice", "Linear search"),
    ("Begin index search using previous index result", "Begin index search using previous index result", "从上一时间步开始使用索引", "toggle", "off"),
    ("Interpolation method", "Interpolation method", "断点值之间的插值方法", "choice", "Linear point-slope"),
    ("Integer rounding mode", "Integer rounding mode", "定点运算的舍入模式", "choice", "Zero"),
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
    # Targeted Routine Library：选择量，按文档取值分支
    _v = _get(values, "Targeted Routine Library")
    if _v is None:
        parts.append("指示用于模块代码替换的 AUTOSAR 例程库 IFX = (fixed-point)")
    elif _same(_v, "(fixed-point)"):
        parts.append("指示用于模块代码替换的 AUTOSAR 例程库 IFX = (fixed-point)")
    elif _same(_v, "IFL (floating-point)"):
        parts.append("指示用于模块代码替换的 AUTOSAR 例程库 IFX = IFL (floating-point)")
    else:
        parts.append("指示用于模块代码替换的 AUTOSAR 例程库 IFX = " + _one(_v))
    # Targeted Routine：选择量，按文档取值分支
    _v = _get(values, "Targeted Routine")
    if _v is None:
        parts.append("用于代码替换的 AUTOSAR 库例程 = Ifx_IntIpoCur")
    elif _same(_v, "Ifx_IntIpoCur"):
        parts.append("用于代码替换的 AUTOSAR 库例程 = Ifx_IntIpoCur")
    elif _same(_v, "Ifl_IntIpoCur"):
        parts.append("用于代码替换的 AUTOSAR 库例程 = Ifl_IntIpoCur")
    else:
        parts.append("用于代码替换的 AUTOSAR 库例程 = " + _one(_v))
    # Data specification：选择量，按文档取值分支
    _v = _get(values, "Data specification")
    if _v is None:
        parts.append("表和断点的指定方法 = Table and breakpoints")
    elif _same(_v, "Table and breakpoints"):
        parts.append("表和断点的指定方法 = Table and breakpoints")
    elif _same(_v, "Lookup table object"):
        parts.append("表和断点的指定方法 = Lookup table object")
    else:
        parts.append("表和断点的指定方法 = " + _one(_v))
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v in (None, ''):
        parts.append("查找表对象的名称 = []")
    else:
        parts.append("查找表对象的名称 = " + _one(_v))
    # Table data：要填值或数据，取实例值或占位符
    _v = _get(values, "Table data")
    if _v in (None, ''):
        parts.append("定义输出值表 = [1 2 4]")
    else:
        parts.append("定义输出值表 = " + _one(_v))
    # Breakpoints specification：选择量，按文档取值分支
    _v = _get(values, "Breakpoints specification")
    if _v is None:
        parts.append("断点的指定方法 = Explicit values")
    elif _same(_v, "Explicit values"):
        parts.append("断点的指定方法 = Explicit values")
    elif _same(_v, "Even spacing"):
        parts.append("断点的指定方法 = Even spacing")
    else:
        parts.append("断点的指定方法 = " + _one(_v))
    # Breakpoints：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints")
    if _v in (None, ''):
        parts.append("显式断点值，或断点的第一点和间距 = [10,22,31]")
    else:
        parts.append("显式断点值，或断点的第一点和间距 = " + _one(_v))
    # First point：要填值或数据，取实例值或占位符
    _v = _get(values, "First point")
    if _v in (None, ''):
        parts.append("均匀间隔断点数据中的第一个点 = 1")
    else:
        parts.append("均匀间隔断点数据中的第一个点 = " + _one(_v))
    # Spacing：要填值或数据，取实例值或占位符
    _v = _get(values, "Spacing")
    if _v in (None, ''):
        parts.append("均匀间隔断点之间的间距 = 1")
    else:
        parts.append("均匀间隔断点之间的间距 = " + _one(_v))
    # Edit table and breakpoints：按钮型，只有帮助说明
    parts.append("启动 Lookup Table Editor 对话框")
    # Index search method：选择量，按文档取值分支
    _v = _get(values, "Index search method")
    if _v is None:
        parts.append("计算表索引的方法 = Linear search")
    elif _same(_v, "Linear search"):
        parts.append("计算表索引的方法 = Linear search")
    elif _same(_v, "Evenly spaced points"):
        parts.append("计算表索引的方法 = Evenly spaced points")
    elif _same(_v, "Binary search"):
        parts.append("计算表索引的方法 = Binary search")
    else:
        parts.append("计算表索引的方法 = " + _one(_v))
    # Begin index search using previous index result：开关量，if/else 分支
    _v = _get(values, "Begin index search using previous index result")
    if _v is None:
        parts.append("从上一时间步开始使用索引 = 关")
    elif _on(_v):
        parts.append("从上一时间步开始使用索引 = 开")
    else:
        parts.append("从上一时间步开始使用索引 = 关")
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("断点值之间的插值方法 = Linear point-slope")
    elif _same(_v, "Linear point-slope"):
        parts.append("断点值之间的插值方法 = Linear point-slope")
    elif _same(_v, "Flat"):
        parts.append("断点值之间的插值方法 = Flat")
    else:
        parts.append("断点值之间的插值方法 = " + _one(_v))
    # Integer rounding mode：选择量，按文档取值分支
    _v = _get(values, "Integer rounding mode")
    if _v is None:
        parts.append("定点运算的舍入模式 = Zero")
    elif _same(_v, "Zero"):
        parts.append("定点运算的舍入模式 = Zero")
    elif _same(_v, "Round"):
        parts.append("定点运算的舍入模式 = Round")
    else:
        parts.append("定点运算的舍入模式 = " + _one(_v))

