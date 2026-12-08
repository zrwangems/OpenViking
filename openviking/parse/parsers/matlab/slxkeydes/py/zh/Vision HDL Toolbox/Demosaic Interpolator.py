# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vision HDL Toolbox/Conversions/Demosaic_Interpolator.md
"""块描述：Demosaic Interpolator（Vision HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Demosaic Interpolator"
TITLE = "Demosaic Interpolator"
TOOLBOX = "Vision HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vision HDL Toolbox/Conversions/Demosaic_Interpolator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从 Bayer 模式像素流构建 RGB 像素数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Demosaic Interpolator 模块为流式视频数据提供 Bayer 模式插值滤波器。该模块使用适合硬件的无乘法器算法执行计算，以用于 HDL 代码生成。您可以选择低复杂度的双线性插值，或中等复杂度的梯度校正双线性插值。 当您选择双线性插值时，该模块仅使用加法和位移在 3×3 像素窗口上进行操作、当您选择梯度校正时，该模块在 5×5 像素窗口上进行操作。计算使用位移、加法和低阶规范符号位 (CSD) 乘法来执行。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("pixel", "input", "输入像素流 scalar | vector"),
    ("ctrl", "input", "与像素流关联的控制信号 pixelcontrol bus"),
    ("pixel", "output", "输出像素流 vector | matrix"),
    ("ctrl", "output", "与像素流关联的控制信号 pixelcontrol bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Interpolation algorithm", "Interpolation algorithm", "用于计算缺失像素值的算法", "choice", "Gradient-corrected linear"),
    ("Sensor alignment", "Sensor alignment", "输入流中像素的颜色序列", "choice", "RGGB"),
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
    # Interpolation algorithm：选择量，按文档取值分支
    _v = _get(values, "Interpolation algorithm")
    if _v is None:
        parts.append("用于计算缺失像素值的算法 = Gradient-corrected linear")
    elif _same(_v, "Gradient-corrected linear"):
        parts.append("用于计算缺失像素值的算法 = Gradient-corrected linear")
    elif _same(_v, "Bilinear"):
        parts.append("用于计算缺失像素值的算法 = Bilinear")
    else:
        parts.append("用于计算缺失像素值的算法 = " + _one(_v))
    # Sensor alignment：选择量，按文档取值分支
    _v = _get(values, "Sensor alignment")
    if _v is None:
        parts.append("输入流中像素的颜色序列 = RGGB")
    elif _same(_v, "RGGB"):
        parts.append("输入流中像素的颜色序列 = RGGB")
    elif _same(_v, "GBRG"):
        parts.append("输入流中像素的颜色序列 = GBRG")
    elif _same(_v, "GRBG"):
        parts.append("输入流中像素的颜色序列 = GRBG")
    elif _same(_v, "BGGR"):
        parts.append("输入流中像素的颜色序列 = BGGR")
    else:
        parts.append("输入流中像素的颜色序列 = " + _one(_v))
    # Line buffer size：要填值或数据，取实例值或占位符
    _v = _get(values, "Line buffer size")
    if _v in (None, ''):
        parts.append("行存储缓冲区的大小 = 2048")
    else:
        parts.append("行存储缓冲区的大小 = " + _one(_v))

