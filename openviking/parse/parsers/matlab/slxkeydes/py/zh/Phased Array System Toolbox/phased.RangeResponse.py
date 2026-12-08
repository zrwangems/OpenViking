# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Phased Array System Toolbox/Detection/Range_Response.md
"""块描述：phased.RangeResponse（Phased Array System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.RangeResponse"
TITLE = "Range Response"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Detection/Range_Response.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "距离响应"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Range Response 模块使用匹配滤波器或基于 FFT 的算法对快时间（距离）数据执行距离滤波。输出通常用作检测器的输入。匹配滤波可提高脉冲波形的 SNR。对于连续 FM 信号，FFT 处理可提取 FMCW 波形的拍频。拍频与距离直接相关。 该模块的输入是雷达数据立方体。数据立方体的组织遵循 Phased Array System Toolbox™ 约定。立方体的第一维表示接收信号的快时间采样或距离。第二维表示多个空间通道，例如不同的传感器或波束。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "输入数据立方体 complex-valued K -by-1 column vector | complex-valued K -by- L matrix | complex-valued K -by- N -by- L array"),
    ("Coeff", "input", "匹配滤波器系数 complex-valued column vector"),
    ("XRef", "input", "参考信号 complex-valued K -by-1 column vector"),
    ("Resp", "output", "距离响应数据立方体 complex-valued M -element column vector | complex-valued M -by- L matrix | complex-valued M -by- N by- L array"),
    ("Range", "output", "沿距离维度的距离值 real-valued M -by-1 column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Measurement mode", "Measurement mode", "测量模式", "choice", "Monostatic"),
    ("Range processing method", "Range processing method", "距离处理方法", "choice", "Matched filter"),
    ("Propagation speed (m/s)", "Propagation speed (m/s)", "信号传播速度", "value", "physconst('LightSpeed')"),
    ("Inherit sample rate", "Inherit sample rate", "从上游模块继承采样率", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "信号采样率", "value", "1e6"),
    ("FM sweep slope (Hz/s)", "FM sweep slope (Hz/s)", "FM 扫频斜率", "value", "1e9"),
    ("Dechirp input signal", "Dechirp input signal", "启用输入信号去斜处理", "toggle", "on"),
    ("Source of FFT length in range processing", "Source of FFT length in range processing", "距离处理 FFT 长度的来源", "choice", "Auto"),
    ("FFT length in range processing", "FFT length in range processing", "距离处理", "value", "FFT length 1024"),
    ("Range processing window", "Range processing window", "距离 FFT 加权窗", "choice", "None"),
    ("Range sidelobe attenuation level", "Range sidelobe attenuation level", "距离处理的旁瓣衰减", "value", "30"),
    ("Set reference range at center", "Set reference range at center", "在距离网格中心设置参考距离", "toggle", "on"),
    ("Reference range (m)", "Reference range (m)", "距离网格的参考距离", "value", "0.0"),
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
    # Measurement mode：选择量，按文档取值分支
    _v = _get(values, "Measurement mode")
    if _v is None:
        parts.append("测量模式 = Monostatic")
    elif _same(_v, "Monostatic"):
        parts.append("测量模式 = Monostatic")
    elif _same(_v, "Bistatic"):
        parts.append("测量模式 = Bistatic")
    else:
        parts.append("测量模式 = " + _one(_v))
    # Range processing method：选择量，按文档取值分支
    _v = _get(values, "Range processing method")
    if _v is None:
        parts.append("距离处理方法 = Matched filter")
    elif _same(_v, "Matched filter"):
        parts.append("距离处理方法 = Matched filter")
    elif _same(_v, "FFT"):
        parts.append("距离处理方法 = FFT")
    else:
        parts.append("距离处理方法 = " + _one(_v))
    # Propagation speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Propagation speed (m/s)")
    if _v in (None, ''):
        parts.append("信号传播速度 = physconst('LightSpeed')")
    else:
        parts.append("信号传播速度 = " + _one(_v))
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
        parts.append("信号采样率 = 1e6")
    else:
        parts.append("信号采样率 = " + _one(_v))
    # FM sweep slope (Hz/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "FM sweep slope (Hz/s)")
    if _v in (None, ''):
        parts.append("FM 扫频斜率 = 1e9")
    else:
        parts.append("FM 扫频斜率 = " + _one(_v))
    # Dechirp input signal：开关量，if/else 分支
    _v = _get(values, "Dechirp input signal")
    if _v is None:
        parts.append("启用输入信号去斜处理 = 开")
    elif _on(_v):
        parts.append("启用输入信号去斜处理 = 开")
    else:
        parts.append("启用输入信号去斜处理 = 关")
    # Source of FFT length in range processing：选择量，按文档取值分支
    _v = _get(values, "Source of FFT length in range processing")
    if _v is None:
        parts.append("距离处理 FFT 长度的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("距离处理 FFT 长度的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("距离处理 FFT 长度的来源 = Property")
    else:
        parts.append("距离处理 FFT 长度的来源 = " + _one(_v))
    # FFT length in range processing：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT length in range processing")
    if _v in (None, ''):
        parts.append("距离处理 = FFT 长度 1024")
    else:
        parts.append("距离处理 = " + _one(_v))
    # Range processing window：选择量，按文档取值分支
    _v = _get(values, "Range processing window")
    if _v is None:
        parts.append("距离 FFT 加权窗 = None")
    elif _same(_v, "None"):
        parts.append("距离 FFT 加权窗 = None")
    elif _same(_v, "Hamming"):
        parts.append("距离 FFT 加权窗 = Hamming")
    elif _same(_v, "Chebyshev"):
        parts.append("距离 FFT 加权窗 = Chebyshev")
    elif _same(_v, "Hann"):
        parts.append("距离 FFT 加权窗 = Hann")
    elif _same(_v, "Kaiser"):
        parts.append("距离 FFT 加权窗 = Kaiser")
    elif _same(_v, "Taylor"):
        parts.append("距离 FFT 加权窗 = Taylor")
    else:
        parts.append("距离 FFT 加权窗 = " + _one(_v))
    # Range sidelobe attenuation level：要填值或数据，取实例值或占位符
    _v = _get(values, "Range sidelobe attenuation level")
    if _v in (None, ''):
        parts.append("距离处理的旁瓣衰减 = 30")
    else:
        parts.append("距离处理的旁瓣衰减 = " + _one(_v))
    # Set reference range at center：开关量，if/else 分支
    _v = _get(values, "Set reference range at center")
    if _v is None:
        parts.append("在距离网格中心设置参考距离 = 开")
    elif _on(_v):
        parts.append("在距离网格中心设置参考距离 = 开")
    else:
        parts.append("在距离网格中心设置参考距离 = 关")
    # Reference range (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference range (m)")
    if _v in (None, ''):
        parts.append("距离网格的参考距离 = 0.0")
    else:
        parts.append("距离网格的参考距离 = " + _one(_v))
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

