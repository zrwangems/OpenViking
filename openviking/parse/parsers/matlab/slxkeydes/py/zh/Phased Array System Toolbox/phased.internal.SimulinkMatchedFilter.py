# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Phased Array System Toolbox/Detection/Matched_Filter.md
"""块描述：phased.internal.SimulinkMatchedFilter（Phased Array System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.internal.SimulinkMatchedFilter"
TITLE = "Matched Filter"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Detection/Matched_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "匹配滤波器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Matched Filter 模块实现输入信号的匹配滤波。匹配滤波是一种 FIR 滤波操作，其系数等于发射信号的时间反转样本。该滤波器可在检测前提高 SNR。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "输入信号 M -by- N complex valued matrix"),
    ("Coeff", "input", "匹配滤波器系数 M -length complex column vector"),
    ("Y", "output", "匹配滤波器输出 M -by- N complex valued matrix"),
    ("G", "output", "匹配滤波器增益 N -length real-valued"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source of coefficients", "Source of coefficients", "匹配滤波器系数的来源", "choice", "Property"),
    ("Coefficients", "Coefficients", "匹配滤波器系数 [1;1]", "value", None),
    ("Spectrum window", "Spectrum window", "用于频谱加权的窗", "choice", "None"),
    ("Spectrum window range (Hz)", "Spectrum window range (Hz)", "频谱窗覆盖区域 [0, 1e5]", "value", None),
    ("Inherit sample rate", "Inherit sample rate", "从上游模块继承采样率", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "输出波形的采样率", "value", "1e6"),
    ("Sidelobe attenuation level", "Sidelobe attenuation level", "窗旁瓣衰减电平 30", "value", None),
    ("Kaiser shape parameter", "Kaiser shape parameter", "Kaiser 形状参数 0.5", "value", None),
    ("Number of constant level sidelobes", "Number of constant level sidelobes", "Taylor 窗中近似恒定旁瓣的数量 4", "value", None),
    ("Enable SNR gain output", "Enable SNR gain output", "启用 SNR 增益输出", "toggle", "off"),
    ("Simulate using", "Simulate using", "模块仿真方法 Interpreted", "choice", "Execution"),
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
    # Source of coefficients：选择量，按文档取值分支
    _v = _get(values, "Source of coefficients")
    if _v is None:
        parts.append("匹配滤波器系数的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("匹配滤波器系数的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("匹配滤波器系数的来源 = Input port")
    else:
        parts.append("匹配滤波器系数的来源 = " + _one(_v))
    # Coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficients")
    if _v not in (None, ''):
        parts.append("匹配滤波器系数 [1;1] = " + _one(_v))
    # Spectrum window：选择量，按文档取值分支
    _v = _get(values, "Spectrum window")
    if _v is None:
        parts.append("用于频谱加权的窗 = None")
    elif _same(_v, "None"):
        parts.append("用于频谱加权的窗 = None")
    elif _same(_v, "Hamming"):
        parts.append("用于频谱加权的窗 = Hamming")
    elif _same(_v, "Chebyshev"):
        parts.append("用于频谱加权的窗 = Chebyshev")
    elif _same(_v, "Hann"):
        parts.append("用于频谱加权的窗 = Hann")
    elif _same(_v, "Kaiser"):
        parts.append("用于频谱加权的窗 = Kaiser")
    elif _same(_v, "Taylor"):
        parts.append("用于频谱加权的窗 = Taylor")
    else:
        parts.append("用于频谱加权的窗 = " + _one(_v))
    # Spectrum window range (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Spectrum window range (Hz)")
    if _v not in (None, ''):
        parts.append("频谱窗覆盖区域 [0, 1e5] = " + _one(_v))
    # Inherit sample rate：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate")
    if _v is None:
        parts.append("从上游模块继承采样率 = 开")
    elif _on(_v):
        parts.append("从上游模块继承采样率 = 开")
    else:
        parts.append("从上游模块继承采样率 = 关")
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("输出波形的采样率 = 1e6")
    else:
        parts.append("输出波形的采样率 = " + _one(_v))
    # Sidelobe attenuation level：要填值或数据，取实例值或占位符
    _v = _get(values, "Sidelobe attenuation level")
    if _v not in (None, ''):
        parts.append("窗旁瓣衰减电平 30 = " + _one(_v))
    # Kaiser shape parameter：要填值或数据，取实例值或占位符
    _v = _get(values, "Kaiser shape parameter")
    if _v not in (None, ''):
        parts.append("Kaiser 形状参数 0.5 = " + _one(_v))
    # Number of constant level sidelobes：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of constant level sidelobes")
    if _v not in (None, ''):
        parts.append("Taylor 窗中近似恒定旁瓣的数量 4 = " + _one(_v))
    # Enable SNR gain output：开关量，if/else 分支
    _v = _get(values, "Enable SNR gain output")
    if _v is None:
        parts.append("启用 SNR 增益输出 = 关")
    elif _on(_v):
        parts.append("启用 SNR 增益输出 = 开")
    else:
        parts.append("启用 SNR 增益输出 = 关")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("模块仿真方法 Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("模块仿真方法 Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("模块仿真方法 Interpreted = Code Generation")
    else:
        parts.append("模块仿真方法 Interpreted = " + _one(_v))

