# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Filtering/Multirate Filters/IIR_Halfband_Decimator.md
"""块描述：dsp.simulink.IIRHalfbandDecimator（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "dsp.simulink.IIRHalfbandDecimator"
TITLE = "IIR Halfband Decimator"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Filtering/Multirate Filters/IIR_Halfband_Decimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用多相 IIR 半带滤波器对信号进行抽取"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "IIR Halfband Decimator 模块对输入信号执行因子为 2 的多相抽取。要设计半带滤波器，您可以指定模块使用椭圆设计或准线性相位设计。模块使用这些设计方法计算滤波器系数。为对输入进行滤波，模块使用多相结构。多相结构中的全通滤波器采用最小乘法器形式。 椭圆设计会引入非线性相位，并且与准线性设计相比，使用更少的系数创建滤波器。准线性相位设计以增加系数为代价克服相位非线性。 或者，您可以不通过设计方法设计半带滤波器，而是直接指定滤波器系数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "输入信号 column vector | matrix"),
    ("coeffs1", "input", "分支 1 全通多项式系数 N -by- 1 vector | N -by- 2 matrix"),
    ("coeffs2", "input", "分支 2 全通多项式系数 N -by- 1 vector | N -by- 2 matrix"),
    ("LP", "output", "抽取器输出的低通子带 column vector | matrix"),
    ("HP", "output", "抽取器输出的高通子带 column vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Filter specification", "Filter specification", "滤波器设计参数", "choice", "Transition width and stopband attenuation"),
    ("Transition width (Hz)", "Transition width (Hz)", "以", "value", "Hz 4.1e3"),
    ("Filter order", "Filter order", "IIR 半带滤波器的阶数", "value", "IIR halfband filter 9"),
    ("Stopband attenuation (dB)", "Stopband attenuation (dB)", "阻带中所需的最小衰减", "value", "80"),
    ("Design method", "Design method", "设计方法", "choice", "Elliptic"),
    ("Internal allpass structure", "Internal allpass structure", "内部全通滤波器实现结构", "choice", "Minimum multiplier"),
    ("Make the first branch a pure delay", "Make the first branch a pure delay", "使第一分支为纯延迟", "toggle", "off"),
    ("Delay length in samples for branch 1", "Delay length in samples for branch 1", "延迟长度", "value", "1"),
    ("Specify coefficients from input port", "Specify coefficients from input port", "从输入端口指定系数", "toggle", "off"),
    ("Branch 1 allpass polynomial coefficients", "Branch 1 allpass polynomial coefficients", "第一分支的全通多项式滤波器系数", "choice", "[0.1284563; 0.7906755]"),
    ("Branch 2 allpass polynomial coefficients", "Branch 2 allpass polynomial coefficients", "第二分支的全通多项式滤波器系数", "choice", "[0.4295667]"),
    ("Branch 1 Wave Digital coefficients", "Branch 1 Wave Digital coefficients", "第一分支的波数字滤波器形式全通滤波器系数", "choice", "[0.1284563; 0.7906755]"),
    ("Branch 2 Wave Digital coefficients", "Branch 2 Wave Digital coefficients", "第二分支的波数字滤波器形式全通滤波器系数", "choice", "[0.4295667]"),
    ("Last section of branch 2 is first order", "Last section of branch 2 is first order", "分支 2 的最后一节为一阶", "toggle", "off"),
    ("Output highpass subband", "Output highpass subband", "输出高通子带", "toggle", "off"),
    ("Sample rate mode", "Sample rate mode", "用于指定输入采样率的模式 Use normalized frequency", "choice", "(0 to 1)"),
    ("Input sample rate (Hz)", "Input sample rate (Hz)", "输入信号的采样率", "value", "44100"),
    ("Allow arbitrary frame length for fixed-size input signals", "Allow arbitrary frame length for fixed-size input signals", "允许固定大小输入信号的任意帧长度", "toggle", "off"),
    ("View Filter Response", "View Filter Response", "查看滤波器响应 button", "action", None),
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
    # Filter specification：选择量，按文档取值分支
    _v = _get(values, "Filter specification")
    if _v is None:
        parts.append("滤波器设计参数 = Transition width and stopband attenuation")
    elif _same(_v, "Transition width and stopband attenuation"):
        parts.append("滤波器设计参数 = Transition width and stopband attenuation")
    elif _same(_v, "Filter order and transition width"):
        parts.append("滤波器设计参数 = Filter order and transition width")
    elif _same(_v, "Filter order and stopband attenuation"):
        parts.append("滤波器设计参数 = Filter order and stopband attenuation")
    elif _same(_v, "Coefficients"):
        parts.append("滤波器设计参数 = Coefficients")
    else:
        parts.append("滤波器设计参数 = " + _one(_v))
    # Transition width (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Transition width (Hz)")
    if _v in (None, ''):
        parts.append("以 = Hz 为单位的过渡带宽度 4.1e3")
    else:
        parts.append("以 = " + _one(_v))
    # Filter order：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter order")
    if _v in (None, ''):
        parts.append("IIR 半带滤波器的阶数 = 9")
    else:
        parts.append("IIR 半带滤波器的阶数 = " + _one(_v))
    # Stopband attenuation (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Stopband attenuation (dB)")
    if _v in (None, ''):
        parts.append("阻带中所需的最小衰减 = 80")
    else:
        parts.append("阻带中所需的最小衰减 = " + _one(_v))
    # Design method：选择量，按文档取值分支
    _v = _get(values, "Design method")
    if _v is None:
        parts.append("设计方法 = Elliptic")
    elif _same(_v, "Elliptic"):
        parts.append("设计方法 = Elliptic")
    elif _same(_v, "Quasi-linear phase"):
        parts.append("设计方法 = Quasi-linear phase")
    else:
        parts.append("设计方法 = " + _one(_v))
    # Internal allpass structure：选择量，按文档取值分支
    _v = _get(values, "Internal allpass structure")
    if _v is None:
        parts.append("内部全通滤波器实现结构 = Minimum multiplier")
    elif _same(_v, "Minimum multiplier"):
        parts.append("内部全通滤波器实现结构 = Minimum multiplier")
    elif _same(_v, "Wave Digital Filter"):
        parts.append("内部全通滤波器实现结构 = Wave Digital Filter")
    else:
        parts.append("内部全通滤波器实现结构 = " + _one(_v))
    # Make the first branch a pure delay：开关量，if/else 分支
    _v = _get(values, "Make the first branch a pure delay")
    if _v is None:
        parts.append("使第一分支为纯延迟 = 关")
    elif _on(_v):
        parts.append("使第一分支为纯延迟 = 开")
    else:
        parts.append("使第一分支为纯延迟 = 关")
    # Delay length in samples for branch 1：要填值或数据，取实例值或占位符
    _v = _get(values, "Delay length in samples for branch 1")
    if _v in (None, ''):
        parts.append("延迟长度 = 1")
    else:
        parts.append("延迟长度 = " + _one(_v))
    # Specify coefficients from input port：开关量，if/else 分支
    _v = _get(values, "Specify coefficients from input port")
    if _v is None:
        parts.append("从输入端口指定系数 = 关")
    elif _on(_v):
        parts.append("从输入端口指定系数 = 开")
    else:
        parts.append("从输入端口指定系数 = 关")
    # Branch 1 allpass polynomial coefficients：选择量，按文档取值分支
    _v = _get(values, "Branch 1 allpass polynomial coefficients")
    if _v is None:
        parts.append("第一分支的全通多项式滤波器系数 = [0.1284563; 0.7906755]")
    elif _same(_v, "[0.1284563; 0.7906755]"):
        parts.append("第一分支的全通多项式滤波器系数 = [0.1284563; 0.7906755]")
    elif _same(_v, "N -by- 1"):
        parts.append("第一分支的全通多项式滤波器系数 = N -by- 1")
    elif _same(_v, "N -by- 2"):
        parts.append("第一分支的全通多项式滤波器系数 = N -by- 2")
    else:
        parts.append("第一分支的全通多项式滤波器系数 = " + _one(_v))
    # Branch 2 allpass polynomial coefficients：选择量，按文档取值分支
    _v = _get(values, "Branch 2 allpass polynomial coefficients")
    if _v is None:
        parts.append("第二分支的全通多项式滤波器系数 = [0.4295667]")
    elif _same(_v, "[0.4295667]"):
        parts.append("第二分支的全通多项式滤波器系数 = [0.4295667]")
    elif _same(_v, "N -by- 1"):
        parts.append("第二分支的全通多项式滤波器系数 = N -by- 1")
    elif _same(_v, "N -by- 2"):
        parts.append("第二分支的全通多项式滤波器系数 = N -by- 2")
    else:
        parts.append("第二分支的全通多项式滤波器系数 = " + _one(_v))
    # Branch 1 Wave Digital coefficients：选择量，按文档取值分支
    _v = _get(values, "Branch 1 Wave Digital coefficients")
    if _v is None:
        parts.append("第一分支的波数字滤波器形式全通滤波器系数 = [0.1284563; 0.7906755]")
    elif _same(_v, "[0.1284563; 0.7906755]"):
        parts.append("第一分支的波数字滤波器形式全通滤波器系数 = [0.1284563; 0.7906755]")
    elif _same(_v, "N -by- 1"):
        parts.append("第一分支的波数字滤波器形式全通滤波器系数 = N -by- 1")
    elif _same(_v, "N -by- 2"):
        parts.append("第一分支的波数字滤波器形式全通滤波器系数 = N -by- 2")
    else:
        parts.append("第一分支的波数字滤波器形式全通滤波器系数 = " + _one(_v))
    # Branch 2 Wave Digital coefficients：选择量，按文档取值分支
    _v = _get(values, "Branch 2 Wave Digital coefficients")
    if _v is None:
        parts.append("第二分支的波数字滤波器形式全通滤波器系数 = [0.4295667]")
    elif _same(_v, "[0.4295667]"):
        parts.append("第二分支的波数字滤波器形式全通滤波器系数 = [0.4295667]")
    elif _same(_v, "N -by- 1"):
        parts.append("第二分支的波数字滤波器形式全通滤波器系数 = N -by- 1")
    elif _same(_v, "N -by- 2"):
        parts.append("第二分支的波数字滤波器形式全通滤波器系数 = N -by- 2")
    else:
        parts.append("第二分支的波数字滤波器形式全通滤波器系数 = " + _one(_v))
    # Last section of branch 2 is first order：开关量，if/else 分支
    _v = _get(values, "Last section of branch 2 is first order")
    if _v is None:
        parts.append("分支 2 的最后一节为一阶 = 关")
    elif _on(_v):
        parts.append("分支 2 的最后一节为一阶 = 开")
    else:
        parts.append("分支 2 的最后一节为一阶 = 关")
    # Output highpass subband：开关量，if/else 分支
    _v = _get(values, "Output highpass subband")
    if _v is None:
        parts.append("输出高通子带 = 关")
    elif _on(_v):
        parts.append("输出高通子带 = 开")
    else:
        parts.append("输出高通子带 = 关")
    # Sample rate mode：选择量，按文档取值分支
    _v = _get(values, "Sample rate mode")
    if _v is None:
        parts.append("用于指定输入采样率的模式 Use normalized frequency = (0 to 1)")
    elif _same(_v, "(0 to 1)"):
        parts.append("用于指定输入采样率的模式 Use normalized frequency = (0 to 1)")
    elif _same(_v, "Specify on dialog"):
        parts.append("用于指定输入采样率的模式 Use normalized frequency = Specify on dialog")
    elif _same(_v, "Inherit from input port"):
        parts.append("用于指定输入采样率的模式 Use normalized frequency = Inherit from input port")
    else:
        parts.append("用于指定输入采样率的模式 Use normalized frequency = " + _one(_v))
    # Input sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input sample rate (Hz)")
    if _v in (None, ''):
        parts.append("输入信号的采样率 = 44100")
    else:
        parts.append("输入信号的采样率 = " + _one(_v))
    # Allow arbitrary frame length for fixed-size input signals：开关量，if/else 分支
    _v = _get(values, "Allow arbitrary frame length for fixed-size input signals")
    if _v is None:
        parts.append("允许固定大小输入信号的任意帧长度 = 关")
    elif _on(_v):
        parts.append("允许固定大小输入信号的任意帧长度 = 开")
    else:
        parts.append("允许固定大小输入信号的任意帧长度 = 关")
    # View Filter Response：按钮型，只有帮助说明
    parts.append("查看滤波器响应")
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

