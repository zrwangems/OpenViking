# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Filtering/Filter Sources/Bandpass_IIR_Filter_Design.md
"""块描述：dsp.simulink.BandpassIIRFilterDesign（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.BandpassIIRFilterDesign"
TITLE = "Bandpass IIR Filter Design"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Filter Sources/Bandpass_IIR_Filter_Design.md",
    "DSP System Toolbox/Filtering/Filter Designs/Bandpass_IIR_Filter_Design.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "设计具有可调滤波器规格的带通 IIR 滤波器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Bandpass IIR Filter Design 模块，通过 Butterworth、Chebyshev Type I 和 Chebyshev Type II 设计方法来设计带通 IIR 滤波器。在仿真期间，您可以调节滤波器设计规格，例如滤波器阶数、3 dB 截止频率、通带波纹和阻带衰减。当这些参数的值发生变化时，模块会重新设计滤波器，并以二阶节 (SOS) 形式 (自 R2023b 起) 或四阶节 (FOS) 形式输出分子和分母系数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("N", "input", "滤波器阶数 even positive integer"),
    ("Fc1", "input", "第一个 3 dB 截止频率 nonnegative scalar ≤ Fc2"),
    ("Fc2", "input", "第二个 3 dB 截止频率 Fc1 ≤ positive scalar ≤ 1"),
    ("Ap", "input", "通带波纹，单位为 dB nonnegative scalar"),
    ("Ast", "input", "阻带衰减 (dB) nonnegative scalar"),
    ("Num", "output", "分子系数 P -by-3 matrix | P -by-5 matrix"),
    ("Den", "output", "分母系数 P -by-5 matrix"),
    ("g", "output", "每个二阶节的缩放值 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Smooth tuned filter parameters", "Smooth tuned filter parameters", "平滑可调滤波器参数", "toggle", "off"),
    ("Smoothing factor", "Smoothing factor", "平滑因子", "value", "0.6"),
    ("Design method", "Design method", "滤波器设计方法", "choice", "Butterworth"),
    ("Specify filter order from input port", "Specify filter order from input port", "用于从输入端口指定滤波器阶数的标志", "toggle", "off"),
    ("Filter order (must be even)", "Filter order (must be even)", "滤波器阶数", "value", "6"),
    ("Filter maximum order (must be even)", "Filter maximum order (must be even)", "滤波器最大阶数", "value", "10"),
    ("Design has scale values", "Design has scale values", "指定滤波器是否对每个节使用缩放值", "toggle", "off"),
    ("Specify first 3-dB cutoff frequency from input port", "Specify first 3-dB cutoff frequency from input port", "用于指定第一个 3-dB 截止频率来自输入端口的标志", "toggle", "off"),
    ("First 3-dB cutoff frequency", "First 3-dB cutoff frequency", "第一个 3 dB 截止频率", "value", "0.25"),
    ("Specify second 3-dB cutoff frequency from input port", "Specify second 3-dB cutoff frequency from input port", "用于指定第二个 3-dB 截止频率来自输入端口的标志", "toggle", "off"),
    ("Second 3-dB cutoff frequency", "Second 3-dB cutoff frequency", "第二个 3 dB 截止频率", "value", "0.75"),
    ("Specify the passband ripple from input port", "Specify the passband ripple from input port", "用于指定通带波纹来自输入端口的标志", "toggle", "off"),
    ("Passband ripple (dB)", "Passband ripple (dB)", "通带波纹，单位为 dB", "value", "1"),
    ("Specify the stopband attenuation from input port", "Specify the stopband attenuation from input port", "用于指定阻带衰减来自输入端口的标志", "toggle", "off"),
    ("Stopband attenuation (dB)", "Stopband attenuation (dB)", "阻带衰减", "value", "60"),
    ("Sample time", "Sample time", "采样时间，单位为秒", "value", "-1"),
    ("Filter cascade sections form", "Filter cascade sections form", "滤波器级联节的形式", "choice", "Fourth-order sections"),
    ("Output data type", "Output data type", "滤波器系数的数据类型", "choice", "double"),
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
    # Smooth tuned filter parameters：开关量，if/else 分支
    _v = _get(values, "Smooth tuned filter parameters")
    if _v is None:
        parts.append("平滑可调滤波器参数 = 关")
    elif _on(_v):
        parts.append("平滑可调滤波器参数 = 开")
    else:
        parts.append("平滑可调滤波器参数 = 关")
    # Smoothing factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Smoothing factor")
    if _v in (None, ''):
        parts.append("平滑因子 = 0.6")
    else:
        parts.append("平滑因子 = " + _one(_v))
    # Design method：选择量，按文档取值分支
    _v = _get(values, "Design method")
    if _v is None:
        parts.append("滤波器设计方法 = Butterworth")
    elif _same(_v, "Butterworth"):
        parts.append("滤波器设计方法 = Butterworth")
    elif _same(_v, "Chebyshev Type I"):
        parts.append("滤波器设计方法 = Chebyshev Type I")
    elif _same(_v, "Chebyshev Type II"):
        parts.append("滤波器设计方法 = Chebyshev Type II")
    else:
        parts.append("滤波器设计方法 = " + _one(_v))
    # Specify filter order from input port：开关量，if/else 分支
    _v = _get(values, "Specify filter order from input port")
    if _v is None:
        parts.append("用于从输入端口指定滤波器阶数的标志 = 关")
    elif _on(_v):
        parts.append("用于从输入端口指定滤波器阶数的标志 = 开")
    else:
        parts.append("用于从输入端口指定滤波器阶数的标志 = 关")
    # Filter order (must be even)：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter order (must be even)")
    if _v in (None, ''):
        parts.append("滤波器阶数 = 6")
    else:
        parts.append("滤波器阶数 = " + _one(_v))
    # Filter maximum order (must be even)：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter maximum order (must be even)")
    if _v in (None, ''):
        parts.append("滤波器最大阶数 = 10")
    else:
        parts.append("滤波器最大阶数 = " + _one(_v))
    # Design has scale values：开关量，if/else 分支
    _v = _get(values, "Design has scale values")
    if _v is None:
        parts.append("指定滤波器是否对每个节使用缩放值 = 关")
    elif _on(_v):
        parts.append("指定滤波器是否对每个节使用缩放值 = 开")
    else:
        parts.append("指定滤波器是否对每个节使用缩放值 = 关")
    # Specify first 3-dB cutoff frequency from input port：开关量，if/else 分支
    _v = _get(values, "Specify first 3-dB cutoff frequency from input port")
    if _v is None:
        parts.append("用于指定第一个 3-dB 截止频率来自输入端口的标志 = 关")
    elif _on(_v):
        parts.append("用于指定第一个 3-dB 截止频率来自输入端口的标志 = 开")
    else:
        parts.append("用于指定第一个 3-dB 截止频率来自输入端口的标志 = 关")
    # First 3-dB cutoff frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "First 3-dB cutoff frequency")
    if _v in (None, ''):
        parts.append("第一个 3 dB 截止频率 = 0.25")
    else:
        parts.append("第一个 3 dB 截止频率 = " + _one(_v))
    # Specify second 3-dB cutoff frequency from input port：开关量，if/else 分支
    _v = _get(values, "Specify second 3-dB cutoff frequency from input port")
    if _v is None:
        parts.append("用于指定第二个 3-dB 截止频率来自输入端口的标志 = 关")
    elif _on(_v):
        parts.append("用于指定第二个 3-dB 截止频率来自输入端口的标志 = 开")
    else:
        parts.append("用于指定第二个 3-dB 截止频率来自输入端口的标志 = 关")
    # Second 3-dB cutoff frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Second 3-dB cutoff frequency")
    if _v in (None, ''):
        parts.append("第二个 3 dB 截止频率 = 0.75")
    else:
        parts.append("第二个 3 dB 截止频率 = " + _one(_v))
    # Specify the passband ripple from input port：开关量，if/else 分支
    _v = _get(values, "Specify the passband ripple from input port")
    if _v is None:
        parts.append("用于指定通带波纹来自输入端口的标志 = 关")
    elif _on(_v):
        parts.append("用于指定通带波纹来自输入端口的标志 = 开")
    else:
        parts.append("用于指定通带波纹来自输入端口的标志 = 关")
    # Passband ripple (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Passband ripple (dB)")
    if _v in (None, ''):
        parts.append("通带波纹，单位为 dB = 1")
    else:
        parts.append("通带波纹，单位为 dB = " + _one(_v))
    # Specify the stopband attenuation from input port：开关量，if/else 分支
    _v = _get(values, "Specify the stopband attenuation from input port")
    if _v is None:
        parts.append("用于指定阻带衰减来自输入端口的标志 = 关")
    elif _on(_v):
        parts.append("用于指定阻带衰减来自输入端口的标志 = 开")
    else:
        parts.append("用于指定阻带衰减来自输入端口的标志 = 关")
    # Stopband attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband attenuation (dB)")
    if _v in (None, ''):
        parts.append("阻带衰减 = (dB) 60")
    else:
        parts.append("阻带衰减 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("采样时间，单位为秒 = -1")
    else:
        parts.append("采样时间，单位为秒 = " + _one(_v))
    # Filter cascade sections form：选择量，按文档取值分支
    _v = _get(values, "Filter cascade sections form")
    if _v is None:
        parts.append("滤波器级联节的形式 = Fourth-order sections")
    elif _same(_v, "Fourth-order sections"):
        parts.append("滤波器级联节的形式 = Fourth-order sections")
    elif _same(_v, "Second-order sections"):
        parts.append("滤波器级联节的形式 = Second-order sections")
    else:
        parts.append("滤波器级联节的形式 = " + _one(_v))
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("滤波器系数的数据类型 = double")
    elif _same(_v, "double"):
        parts.append("滤波器系数的数据类型 = double")
    elif _same(_v, "single"):
        parts.append("滤波器系数的数据类型 = single")
    else:
        parts.append("滤波器系数的数据类型 = " + _one(_v))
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

