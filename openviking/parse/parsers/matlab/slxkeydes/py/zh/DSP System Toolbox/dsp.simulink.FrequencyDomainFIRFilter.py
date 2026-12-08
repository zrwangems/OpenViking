# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Filtering/Filter Implementations/Frequency_Domain_FIR_Filter.md
"""块描述：dsp.simulink.FrequencyDomainFIRFilter（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.FrequencyDomainFIRFilter"
TITLE = "Frequency-Domain FIR Filter"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Filter Implementations/Frequency_Domain_FIR_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在频域中对输入信号进行滤波"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Frequency-Domain FIR Filter 模块实现基于频域快速傅里叶变换 (FFT) 的滤波，以对流式输入信号进行滤波。在时域中，滤波操作涉及输入与有限冲激响应 (FIR) 滤波器的冲激响应之间的卷积。在频域中，滤波操作涉及输入的傅里叶变换与冲激响应的傅里叶变换的相乘。随着冲激响应变长，频域滤波比时域滤波更高效。您可以通过将 Numerator domain 设置为 Frequency，直接在频域中指定滤波器系数。 此模块使用重叠保留法和重叠相加法执行频域滤波。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "数据输入 vector | matrix"),
    ("Num", "input", "时域 FIR 滤波器系数 row vector | matrix (since R2024a)"),
    ("NumFFT", "input", "频域 FIR 滤波器系数 row vector | matrix | 3-D array (since R2024a)"),
    ("output", "", "滤波后输出 vector | matrix | 3D array (since R2024a)"),
    ("latency", "", "滤波器延迟 positive integer"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Frequency-domain filter method", "Frequency-domain filter method", "频域中的滤波方法", "choice", "Overlap-save"),
    ("Numerator domain", "Numerator domain", "Numerator domain", "choice", "Time"),
    ("Specify coefficients from input port", "Specify coefficients from input port", "用于指定时域 FIR 滤波器系数的标志", "toggle", "off"),
    ("Filter coefficients", "Filter coefficients", "时域", "value", "FIR filter coefficients fir1(100,0.3)"),
    ("Specify frequency response from input port", "Specify frequency response from input port", "用于指定频域滤波器系数的标志", "toggle", "off"),
    ("Frequency response", "Frequency response", "滤波器的频率响应", "value", "fft(fir1(100,0.3),202)"),
    ("Number of propagation paths", "Number of propagation paths", "每个输入通道与输出通道对之间的传播路径数", "value", "1"),
    ("Sum filtered output contributions from all input channels", "Sum filtered output contributions from all input channels", "用于对所有输入通道的滤波输出贡献求和的选项", "choice", "true"),
    ("Partition numerator to reduce latency", "Partition numerator to reduce latency", "用于对分子进行分区以减少延迟的选项", "toggle", "off"),
    ("Numerator partition length", "Numerator partition length", "分子的分区长度", "value", "32"),
    ("Time-domain numerator length", "Time-domain numerator length", "时域分子长度", "value", "101"),
    ("Inherit FFT length from numerator length", "Inherit FFT length from numerator length", "用于从分子长度继承 FFT 长度的标志", "toggle", "on"),
    ("FFT length", "FFT length", "FFT 长度", "value", "1024"),
    ("Filter is real", "Filter is real", "用于指定滤波器是否为实数的标志", "choice", "true"),
    ("Output filter latency", "Output filter latency", "用于输出滤波器延迟的标志", "choice", "'off'"),
    ("View Filter Response", "View Filter Response", "可视化频率响应 button", "action", None),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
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
    # Frequency-domain filter method：选择量，按文档取值分支
    _v = _get(values, "Frequency-domain filter method")
    if _v is None:
        parts.append("频域中的滤波方法 = Overlap-save")
    elif _same(_v, "Overlap-save"):
        parts.append("频域中的滤波方法 = Overlap-save")
    elif _same(_v, "Overlap-add"):
        parts.append("频域中的滤波方法 = Overlap-add")
    else:
        parts.append("频域中的滤波方法 = " + _one(_v))
    # Numerator domain：选择量，按文档取值分支
    _v = _get(values, "Numerator domain")
    if _v is None:
        parts.append("Numerator domain = Time")
    elif _same(_v, "Time"):
        parts.append("Numerator domain = Time")
    elif _same(_v, "Frequency"):
        parts.append("Numerator domain = Frequency")
    else:
        parts.append("Numerator domain = " + _one(_v))
    # Specify coefficients from input port：开关量，if/else 分支
    _v = _get(values, "Specify coefficients from input port")
    if _v is None:
        parts.append("用于指定时域 FIR 滤波器系数的标志 = 关")
    elif _on(_v):
        parts.append("用于指定时域 FIR 滤波器系数的标志 = 开")
    else:
        parts.append("用于指定时域 FIR 滤波器系数的标志 = 关")
    # Filter coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter coefficients")
    if _v in (None, ''):
        parts.append("时域 = FIR 滤波器系数 fir1(100,0.3)")
    else:
        parts.append("时域 = " + _one(_v))
    # Specify frequency response from input port：开关量，if/else 分支
    _v = _get(values, "Specify frequency response from input port")
    if _v is None:
        parts.append("用于指定频域滤波器系数的标志 = 关")
    elif _on(_v):
        parts.append("用于指定频域滤波器系数的标志 = 开")
    else:
        parts.append("用于指定频域滤波器系数的标志 = 关")
    # Frequency response：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency response")
    if _v in (None, ''):
        parts.append("滤波器的频率响应 = fft(fir1(100,0.3),202)")
    else:
        parts.append("滤波器的频率响应 = " + _one(_v))
    # Number of propagation paths：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of propagation paths")
    if _v in (None, ''):
        parts.append("每个输入通道与输出通道对之间的传播路径数 = 1")
    else:
        parts.append("每个输入通道与输出通道对之间的传播路径数 = " + _one(_v))
    # Sum filtered output contributions from all input channels：选择量，按文档取值分支
    _v = _get(values, "Sum filtered output contributions from all input channels")
    if _v is None:
        parts.append("用于对所有输入通道的滤波输出贡献求和的选项 = true")
    elif _same(_v, "true"):
        parts.append("用于对所有输入通道的滤波输出贡献求和的选项 = true")
    elif _same(_v, "false"):
        parts.append("用于对所有输入通道的滤波输出贡献求和的选项 = false")
    else:
        parts.append("用于对所有输入通道的滤波输出贡献求和的选项 = " + _one(_v))
    # Partition numerator to reduce latency：开关量，if/else 分支
    _v = _get(values, "Partition numerator to reduce latency")
    if _v is None:
        parts.append("用于对分子进行分区以减少延迟的选项 = 关")
    elif _on(_v):
        parts.append("用于对分子进行分区以减少延迟的选项 = 开")
    else:
        parts.append("用于对分子进行分区以减少延迟的选项 = 关")
    # Numerator partition length：要填值或数据，取实例值或占位符
    _v = _get(values, "Numerator partition length")
    if _v in (None, ''):
        parts.append("分子的分区长度 = 32")
    else:
        parts.append("分子的分区长度 = " + _one(_v))
    # Time-domain numerator length：要填值或数据，取实例值或占位符
    _v = _get(values, "Time-domain numerator length")
    if _v in (None, ''):
        parts.append("时域分子长度 = 101")
    else:
        parts.append("时域分子长度 = " + _one(_v))
    # Inherit FFT length from numerator length：开关量，if/else 分支
    _v = _get(values, "Inherit FFT length from numerator length")
    if _v is None:
        parts.append("用于从分子长度继承 FFT 长度的标志 = 开")
    elif _on(_v):
        parts.append("用于从分子长度继承 FFT 长度的标志 = 开")
    else:
        parts.append("用于从分子长度继承 FFT 长度的标志 = 关")
    # FFT length：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT length")
    if _v in (None, ''):
        parts.append("FFT 长度 = 1024")
    else:
        parts.append("FFT 长度 = " + _one(_v))
    # Filter is real：选择量，按文档取值分支
    _v = _get(values, "Filter is real")
    if _v is None:
        parts.append("用于指定滤波器是否为实数的标志 = true")
    elif _same(_v, "true"):
        parts.append("用于指定滤波器是否为实数的标志 = true")
    elif _same(_v, "false"):
        parts.append("用于指定滤波器是否为实数的标志 = false")
    else:
        parts.append("用于指定滤波器是否为实数的标志 = " + _one(_v))
    # Output filter latency：选择量，按文档取值分支
    _v = _get(values, "Output filter latency")
    if _v is None:
        parts.append("用于输出滤波器延迟的标志 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("用于输出滤波器延迟的标志 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("用于输出滤波器延迟的标志 = 'on'")
    else:
        parts.append("用于输出滤波器延迟的标志 = " + _one(_v))
    # View Filter Response：按钮型，只有帮助说明
    parts.append("可视化频率响应")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真类型 = Code generation")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))

