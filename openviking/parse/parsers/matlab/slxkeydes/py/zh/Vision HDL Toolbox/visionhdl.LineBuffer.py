# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vision HDL Toolbox/Utilities/Line_Buffer.md
"""块描述：visionhdl.LineBuffer（Vision HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "visionhdl.LineBuffer"
TITLE = "Line Buffer"
TOOLBOX = "Vision HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vision HDL Toolbox/Utilities/Line_Buffer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "存储视频行并返回邻域像素"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Line Buffer 模块从流式图像数据中选择邻域像素。它处理视频控制信号和边缘填充，并采用流水线方式以适用于高速视频设计。该模块一次输出邻域的一列。要组合邻域以进行进一步处理，请使用 shiftEnable 信号将输出列（包括填充）存储在移位寄存器中。当设计对同一邻域执行多项操作时，此模块允许您共享行缓冲资源。 以下波形显示 Line Buffer 模块返回组成 5×5 邻域的 5×1 像素列。所示时间帧位于输入帧的开头（左上角）。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("pixel", "input", "输入像素流 scalar | vector"),
    ("ctrl", "input", "与像素流关联的控制信号 pixelcontrol bus"),
    ("pixel", "output", "邻域的列 column vector | matrix"),
    ("ctrl", "output", "随输出列一起的控制信号 pixelcontrol bus"),
    ("shiftEnable", "output", "邻域列的有效信号 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Neighborhood size", "Neighborhood size", "输出邻域的大小", "value", "[3 3]"),
    ("Padding method", "Padding method", "填充输入图像边界的方法", "choice", "Symmetric"),
    ("Padding value", "Padding value", "用于填充输入图像边界的值", "value", "0"),
    ("Line buffer size", "Line buffer size", "行存储缓冲区的大小", "value", "2048"),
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
    # Neighborhood size：要填值或数据，取实例值或占位符
    _v = _get(values, "Neighborhood size")
    if _v in (None, ''):
        parts.append("输出邻域的大小 = [3 3]")
    else:
        parts.append("输出邻域的大小 = " + _one(_v))
    # Padding method：选择量，按文档取值分支
    _v = _get(values, "Padding method")
    if _v is None:
        parts.append("填充输入图像边界的方法 = Symmetric")
    elif _same(_v, "Symmetric"):
        parts.append("填充输入图像边界的方法 = Symmetric")
    elif _same(_v, "Constant"):
        parts.append("填充输入图像边界的方法 = Constant")
    elif _same(_v, "Replicate"):
        parts.append("填充输入图像边界的方法 = Replicate")
    elif _same(_v, "Reflection"):
        parts.append("填充输入图像边界的方法 = Reflection")
    elif _same(_v, "None"):
        parts.append("填充输入图像边界的方法 = None")
    else:
        parts.append("填充输入图像边界的方法 = " + _one(_v))
    # Padding value：要填值或数据，取实例值或占位符
    _v = _get(values, "Padding value")
    if _v in (None, ''):
        parts.append("用于填充输入图像边界的值 = 0")
    else:
        parts.append("用于填充输入图像边界的值 = " + _one(_v))
    # Line buffer size：要填值或数据，取实例值或占位符
    _v = _get(values, "Line buffer size")
    if _v in (None, ''):
        parts.append("行存储缓冲区的大小 = 2048")
    else:
        parts.append("行存储缓冲区的大小 = " + _one(_v))

