# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/HDL Coder/HDL Operations/Deserializer1D.md
"""块描述：Deserializer1D（HDL Coder，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Deserializer1D"
TITLE = "Deserializer1D"
TOOLBOX = "HDL Coder"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "HDL Coder/HDL Operations/Deserializer1D.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将标量流或较小向量转换为向量信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Deserializer1D 模块将较快的标量流或向量信号缓冲为较大、较慢的向量信号。根据 Ratio 和 Idle Cycle 值将较快的输入信号转换为较慢的信号，该转换会改变采样时间。此外，输出信号会延迟一个慢信号周期，因为串行化数据需要先收集，然后才能作为向量输出。有关详细信息，请参阅下面的示例。 可以将解串行化配置为依赖于有效输入信号 ValidIn 和启动信号 StartIn。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("S", "input", "串行输入数据信号 scalar"),
    ("ValidIn", "input", "有效输入控制信号 scalar"),
    ("StartIn", "input", "StartIn 控制信号 scalar"),
    ("P", "output", "解串行化（并行）数据输出信号 scalar | vector"),
    ("ValidOut", "output", "有效输出控制信号 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Ratio (Output Vector Size/Input Vector Size)", "Ratio (Output Vector Size/Input Vector Size)", "输出向量大小与输入向量大小之比 1", "value", None),
    ("Idle Cycles", "Idle Cycles", "空闲周期数 0", "value", None),
    ("Initial condition", "Initial condition", "初始输出数据信号值 0", "value", None),
    ("StartIn", "StartIn", "启用 StartIn 控制端口", "toggle", "off"),
    ("ValidIn", "ValidIn", "启用 ValidIn 控制端口", "toggle", "off"),
    ("ValidOut", "ValidOut", "启用 ValidOut 控制端口", "toggle", "off"),
    ("Input data port dimensions (-1 for inherited)", "Input data port dimensions (-1 for inherited)", "输入数据信号的大小 0", "value", None),
    ("Input sample time (-1 for inherited)", "Input sample time (-1 for inherited)", "输入采样时间 -1", "value", None),
    ("Input signal type", "Input signal type", "输入信号类型", "choice", "auto"),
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
    # Ratio (Output Vector Size/Input Vector Size)：要填值或数据，取实例值或占位符
    _v = _get(values, "Ratio (Output Vector Size/Input Vector Size)")
    if _v not in (None, ''):
        parts.append("输出向量大小与输入向量大小之比 1 = " + _one(_v))
    # Idle Cycles：要填值或数据，取实例值或占位符
    _v = _get(values, "Idle Cycles")
    if _v not in (None, ''):
        parts.append("空闲周期数 0 = " + _one(_v))
    # Initial condition：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial condition")
    if _v not in (None, ''):
        parts.append("初始输出数据信号值 0 = " + _one(_v))
    # StartIn：开关量，if/else 分支
    _v = _get(values, "StartIn")
    if _v is None:
        parts.append("启用 StartIn 控制端口 = 关")
    elif _on(_v):
        parts.append("启用 StartIn 控制端口 = 开")
    else:
        parts.append("启用 StartIn 控制端口 = 关")
    # ValidIn：开关量，if/else 分支
    _v = _get(values, "ValidIn")
    if _v is None:
        parts.append("启用 ValidIn 控制端口 = 关")
    elif _on(_v):
        parts.append("启用 ValidIn 控制端口 = 开")
    else:
        parts.append("启用 ValidIn 控制端口 = 关")
    # ValidOut：开关量，if/else 分支
    _v = _get(values, "ValidOut")
    if _v is None:
        parts.append("启用 ValidOut 控制端口 = 关")
    elif _on(_v):
        parts.append("启用 ValidOut 控制端口 = 开")
    else:
        parts.append("启用 ValidOut 控制端口 = 关")
    # Input data port dimensions (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input data port dimensions (-1 for inherited)")
    if _v not in (None, ''):
        parts.append("输入数据信号的大小 0 = " + _one(_v))
    # Input sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input sample time (-1 for inherited)")
    if _v not in (None, ''):
        parts.append("输入采样时间 -1 = " + _one(_v))
    # Input signal type：选择量，按文档取值分支
    _v = _get(values, "Input signal type")
    if _v is None:
        parts.append("输入信号类型 = auto")
    elif _same(_v, "auto"):
        parts.append("输入信号类型 = auto")
    elif _same(_v, "real"):
        parts.append("输入信号类型 = real")
    elif _same(_v, "complex"):
        parts.append("输入信号类型 = complex")
    else:
        parts.append("输入信号类型 = " + _one(_v))

