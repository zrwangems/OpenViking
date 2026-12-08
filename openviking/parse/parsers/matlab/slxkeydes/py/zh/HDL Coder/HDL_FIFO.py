# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/HDL Coder/HDL RAMs/HDL_FIFO.md
"""块描述：HDL_FIFO（HDL Coder，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "HDL_FIFO"
TITLE = "HDL FIFO"
TOOLBOX = "HDL Coder"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "HDL Coder/HDL RAMs/HDL_FIFO.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将输入样本序列存储在先进先出 (FIFO) 寄存器中"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "HDL FIFO 模块将输入样本序列存储在先进先出 (FIFO) 寄存器中。最先写入 FIFO 寄存器的数据最先输出。该模块实现在功能和行为方面类似于硬件平台中的 FIFO 单元。 HDL FIFO 模块内部使用 Simple Dual Port RAM System 模块。您可以使用 HDL FIFO 模块生成在大多数 FPGA 中映射到 RAM 的 HDL 代码。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "数据输入信号 scalar"),
    ("Push", "input", "写控制信号 scalar"),
    ("Pop", "input", "读控制信号 scalar"),
    ("rst", "input", "复位控制信号 scalar"),
    ("Out", "output", "数据输出信号 scalar"),
    ("Empty", "output", "数据输出信号 scalar"),
    ("Full", "output", "数据输出信号 scalar"),
    ("Num", "output", "条目数 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Register size", "Register size", "条目数 10", "value", None),
    ("Mode", "Mode", "操作模式", "choice", "'Classic'"),
    ("The ratio of output sample time to input sample time", "The ratio of output sample time to input sample time", "采样率比 1", "value", None),
    ("Push onto full register", "Push onto full register", "溢出条件", "choice", "'Warning'"),
    ("Pop empty register", "Pop empty register", "下溢条件", "choice", "'Warning'"),
    ("Show empty register indicator port (Empty)", "Show empty register indicator port (Empty)", "可选的 Empty 端口", "toggle", "on"),
    ("Show full register indicator port (Full)", "Show full register indicator port (Full)", "可选的 Full 端口", "toggle", "on"),
    ("Show number of register entries port (Num)", "Show number of register entries port (Num)", "可选的 Num 端口", "toggle", "on"),
    ("Local reset port", "Local reset port", "可选的复位端口", "toggle", "off"),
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
    # Register size：要填值或数据，取实例值或占位符
    _v = _get(values, "Register size")
    if _v not in (None, ''):
        parts.append("条目数 10 = " + _one(_v))
    # Mode：选择量，按文档取值分支
    _v = _get(values, "Mode")
    if _v is None:
        parts.append("操作模式 = 'Classic'")
    elif _same(_v, "'Classic'"):
        parts.append("操作模式 = 'Classic'")
    elif _same(_v, "'FWFT'"):
        parts.append("操作模式 = 'FWFT'")
    else:
        parts.append("操作模式 = " + _one(_v))
    # The ratio of output sample time to input sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "The ratio of output sample time to input sample time")
    if _v not in (None, ''):
        parts.append("采样率比 1 = " + _one(_v))
    # Push onto full register：选择量，按文档取值分支
    _v = _get(values, "Push onto full register")
    if _v is None:
        parts.append("溢出条件 = 'Warning'")
    elif _same(_v, "'Warning'"):
        parts.append("溢出条件 = 'Warning'")
    elif _same(_v, "'Ignore'"):
        parts.append("溢出条件 = 'Ignore'")
    elif _same(_v, "'Error'"):
        parts.append("溢出条件 = 'Error'")
    else:
        parts.append("溢出条件 = " + _one(_v))
    # Pop empty register：选择量，按文档取值分支
    _v = _get(values, "Pop empty register")
    if _v is None:
        parts.append("下溢条件 = 'Warning'")
    elif _same(_v, "'Warning'"):
        parts.append("下溢条件 = 'Warning'")
    elif _same(_v, "'Ignore'"):
        parts.append("下溢条件 = 'Ignore'")
    elif _same(_v, "'Error'"):
        parts.append("下溢条件 = 'Error'")
    else:
        parts.append("下溢条件 = " + _one(_v))
    # Show empty register indicator port (Empty)：开关量，if/else 分支
    _v = _get(values, "Show empty register indicator port (Empty)")
    if _v is None:
        parts.append("可选的 Empty 端口 = 开")
    elif _on(_v):
        parts.append("可选的 Empty 端口 = 开")
    else:
        parts.append("可选的 Empty 端口 = 关")
    # Show full register indicator port (Full)：开关量，if/else 分支
    _v = _get(values, "Show full register indicator port (Full)")
    if _v is None:
        parts.append("可选的 Full 端口 = 开")
    elif _on(_v):
        parts.append("可选的 Full 端口 = 开")
    else:
        parts.append("可选的 Full 端口 = 关")
    # Show number of register entries port (Num)：开关量，if/else 分支
    _v = _get(values, "Show number of register entries port (Num)")
    if _v is None:
        parts.append("可选的 Num 端口 = 开")
    elif _on(_v):
        parts.append("可选的 Num 端口 = 开")
    else:
        parts.append("可选的 Num 端口 = 关")
    # Local reset port：开关量，if/else 分支
    _v = _get(values, "Local reset port")
    if _v is None:
        parts.append("可选的复位端口 = 关")
    elif _on(_v):
        parts.append("可选的复位端口 = 开")
    else:
        parts.append("可选的复位端口 = 关")

