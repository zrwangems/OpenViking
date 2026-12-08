# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/HDL Coder/Lookup Tables/Cosine_HDL_Optimized.md
"""块描述：Sine and Cosine HDL optimized block（HDL Coder，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Sine and Cosine HDL optimized block"
TITLE = "Cosine HDL Optimized"
TOOLBOX = "HDL Coder"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "HDL Coder/Lookup Tables/Cosine_HDL_Optimized.md",
    "HDL Coder/Lookup Tables/Sine_HDL_Optimized.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用针对 HDL 代码生成优化的查找表方法实现定点正弦波和余弦波"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Sine HDL Optimized 模块和 Cosine HDL Optimized 模块使用利用四分之一波对称性的查找表方法实现定点正弦波或余弦波。 为实现最高效的 HDL 实现，请将模块配置为使用 2 的整数次幂作为元素数。在模块参数对话框中，对于 Number of data points，指定一个为 2 的整数次幂的整数。也就是说，将查找表数据点指定为 (2^n)，其中 n 是整数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "用于实现正弦波或余弦波的输入信号 real-valued signal"),
    ("sin(2*pi*u)", "output", "定点正弦波 real-valued fixed-point signal"),
    ("cos(2*pi*u)", "output", "定点余弦波 real-valued fixed-point signal"),
    ("exp(j*2*pi*u)", "output", "复指数 complex-valued fixed-point signal"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Output formula", "Output formula", "选择要输出的信号", "choice", "cos(2*pi*u)"),
    ("Number of data points", "Number of data points", "指定要从查找表中检索的数据点数", "value", "64"),
    ("Table data type", "Table data type", "指定表数据类型", "value", "fixdt(0,16,15)"),
    ("Data type assistant", "Data type assistant", "选择数据类型的指定模式", "value", "Fixed point"),
    ("Simulate RAM Delay", "Simulate RAM Delay", "插入单位延迟", "toggle", "off"),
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
    # Output formula：选择量，按文档取值分支
    _v = _get(values, "Output formula")
    if _v is None:
        parts.append("选择要输出的信号 = cos(2*pi*u)")
    elif _same(_v, "cos(2*pi*u)"):
        parts.append("选择要输出的信号 = cos(2*pi*u)")
    elif _same(_v, "sin(2*pi*u)"):
        parts.append("选择要输出的信号 = sin(2*pi*u)")
    elif _same(_v, "exp(j*2*pi*u)"):
        parts.append("选择要输出的信号 = exp(j*2*pi*u)")
    elif _same(_v, "sin(2*pi*u) and cos(2*pi*u)"):
        parts.append("选择要输出的信号 = sin(2*pi*u) and cos(2*pi*u)")
    else:
        parts.append("选择要输出的信号 = " + _one(_v))
    # Number of data points：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of data points")
    if _v in (None, ''):
        parts.append("指定要从查找表中检索的数据点数 = 64")
    else:
        parts.append("指定要从查找表中检索的数据点数 = " + _one(_v))
    # Table data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Table data type")
    if _v in (None, ''):
        parts.append("指定表数据类型 = fixdt(0,16,15)")
    else:
        parts.append("指定表数据类型 = " + _one(_v))
    # Data type assistant：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type assistant")
    if _v in (None, ''):
        parts.append("选择数据类型的指定模式 = Fixed point")
    else:
        parts.append("选择数据类型的指定模式 = " + _one(_v))
    # Simulate RAM Delay：开关量，if/else 分支
    _v = _get(values, "Simulate RAM Delay")
    if _v is None:
        parts.append("插入单位延迟 = 关")
    elif _on(_v):
        parts.append("插入单位延迟 = 开")
    else:
        parts.append("插入单位延迟 = 关")

