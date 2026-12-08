# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/ADC/Building Blocks/Delta_Sigma_Modulator.md
"""块描述：Delta Sigma Modulator（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Delta Sigma Modulator"
TITLE = "Delta Sigma Modulator"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/ADC/Building Blocks/Delta_Sigma_Modulator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "基于 delta-sigma 调制器的 ADC"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Delta Sigma Modulator 模块使用四组不同的架构来对基于 delta-sigma 调制器的 ADC 进行建模。 带反馈的谐振器级联 (CRFB)、带反馈的积分器级联 (CIFB)、带前馈的谐振器级联 (CRFF)、带前馈的积分器级联 (CIFF)。 您可以对一阶至六阶的 DSM 进行建模。还可以使用该模块设计多级噪声整形 (MASH) 和 sturdy MASH (S-MASH) 等级联结构。您还可以对基于电路的噪声进行建模。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("input", "input", "模拟输入信号 scalar"),
    ("reset", "input", "复位 delta-sigma 调制器 scalar"),
    ("feedback", "input", "下一级的输出 scalar"),
    ("dsmOut", "output", "数字输出信号 scalar"),
    ("filterOut", "output", "环路滤波器的输出 scalar"),
    ("quantOut", "output", "量化器的输出 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Delta Sigma Modulator architecture", "Delta Sigma Modulator architecture", "delta-sigma 调制器的架构", "choice", "CIFB"),
    ("Delta Sigma Modulator order", "Delta Sigma Modulator order", "delta-sigma 调制器的阶数 2nd", "choice", "order"),
    ("System bandwidth (Hz)", "System bandwidth (Hz)", "delta-sigma 调制器系统的带宽", "value", "1000"),
    ("OSR", "OSR", "delta-sigma 调制器采样率与奈奎斯特速率之比", "value", "Nyquist rate 64"),
    ("Sampling frequency (Hz)", "Sampling frequency (Hz)", "delta-sigma 调制器的采样频率", "value", "128e3"),
    ("Quantizer levels", "Quantizer levels", "delta-sigma 调制器中量化器的级数", "value", "2"),
    ("Quantizer output", "Quantizer output", "量化器输出的范围", "value", "[-1,1]"),
    ("Enable dynamic range scaling", "Enable dynamic range scaling", "启用系数的动态范围缩放", "toggle", "off"),
    ("Use custom coefficient values", "Use custom coefficient values", "使用系数", "choice", "'a', 'g', 'b', and 'c' off"),
    ("Coefficient 'a'", "Coefficient 'a'", "来自/发往量化器的反馈/前馈系数", "value", "[0.1601 0.6515]"),
    ("Coefficient 'g'", "Coefficient 'g'", "谐振器系数", "value", "[0.0000]"),
    ("Coefficient 'b'", "Coefficient 'b'", "从调制器输入端到每个积分器的馈入系数", "value", "[0.1601 0.6515 1.0000]"),
    ("Coefficient 'c'", "Coefficient 'c'", "积分器级间系数", "value", "[1.0000 1.0000]"),
    ("Integrator opamp gain", "Integrator opamp gain", "运算放大器的开环增益", "value", "Inf"),
    ("Enable Noise Impairment", "Enable Noise Impairment", "在 delta-sigma 调制器 ADC 中启用噪声计算", "toggle", "off"),
    ("Thermal noise value", "Thermal noise value", "热噪声密度", "value", "200e-6"),
    ("Reference resistance (ohm)", "Reference resistance (ohm)", "用于功率计算的参考电阻", "value", "50"),
    ("1/f corner frequency (Hz)", "1/f corner frequency (Hz)", "闪烁噪声的拐角频率", "value", "1000"),
    ("NTF zeros opitimization flag", "NTF zeros opitimization flag", "优化", "choice", "NTF 2"),
    ("Modulator passband", "Modulator passband", "调制器通带类型", "choice", "Lowpass"),
    ("Center frequency", "Center frequency", "调制器中心频率", "value", "0"),
    ("Use custom value of H_inf", "Use custom value of H_inf", "使用 H_inf 自定义值的选项", "toggle", "off"),
    ("Maximum out-of-band H_inf", "Maximum out-of-band H_inf", "NTF 的最大带外增益", "value", "NTF 1.4"),
    ("Noise transfer function (NTF)", "Noise transfer function (NTF)", "绘制 NTF", "toggle", "on"),
    ("NTF pole-zero plot", "NTF pole-zero plot", "可视化 NTF 的极点和零点位置", "toggle", "off"),
    ("Signal transfer function (STF)", "Signal transfer function (STF)", "绘制", "choice", "STF"),
    ("Predict SNR", "Predict SNR", "预测二进制调制器的 SNR", "toggle", "off"),
    ("Append plots", "Append plots", "将绘图追加到当前图窗", "toggle", "off"),
    ("Generate analysis plots", "Generate analysis plots", "绘制选定的分析函数 button", "action", None),
    ("Export analysis data to workspace", "Export analysis data to workspace", "将分析数据导出到基础工作区", "toggle", "off"),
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
    # Delta Sigma Modulator architecture：选择量，按文档取值分支
    _v = _get(values, "Delta Sigma Modulator architecture")
    if _v is None:
        parts.append("delta-sigma 调制器的架构 = CIFB")
    elif _same(_v, "CIFB"):
        parts.append("delta-sigma 调制器的架构 = CIFB")
    elif _same(_v, "CRFB"):
        parts.append("delta-sigma 调制器的架构 = CRFB")
    elif _same(_v, "CIFF"):
        parts.append("delta-sigma 调制器的架构 = CIFF")
    elif _same(_v, "CRFF"):
        parts.append("delta-sigma 调制器的架构 = CRFF")
    else:
        parts.append("delta-sigma 调制器的架构 = " + _one(_v))
    # Delta Sigma Modulator order：选择量，按文档取值分支
    _v = _get(values, "Delta Sigma Modulator order")
    if _v is None:
        parts.append("delta-sigma 调制器的阶数 2nd = order")
    elif _same(_v, "order"):
        parts.append("delta-sigma 调制器的阶数 2nd = order")
    elif _same(_v, "1st order"):
        parts.append("delta-sigma 调制器的阶数 2nd = 1st order")
    elif _same(_v, "3rd order"):
        parts.append("delta-sigma 调制器的阶数 2nd = 3rd order")
    elif _same(_v, "4th order"):
        parts.append("delta-sigma 调制器的阶数 2nd = 4th order")
    elif _same(_v, "5th order"):
        parts.append("delta-sigma 调制器的阶数 2nd = 5th order")
    elif _same(_v, "6th order"):
        parts.append("delta-sigma 调制器的阶数 2nd = 6th order")
    else:
        parts.append("delta-sigma 调制器的阶数 2nd = " + _one(_v))
    # System bandwidth (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "System bandwidth (Hz)")
    if _v in (None, ''):
        parts.append("delta-sigma 调制器系统的带宽 = 1000")
    else:
        parts.append("delta-sigma 调制器系统的带宽 = " + _one(_v))
    # OSR：要填值或数据，取实例值或占位符
    _v = _get(values, "OSR")
    if _v in (None, ''):
        parts.append("delta-sigma 调制器采样率与奈奎斯特速率之比 = 64")
    else:
        parts.append("delta-sigma 调制器采样率与奈奎斯特速率之比 = " + _one(_v))
    # Sampling frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sampling frequency (Hz)")
    if _v in (None, ''):
        parts.append("delta-sigma 调制器的采样频率 = 128e3")
    else:
        parts.append("delta-sigma 调制器的采样频率 = " + _one(_v))
    # Quantizer levels：要填值或数据，取实例值或占位符
    _v = _get(values, "Quantizer levels")
    if _v in (None, ''):
        parts.append("delta-sigma 调制器中量化器的级数 = 2")
    else:
        parts.append("delta-sigma 调制器中量化器的级数 = " + _one(_v))
    # Quantizer output：要填值或数据，取实例值或占位符
    _v = _get(values, "Quantizer output")
    if _v in (None, ''):
        parts.append("量化器输出的范围 = [-1,1]")
    else:
        parts.append("量化器输出的范围 = " + _one(_v))
    # Enable dynamic range scaling：开关量，if/else 分支
    _v = _get(values, "Enable dynamic range scaling")
    if _v is None:
        parts.append("启用系数的动态范围缩放 = 关")
    elif _on(_v):
        parts.append("启用系数的动态范围缩放 = 开")
    else:
        parts.append("启用系数的动态范围缩放 = 关")
    # Use custom coefficient values：选择量，按文档取值分支
    _v = _get(values, "Use custom coefficient values")
    if _v is None:
        parts.append("使用系数 = 'a'、'g'、'b' 和 'c' 的自定义值的选项 off")
    elif _same(_v, "'a', 'g', 'b', and 'c' off"):
        parts.append("使用系数 = 'a'、'g'、'b' 和 'c' 的自定义值的选项 off")
    elif _same(_v, "on"):
        parts.append("使用系数 = on")
    else:
        parts.append("使用系数 = " + _one(_v))
    # Coefficient 'a'：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficient 'a'")
    if _v in (None, ''):
        parts.append("来自/发往量化器的反馈/前馈系数 = [0.1601 0.6515]")
    else:
        parts.append("来自/发往量化器的反馈/前馈系数 = " + _one(_v))
    # Coefficient 'g'：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficient 'g'")
    if _v in (None, ''):
        parts.append("谐振器系数 = [0.0000]")
    else:
        parts.append("谐振器系数 = " + _one(_v))
    # Coefficient 'b'：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficient 'b'")
    if _v in (None, ''):
        parts.append("从调制器输入端到每个积分器的馈入系数 = [0.1601 0.6515 1.0000]")
    else:
        parts.append("从调制器输入端到每个积分器的馈入系数 = " + _one(_v))
    # Coefficient 'c'：要填值或数据，取实例值或占位符
    _v = _get(values, "Coefficient 'c'")
    if _v in (None, ''):
        parts.append("积分器级间系数 = [1.0000 1.0000]")
    else:
        parts.append("积分器级间系数 = " + _one(_v))
    # Integrator opamp gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Integrator opamp gain")
    if _v in (None, ''):
        parts.append("运算放大器的开环增益 = Inf")
    else:
        parts.append("运算放大器的开环增益 = " + _one(_v))
    # Enable Noise Impairment：开关量，if/else 分支
    _v = _get(values, "Enable Noise Impairment")
    if _v is None:
        parts.append("在 delta-sigma 调制器 ADC 中启用噪声计算 = 关")
    elif _on(_v):
        parts.append("在 delta-sigma 调制器 ADC 中启用噪声计算 = 开")
    else:
        parts.append("在 delta-sigma 调制器 ADC 中启用噪声计算 = 关")
    # Thermal noise value：要填值或数据，取实例值或占位符
    _v = _get(values, "Thermal noise value")
    if _v in (None, ''):
        parts.append("热噪声密度 = 200e-6")
    else:
        parts.append("热噪声密度 = " + _one(_v))
    # Reference resistance (ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference resistance (ohm)")
    if _v in (None, ''):
        parts.append("用于功率计算的参考电阻 = 50")
    else:
        parts.append("用于功率计算的参考电阻 = " + _one(_v))
    # 1/f corner frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "1/f corner frequency (Hz)")
    if _v in (None, ''):
        parts.append("闪烁噪声的拐角频率 = 1000")
    else:
        parts.append("闪烁噪声的拐角频率 = " + _one(_v))
    # NTF zeros opitimization flag：选择量，按文档取值分支
    _v = _get(values, "NTF zeros opitimization flag")
    if _v is None:
        parts.append("优化 = NTF 中零点的方法 2")
    elif _same(_v, "NTF 2"):
        parts.append("优化 = NTF 中零点的方法 2")
    elif _same(_v, "0"):
        parts.append("优化 = 0")
    elif _same(_v, "1"):
        parts.append("优化 = 1")
    else:
        parts.append("优化 = " + _one(_v))
    # Modulator passband：选择量，按文档取值分支
    _v = _get(values, "Modulator passband")
    if _v is None:
        parts.append("调制器通带类型 = Lowpass")
    elif _same(_v, "Lowpass"):
        parts.append("调制器通带类型 = Lowpass")
    elif _same(_v, "Bandpass"):
        parts.append("调制器通带类型 = Bandpass")
    else:
        parts.append("调制器通带类型 = " + _one(_v))
    # Center frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Center frequency")
    if _v in (None, ''):
        parts.append("调制器中心频率 = 0")
    else:
        parts.append("调制器中心频率 = " + _one(_v))
    # Use custom value of H_inf：开关量，if/else 分支
    _v = _get(values, "Use custom value of H_inf")
    if _v is None:
        parts.append("使用 H_inf 自定义值的选项 = 关")
    elif _on(_v):
        parts.append("使用 H_inf 自定义值的选项 = 开")
    else:
        parts.append("使用 H_inf 自定义值的选项 = 关")
    # Maximum out-of-band H_inf：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum out-of-band H_inf")
    if _v in (None, ''):
        parts.append("NTF 的最大带外增益 = 1.4")
    else:
        parts.append("NTF 的最大带外增益 = " + _one(_v))
    # Noise transfer function (NTF)：开关量，if/else 分支
    _v = _get(values, "Noise transfer function (NTF)")
    if _v is None:
        parts.append("绘制 NTF = 开")
    elif _on(_v):
        parts.append("绘制 NTF = 开")
    else:
        parts.append("绘制 NTF = 关")
    # NTF pole-zero plot：开关量，if/else 分支
    _v = _get(values, "NTF pole-zero plot")
    if _v is None:
        parts.append("可视化 NTF 的极点和零点位置 = 关")
    elif _on(_v):
        parts.append("可视化 NTF 的极点和零点位置 = 开")
    else:
        parts.append("可视化 NTF 的极点和零点位置 = 关")
    # Signal transfer function (STF)：选择量，按文档取值分支
    _v = _get(values, "Signal transfer function (STF)")
    if _v is None:
        parts.append("绘制 = STF")
    elif _same(_v, "STF"):
        parts.append("绘制 = STF")
    else:
        parts.append("绘制 = " + _one(_v))
    # Predict SNR：开关量，if/else 分支
    _v = _get(values, "Predict SNR")
    if _v is None:
        parts.append("预测二进制调制器的 SNR = 关")
    elif _on(_v):
        parts.append("预测二进制调制器的 SNR = 开")
    else:
        parts.append("预测二进制调制器的 SNR = 关")
    # Append plots：开关量，if/else 分支
    _v = _get(values, "Append plots")
    if _v is None:
        parts.append("将绘图追加到当前图窗 = 关")
    elif _on(_v):
        parts.append("将绘图追加到当前图窗 = 开")
    else:
        parts.append("将绘图追加到当前图窗 = 关")
    # Generate analysis plots：按钮型，只有帮助说明
    parts.append("绘制选定的分析函数")
    # Export analysis data to workspace：开关量，if/else 分支
    _v = _get(values, "Export analysis data to workspace")
    if _v is None:
        parts.append("将分析数据导出到基础工作区 = 关")
    elif _on(_v):
        parts.append("将分析数据导出到基础工作区 = 开")
    else:
        parts.append("将分析数据导出到基础工作区 = 关")

