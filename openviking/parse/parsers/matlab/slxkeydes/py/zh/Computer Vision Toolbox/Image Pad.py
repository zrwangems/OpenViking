# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Computer Vision Toolbox/Utilities/Image_Pad.md
"""块描述：Image Pad（Computer Vision Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Image Pad"
TITLE = "Image Pad"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Utilities/Image_Pad.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过添加行、列或二者来填充图像"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Image Pad 模块通过填充图像的行、列或二者来扩展图像的维度。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("I", "input", "输入图像 matrix | array"),
    ("PVal", "input", "填充值 scalar"),
    ("Port_1", "output", "输出图像 matrix | array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Method", "Method", "填充方法", "choice", "Constant"),
    ("Pad value source", "Pad value source", "常量填充值来源", "choice", "Specify via dialog"),
    ("Pad value", "Pad value", "填充值", "value", "0"),
    ("Specify", "Specify", "填充大小指定格式", "choice", "Pad size"),
    ("Add columns to", "Add columns to", "列填充位置", "choice", "Left"),
    ("Output column mode", "Output column mode", "输出列大小调整方法", "choice", "User-specified"),
    ("Number of output columns", "Number of output columns", "输出图像中的列数", "value", "10"),
    ("Number of added columns", "Number of added columns", "添加到输入图像的列数", "value", "2"),
    ("Add rows to", "Add rows to", "行填充位置", "choice", "Top"),
    ("Output row mode", "Output row mode", "输出行大小调整方法", "choice", "User-specified"),
    ("Number of output rows", "Number of output rows", "输出图像中的行数", "value", "12"),
    ("Number of added rows", "Number of added rows", "添加到输入图像的行数", "value", "[2 3]"),
    ("Action when truncation occurs", "Action when truncation occurs", "输入信号被截断时的操作", "choice", "None"),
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
    # Method：选择量，按文档取值分支
    _v = _get(values, "Method")
    if _v is None:
        parts.append("填充方法 = Constant")
    elif _same(_v, "Constant"):
        parts.append("填充方法 = Constant")
    elif _same(_v, "Replicate"):
        parts.append("填充方法 = Replicate")
    elif _same(_v, "Symmetric"):
        parts.append("填充方法 = Symmetric")
    elif _same(_v, "Circular"):
        parts.append("填充方法 = Circular")
    else:
        parts.append("填充方法 = " + _one(_v))
    # Pad value source：选择量，按文档取值分支
    _v = _get(values, "Pad value source")
    if _v is None:
        parts.append("常量填充值来源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("常量填充值来源 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("常量填充值来源 = Input port")
    else:
        parts.append("常量填充值来源 = " + _one(_v))
    # Pad value：要填值或数据，取实例值或占位符
    _v = _get(values, "Pad value")
    if _v in (None, ''):
        parts.append("填充值 = 0")
    else:
        parts.append("填充值 = " + _one(_v))
    # Specify：选择量，按文档取值分支
    _v = _get(values, "Specify")
    if _v is None:
        parts.append("填充大小指定格式 = Pad size")
    elif _same(_v, "Pad size"):
        parts.append("填充大小指定格式 = Pad size")
    elif _same(_v, "Output size"):
        parts.append("填充大小指定格式 = Output size")
    else:
        parts.append("填充大小指定格式 = " + _one(_v))
    # Add columns to：选择量，按文档取值分支
    _v = _get(values, "Add columns to")
    if _v is None:
        parts.append("列填充位置 = Left")
    elif _same(_v, "Left"):
        parts.append("列填充位置 = Left")
    elif _same(_v, "Right"):
        parts.append("列填充位置 = Right")
    elif _same(_v, "Both left and right"):
        parts.append("列填充位置 = Both left and right")
    elif _same(_v, "No padding"):
        parts.append("列填充位置 = No padding")
    else:
        parts.append("列填充位置 = " + _one(_v))
    # Output column mode：选择量，按文档取值分支
    _v = _get(values, "Output column mode")
    if _v is None:
        parts.append("输出列大小调整方法 = User-specified")
    elif _same(_v, "User-specified"):
        parts.append("输出列大小调整方法 = User-specified")
    elif _same(_v, "Next power of two"):
        parts.append("输出列大小调整方法 = Next power of two")
    else:
        parts.append("输出列大小调整方法 = " + _one(_v))
    # Number of output columns：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of output columns")
    if _v in (None, ''):
        parts.append("输出图像中的列数 = 10")
    else:
        parts.append("输出图像中的列数 = " + _one(_v))
    # Number of added columns：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of added columns")
    if _v in (None, ''):
        parts.append("添加到输入图像的列数 = 2")
    else:
        parts.append("添加到输入图像的列数 = " + _one(_v))
    # Add rows to：选择量，按文档取值分支
    _v = _get(values, "Add rows to")
    if _v is None:
        parts.append("行填充位置 = Top")
    elif _same(_v, "Top"):
        parts.append("行填充位置 = Top")
    elif _same(_v, "Bottom"):
        parts.append("行填充位置 = Bottom")
    elif _same(_v, "Both top and bottom"):
        parts.append("行填充位置 = Both top and bottom")
    elif _same(_v, "No padding"):
        parts.append("行填充位置 = No padding")
    else:
        parts.append("行填充位置 = " + _one(_v))
    # Output row mode：选择量，按文档取值分支
    _v = _get(values, "Output row mode")
    if _v is None:
        parts.append("输出行大小调整方法 = User-specified")
    elif _same(_v, "User-specified"):
        parts.append("输出行大小调整方法 = User-specified")
    elif _same(_v, "Next power of two"):
        parts.append("输出行大小调整方法 = Next power of two")
    else:
        parts.append("输出行大小调整方法 = " + _one(_v))
    # Number of output rows：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of output rows")
    if _v in (None, ''):
        parts.append("输出图像中的行数 = 12")
    else:
        parts.append("输出图像中的行数 = " + _one(_v))
    # Number of added rows：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of added rows")
    if _v in (None, ''):
        parts.append("添加到输入图像的行数 = [2 3]")
    else:
        parts.append("添加到输入图像的行数 = " + _one(_v))
    # Action when truncation occurs：选择量，按文档取值分支
    _v = _get(values, "Action when truncation occurs")
    if _v is None:
        parts.append("输入信号被截断时的操作 = None")
    elif _same(_v, "None"):
        parts.append("输入信号被截断时的操作 = None")
    elif _same(_v, "Warning"):
        parts.append("输入信号被截断时的操作 = Warning")
    elif _same(_v, "Error"):
        parts.append("输入信号被截断时的操作 = Error")
    else:
        parts.append("输入信号被截断时的操作 = " + _one(_v))

