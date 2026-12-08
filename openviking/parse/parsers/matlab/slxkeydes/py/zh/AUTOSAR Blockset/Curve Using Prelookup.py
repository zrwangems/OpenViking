# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/AUTOSAR Blockset/Classic Platform/Library Routines/Interpolation/Curve_Using_Prelookup.md
"""块描述：Curve Using Prelookup（AUTOSAR Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Curve Using Prelookup"
TITLE = "Curve Using Prelookup"
TOOLBOX = "AUTOSAR Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "AUTOSAR Blockset/Classic Platform/Library Routines/Interpolation/Curve_Using_Prelookup.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用预先计算出的索引和小数值来加速一维函数的逼近"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Curve Using Prelookup 模块旨在与 Prelookup 模块配合使用。此模块使预查找结果能够驱动多个插值结果。 Prelookup 模块计算索引和区间小数，用于指定其输入值 u 与断点数据集的关系，并将得到的索引和小数值馈入 Curve Using Prelookup 模块以对一维表进行插值。 Prelookup 和 Curve Using Prelookup 模块具有分布式算法；二者一起使用时，所执行的算法操作与 Curve 模块相同。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("kf1", "input", "包含索引 k 和小数 f 的输入 Ifx_DPResultU16_Type | Ifl_DPResultF32_Type"),
    ("Port 1", "output", "一维函数的逼近 single | int8 | uint8 | int16 | uint16 | int32 | uint32 | fixdt(1,16) | fixdt(1,16,0) | fixdt(1,16,2^0,0) |"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Targeted Routine Library", "Targeted Routine Library", "指示用于模块代码替换的 AUTOSAR 例程库 IFX", "choice", "(fixed-point)"),
    ("Targeted Routine", "Targeted Routine", "用于代码替换的 AUTOSAR 库例程", "choice", "Ifx_IpoCur"),
    ("Data Specification", "Data Specification", "选择如何输入表数据", "choice", "Explicit values"),
    ("Name", "Name", "Simulink.LookupTable 对象的名称 Simulink.LookupTable object", "value", None),
    ("Table data", "Table data", "定义输出值表", "value", "[1 2 4]"),
    ("Edit table and breakpoints", "Edit table and breakpoints", "启动 Lookup Table Editor 对话框 button", "action", None),
    ("Interpolation method", "Interpolation method", "选择 Linear point-slope 或 Flat 插值方法", "choice", "Linear point-slope"),
    ("Integer rounding mode", "Integer rounding mode", "定点或浮点运算的舍入模式", "choice", "Zero"),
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
        parts.append("用于代码替换的 AUTOSAR 库例程 = Ifx_IpoCur")
    elif _same(_v, "Ifx_IpoCur"):
        parts.append("用于代码替换的 AUTOSAR 库例程 = Ifx_IpoCur")
    elif _same(_v, "Ifl_IpoCur"):
        parts.append("用于代码替换的 AUTOSAR 库例程 = Ifl_IpoCur")
    else:
        parts.append("用于代码替换的 AUTOSAR 库例程 = " + _one(_v))
    # Data Specification：选择量，按文档取值分支
    _v = _get(values, "Data Specification")
    if _v is None:
        parts.append("选择如何输入表数据 = Explicit values")
    elif _same(_v, "Explicit values"):
        parts.append("选择如何输入表数据 = Explicit values")
    elif _same(_v, "Lookup table object"):
        parts.append("选择如何输入表数据 = Lookup table object")
    else:
        parts.append("选择如何输入表数据 = " + _one(_v))
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v not in (None, ''):
        parts.append("Simulink.LookupTable 对象的名称 Simulink.LookupTable object = " + _one(_v))
    # Table data：要填值或数据，取实例值或占位符
    _v = _get(values, "Table data")
    if _v in (None, ''):
        parts.append("定义输出值表 = [1 2 4]")
    else:
        parts.append("定义输出值表 = " + _one(_v))
    # Edit table and breakpoints：按钮型，只有帮助说明
    parts.append("启动 Lookup Table Editor 对话框")
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("选择 Linear point-slope 或 Flat 插值方法 = Linear point-slope")
    elif _same(_v, "Linear point-slope"):
        parts.append("选择 Linear point-slope 或 Flat 插值方法 = Linear point-slope")
    elif _same(_v, "Flat"):
        parts.append("选择 Linear point-slope 或 Flat 插值方法 = Flat")
    else:
        parts.append("选择 Linear point-slope 或 Flat 插值方法 = " + _one(_v))
    # Integer rounding mode：选择量，按文档取值分支
    _v = _get(values, "Integer rounding mode")
    if _v is None:
        parts.append("定点或浮点运算的舍入模式 = Zero")
    elif _same(_v, "Zero"):
        parts.append("定点或浮点运算的舍入模式 = Zero")
    elif _same(_v, "Round"):
        parts.append("定点或浮点运算的舍入模式 = Round")
    else:
        parts.append("定点或浮点运算的舍入模式 = " + _one(_v))

