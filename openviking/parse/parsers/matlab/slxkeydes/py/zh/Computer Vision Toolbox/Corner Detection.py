# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Computer Vision Toolbox/Analysis & Enhancement/Corner_Detection.md
"""块描述：Corner Detection（Computer Vision Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Corner Detection"
TITLE = "Corner Detection"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Analysis & Enhancement/Corner_Detection.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算角点度量矩阵并在图像中查找角点"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Corner Detection 模块使用 Harris 角点检测（由 Harris 和 Stephens 提出）、最小特征值（由 Shi 和 Tomasi 提出）或局部强度比较（基于 Rosten 和 Drummond 的 Accelerated Segment Test, (FAST) 方法）方法来查找图像中的角点。该模块基于具有最大角点度量值的像素来查找图像中的角点。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("I", "input", "输入图像 matrix of intensity values"),
    ("Loc", "output", "角点位置 M -by-2 matrix"),
    ("Count", "output", "检测到的角点数量 scalar"),
    ("Metric", "output", "角点度量值 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Method", "Method", "角点检测方法 Harris corner detection", "choice", "(Harris & Stephens)"),
    ("Sensitivity factor (0<k<0.25)", "Sensitivity factor (0<k<0.25)", "敏感度因子", "value", "0.04"),
    ("Coefficients for separable smoothing filter", "Coefficients for separable smoothing filter", "滤波器系数 fspecial('gaussian', [1 5]", "value", "1.5)"),
    ("Intensity comparison threshold", "Intensity comparison threshold", "强度阈值", "value", "0.1"),
    ("Maximum angle to be considered a corner (in degrees)", "Maximum angle to be considered a corner (in degrees)", "最大角点角度", "value", "157.5"),
    ("Output", "Output", "模块输出", "value", "Corner location"),
    ("Maximum number of corners", "Maximum number of corners", "最大角点数量", "value", "200"),
    ("Minimum metric value that indicates a corner", "Minimum metric value that indicates a corner", "最小角点度量值", "value", "0.0005"),
    ("Neighborhood size", "Neighborhood size", "邻域大小", "value", "[11 11]"),
    ("Output variable size signal", "Output variable size signal", "可变大小信号", "toggle", "on"),
    ("Lock data type settings against change by the fixed-point tools", "Lock data type settings against change by the fixed-point tools", "数据类型覆盖", "toggle", "off"),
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
        parts.append("角点检测方法 Harris corner detection = (Harris & Stephens)")
    elif _same(_v, "(Harris & Stephens)"):
        parts.append("角点检测方法 Harris corner detection = (Harris & Stephens)")
    elif _same(_v, "Minimum eigenvalue (Shi & Tomasi)"):
        parts.append("角点检测方法 Harris corner detection = Minimum eigenvalue (Shi & Tomasi)")
    elif _same(_v, "Local intensity comparison (Rosten & Drummond)"):
        parts.append("角点检测方法 Harris corner detection = Local intensity comparison (Rosten & Drummond)")
    else:
        parts.append("角点检测方法 Harris corner detection = " + _one(_v))
    # Sensitivity factor (0<k<0.25)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensitivity factor (0<k<0.25)")
    if _v in (None, ''):
        parts.append("敏感度因子 = 0.04")
    else:
        parts.append("敏感度因子 = " + _one(_v))
    # Coefficients for separable smoothing filter：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients for separable smoothing filter")
    if _v in (None, ''):
        parts.append("滤波器系数 fspecial('gaussian', [1 5] = 1.5)")
    else:
        parts.append("滤波器系数 fspecial('gaussian', [1 5] = " + _one(_v))
    # Intensity comparison threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Intensity comparison threshold")
    if _v in (None, ''):
        parts.append("强度阈值 = 0.1")
    else:
        parts.append("强度阈值 = " + _one(_v))
    # Maximum angle to be considered a corner (in degrees)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum angle to be considered a corner (in degrees)")
    if _v in (None, ''):
        parts.append("最大角点角度 = 157.5")
    else:
        parts.append("最大角点角度 = " + _one(_v))
    # Output：要填值或数据，取实例值或占位符
    _v = _get(values, "Output")
    if _v in (None, ''):
        parts.append("模块输出 = Corner location")
    else:
        parts.append("模块输出 = " + _one(_v))
    # Maximum number of corners：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of corners")
    if _v in (None, ''):
        parts.append("最大角点数量 = 200")
    else:
        parts.append("最大角点数量 = " + _one(_v))
    # Minimum metric value that indicates a corner：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum metric value that indicates a corner")
    if _v in (None, ''):
        parts.append("最小角点度量值 = 0.0005")
    else:
        parts.append("最小角点度量值 = " + _one(_v))
    # Neighborhood size：要填值或数据，取实例值或占位符
    _v = _get(values, "Neighborhood size")
    if _v in (None, ''):
        parts.append("邻域大小 = [11 11]")
    else:
        parts.append("邻域大小 = " + _one(_v))
    # Output variable size signal：开关量，if/else 分支
    _v = _get(values, "Output variable size signal")
    if _v is None:
        parts.append("可变大小信号 = 开")
    elif _on(_v):
        parts.append("可变大小信号 = 开")
    else:
        parts.append("可变大小信号 = 关")
    # Lock data type settings against change by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against change by the fixed-point tools")
    if _v is None:
        parts.append("数据类型覆盖 = 关")
    elif _on(_v):
        parts.append("数据类型覆盖 = 开")
    else:
        parts.append("数据类型覆盖 = 关")

