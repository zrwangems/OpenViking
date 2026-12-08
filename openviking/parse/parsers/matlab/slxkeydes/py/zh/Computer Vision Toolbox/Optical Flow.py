# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Computer Vision Toolbox/Analysis & Enhancement/Optical_Flow.md
"""块描述：Optical Flow（Computer Vision Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Optical Flow"
TITLE = "Optical Flow"
TOOLBOX = "Computer Vision Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Computer Vision Toolbox/Analysis & Enhancement/Optical_Flow.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "估计对象速度"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Optical Flow 模块使用 Horn-Schunck 或 Lucas-Kanade 方法估计两幅图像之间或一个视频帧与另一个帧之间对象运动的方向和速度。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("I/I1", "input", "图像或视频帧 scalar | vector | matrix"),
    ("I2", "input", "图像 scalar | vector | matrix"),
    ("|V|^2", "output", "速度幅值 scalar | vector | matrix"),
    ("V", "output", "复数形式的速度分量 scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Method", "Method", "光流计算方法", "choice", "Horn-Schunck"),
    ("Compute optical flow between", "Compute optical flow between", "计算光流 Current frame and", "choice", "N-th frame back"),
    ("N", "N", "帧数", "value", "1"),
    ("Smoothness factor", "Smoothness factor", "平滑度因子", "value", "1"),
    ("Stop iterative solution", "Stop iterative solution", "停止迭代求解", "choice", "When maximum number of iterations is reached"),
    ("Maximum number of iterations", "Maximum number of iterations", "最大迭代次数", "value", "10"),
    ("Velocity output", "Velocity output", "光流输出", "value", "Magnitude-squared"),
    ("Temporal gradient filter", "Temporal gradient filter", "用于时间梯度的滤波器 Difference filter", "choice", "[-1 1]"),
    ("Number of input frames to buffer", "Number of input frames to buffer", "为平滑而缓冲的输入帧数", "value", "3"),
    ("Standard deviation for image smoothing filter", "Standard deviation for image smoothing filter", "图像平滑滤波器的标准差", "value", "1.5"),
    ("Standard deviation for gradient smoothing filter", "Standard deviation for gradient smoothing filter", "梯度平滑滤波器的标准差", "value", "1"),
    ("Discard normal flow estimates when constraint equation is ill-conditioned", "Discard normal flow estimates when constraint equation is ill-conditioned", "丢弃法向流估计", "toggle", "off"),
    ("Output image corresponding to motion vectors (accounts for block delay)", "Output image corresponding to motion vectors (accounts for block delay)", "与运动向量对应的输出图像", "toggle", "off"),
    ("Threshold for noise reduction", "Threshold for noise reduction", "降噪阈值", "value", "0.0039"),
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
        parts.append("光流计算方法 = Horn-Schunck")
    elif _same(_v, "Horn-Schunck"):
        parts.append("光流计算方法 = Horn-Schunck")
    elif _same(_v, "Lucas-Kanade"):
        parts.append("光流计算方法 = Lucas-Kanade")
    else:
        parts.append("光流计算方法 = " + _one(_v))
    # Compute optical flow between：选择量，按文档取值分支
    _v = _get(values, "Compute optical flow between")
    if _v is None:
        parts.append("计算光流 Current frame and = N-th frame back")
    elif _same(_v, "N-th frame back"):
        parts.append("计算光流 Current frame and = N-th frame back")
    elif _same(_v, "Two images"):
        parts.append("计算光流 Current frame and = Two images")
    else:
        parts.append("计算光流 Current frame and = " + _one(_v))
    # N：要填值或数据，取实例值或占位符
    _v = _get(values, "N")
    if _v in (None, ''):
        parts.append("帧数 = 1")
    else:
        parts.append("帧数 = " + _one(_v))
    # Smoothness factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Smoothness factor")
    if _v in (None, ''):
        parts.append("平滑度因子 = 1")
    else:
        parts.append("平滑度因子 = " + _one(_v))
    # Stop iterative solution：选择量，按文档取值分支
    _v = _get(values, "Stop iterative solution")
    if _v is None:
        parts.append("停止迭代求解 = When maximum number of iterations is reached")
    elif _same(_v, "When maximum number of iterations is reached"):
        parts.append("停止迭代求解 = When maximum number of iterations is reached")
    elif _same(_v, "When velocity difference falls below threshold"):
        parts.append("停止迭代求解 = When velocity difference falls below threshold")
    elif _same(_v, "Whichever comes first"):
        parts.append("停止迭代求解 = Whichever comes first")
    else:
        parts.append("停止迭代求解 = " + _one(_v))
    # Maximum number of iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of iterations")
    if _v in (None, ''):
        parts.append("最大迭代次数 = 10")
    else:
        parts.append("最大迭代次数 = " + _one(_v))
    # Velocity output：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity output")
    if _v in (None, ''):
        parts.append("光流输出 = Magnitude-squared")
    else:
        parts.append("光流输出 = " + _one(_v))
    # Temporal gradient filter：选择量，按文档取值分支
    _v = _get(values, "Temporal gradient filter")
    if _v is None:
        parts.append("用于时间梯度的滤波器 Difference filter = [-1 1]")
    elif _same(_v, "[-1 1]"):
        parts.append("用于时间梯度的滤波器 Difference filter = [-1 1]")
    elif _same(_v, "Derivative of Gaussian"):
        parts.append("用于时间梯度的滤波器 Difference filter = Derivative of Gaussian")
    else:
        parts.append("用于时间梯度的滤波器 Difference filter = " + _one(_v))
    # Number of input frames to buffer：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of input frames to buffer")
    if _v in (None, ''):
        parts.append("为平滑而缓冲的输入帧数 = 3")
    else:
        parts.append("为平滑而缓冲的输入帧数 = " + _one(_v))
    # Standard deviation for image smoothing filter：要填值或数据，取实例值或占位符
    _v = _get(values, "Standard deviation for image smoothing filter")
    if _v in (None, ''):
        parts.append("图像平滑滤波器的标准差 = 1.5")
    else:
        parts.append("图像平滑滤波器的标准差 = " + _one(_v))
    # Standard deviation for gradient smoothing filter：要填值或数据，取实例值或占位符
    _v = _get(values, "Standard deviation for gradient smoothing filter")
    if _v in (None, ''):
        parts.append("梯度平滑滤波器的标准差 = 1")
    else:
        parts.append("梯度平滑滤波器的标准差 = " + _one(_v))
    # Discard normal flow estimates when constraint equation is ill-conditioned：开关量，if/else 分支
    _v = _get(values, "Discard normal flow estimates when constraint equation is ill-conditioned")
    if _v is None:
        parts.append("丢弃法向流估计 = 关")
    elif _on(_v):
        parts.append("丢弃法向流估计 = 开")
    else:
        parts.append("丢弃法向流估计 = 关")
    # Output image corresponding to motion vectors (accounts for block delay)：开关量，if/else 分支
    _v = _get(values, "Output image corresponding to motion vectors (accounts for block delay)")
    if _v is None:
        parts.append("与运动向量对应的输出图像 = 关")
    elif _on(_v):
        parts.append("与运动向量对应的输出图像 = 开")
    else:
        parts.append("与运动向量对应的输出图像 = 关")
    # Threshold for noise reduction：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for noise reduction")
    if _v in (None, ''):
        parts.append("降噪阈值 = 0.0039")
    else:
        parts.append("降噪阈值 = " + _one(_v))

