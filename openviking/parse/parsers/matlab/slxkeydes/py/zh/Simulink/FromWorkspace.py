# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Sources/From_Workspace.md
"""块描述：FromWorkspace（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FromWorkspace"
TITLE = "From Workspace"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Sources/From_Workspace.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将信号数据从工作区加载到 Simulink 模型中"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "From Workspace 模块将数据从工作区读入 Simulink® 模型，并在模块的输出端以信号或非虚拟总线形式提供数据。您可以从基础工作区、模型工作区或封装工作区加载数据。您可以使用 From Workspace 模块将信号数据从引用模型或子系统可访问的工作区加载到模型层次结构中的任何模型或子系统中。 您可以指定模块如何从工作区数据构造输出，包括输出采样周期、内插和外插行为，以及是否使用过零检测。 From Workspace 模块图标显示数据参数的值。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "从工作区加载的数据 标量 | 向量 | 矩阵 | 数组"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号", "过零检测")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Data", "数据", "要从工作区加载的数据 timeseries", "value", "object"),
    ("Output data type", "输出数据类型", "加载的工作区数据类型", "value", "Inherit: auto"),
    ("Sample time", "采样时间", "输出采样周期和可选时间偏移量", "value", "0"),
    ("Interpolate data", "数据插值", "插值方法", "toggle", "on"),
    ("Enable zero-crossing detection", "启用过零检测", "过零检测", "toggle", "on"),
    ("Form output after final data value by", "最终数据值之后的输出", "确定最后一个数据点之后的模块输出的方法", "choice", "Extrapolation"),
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
    # 数据：要填值或数据，取实例值或占位符
    _v = _get(values, "Data")
    if _v in (None, ''):
        parts.append("要从工作区加载的数据 timeseries = 对象")
    else:
        parts.append("要从工作区加载的数据 timeseries = " + _one(_v))
    # 输出数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("加载的工作区数据类型 = Inherit: auto")
    else:
        parts.append("加载的工作区数据类型 = " + _one(_v))
    # 采样时间：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("输出采样周期和可选时间偏移量 = 0")
    else:
        parts.append("输出采样周期和可选时间偏移量 = " + _one(_v))
    # 数据插值：开关量，if/else 分支
    _v = _get(values, "Interpolate data")
    if _v is None:
        parts.append("插值方法 = 开")
    elif _on(_v):
        parts.append("插值方法 = 开")
    else:
        parts.append("插值方法 = 关")
    # 启用过零检测：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("过零检测 = 开")
    elif _on(_v):
        parts.append("过零检测 = 开")
    else:
        parts.append("过零检测 = 关")
    # 最终数据值之后的输出：选择量，按文档取值分支
    _v = _get(values, "Form output after final data value by")
    if _v is None:
        parts.append("确定最后一个数据点之后的模块输出的方法 = 外插")
    elif _same(_v, "Extrapolation"):
        parts.append("确定最后一个数据点之后的模块输出的方法 = 外插")
    elif _same(_v, "Setting to zero"):
        parts.append("确定最后一个数据点之后的模块输出的方法 = 设置为零")
    elif _same(_v, "Holding final value"):
        parts.append("确定最后一个数据点之后的模块输出的方法 = 保持最终值")
    elif _same(_v, "Cyclic repetition"):
        parts.append("确定最后一个数据点之后的模块输出的方法 = 循环重复")
    else:
        parts.append("确定最后一个数据点之后的模块输出的方法 = " + _one(_v))

