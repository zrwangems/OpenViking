# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Circuit Envelope/Testbenches/S_Parameter_Testbench.md
"""块描述：S-parameter Testbench（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "S-parameter Testbench"
TITLE = "S-Parameter Testbench"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Testbenches/S_Parameter_Testbench.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "测量系统的 S 参数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 S-Parameter Testbench 模块测量一般 RF 系统的 S 参数数据。S 参数测试台依次向每个端口注入激励信号，并测量所有端口的响应，以获得 RF 系统的散射矩阵。虽然为了进行有意义的测量，激励应为小信号，但该测试台允许存在大的稳态外部信号。"

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Use Internal Configuration block", "Use Internal Configuration block", "使用测试台内部配置模块", "toggle", "on"),
    ("Input power amplitude (dBm)", "Input power amplitude (dBm)", "DUT 的输入功率", "value", "DUT -30"),
    ("Number of ports", "Number of ports", "测量端口数", "value", "2"),
    ("Measure all S-parameters", "Measure all S-parameters", "测量整个 S 参数矩阵", "toggle", "on"),
    ("Export measurement results to sNp", "Export measurement results to sNp", "将 S 参数数据保存到 Touchstone 文件 button", "action", None),
    ("S-Parameter elements", "S-Parameter elements", "要测量的 S 参数元素", "value", "[1 1]"),
    ("Workspace variable name", "Workspace variable name", "用于将测量数据存储到 MATLAB 工作区的变量名称", "value", "'SparamObjOut'"),
    ("Input frequency (Hz)", "Input frequency (Hz)", "DUT 的载波频率", "value", "DUT 2.1e9"),
    ("Baseband bandwidth (Hz)", "Baseband bandwidth (Hz)", "输入信号的基带带宽", "value", "10e6"),
    ("Reference Impedance (Ohm)", "Reference Impedance (Ohm)", "S 参数测量的阻抗", "value", "S-parameter measurement 50"),
    ("Show S-Parameter spectrum", "Show S-Parameter spectrum", "查看指定 S 参数在指定频率带宽上的测量值", "toggle", "off"),
    ("Ground and hide negative terminals", "Ground and hide negative terminals", "在内部接地并隐藏 RF 电路端子", "toggle", "on"),
    ("FFT Length", "FFT Length", "FFT 频点数", "value", "FFT bins 128"),
    ("Measurement Time", "Measurement Time", "总持续时间 12.8", "value", "μs"),
    ("Ratio of wait time to measurement time", "Ratio of wait time to measurement time", "顺序测量之间的间歇", "value", "0"),
    ("Ratio of Envelope to Baseband bandwidths", "Ratio of Envelope to Baseband bandwidths", "内部求解器包络带宽与测量带宽之比", "value", "8"),
    ("Adjust for steady state external signals", "Adjust for steady state external signals", "针对大稳态信号进行调整", "toggle", "off"),
    ("Output frequency (Hz)", "Output frequency (Hz)", "输出载波频率", "value", "2.1e9"),
    ("Approximate transient as small signal", "Approximate transient as small signal", "为瞬态小信号分析选择小频率子集", "toggle", "off"),
    ("Use all steady-state simulation frequencies for small signal analysis", "Use all steady-state simulation frequencies for small signal analysis", "使用为全谐波平衡非线性解自动选择的所有频率", "toggle", "on"),
    ("Small signal frequencies (Hz)", "Small signal frequencies (Hz)", "承载小信号瞬态的频点", "value", "2.1e9"),
    ("Populate Frequencies", "Populate Frequencies", "用于选择小信号瞬态频率的工具 button", "action", None),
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
    # Use Internal Configuration block：开关量，if/else 分支
    _v = _get(values, "Use Internal Configuration block")
    if _v is None:
        parts.append("使用测试台内部配置模块 = 开")
    elif _on(_v):
        parts.append("使用测试台内部配置模块 = 开")
    else:
        parts.append("使用测试台内部配置模块 = 关")
    # Input power amplitude (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input power amplitude (dBm)")
    if _v in (None, ''):
        parts.append("DUT 的输入功率 = -30")
    else:
        parts.append("DUT 的输入功率 = " + _one(_v))
    # Number of ports：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of ports")
    if _v in (None, ''):
        parts.append("测量端口数 = 2")
    else:
        parts.append("测量端口数 = " + _one(_v))
    # Measure all S-parameters：开关量，if/else 分支
    _v = _get(values, "Measure all S-parameters")
    if _v is None:
        parts.append("测量整个 S 参数矩阵 = 开")
    elif _on(_v):
        parts.append("测量整个 S 参数矩阵 = 开")
    else:
        parts.append("测量整个 S 参数矩阵 = 关")
    # Export measurement results to sNp：按钮型，只有帮助说明
    parts.append("将 S 参数数据保存到 Touchstone 文件")
    # S-Parameter elements：要填值或数据，取实例值或占位符
    _v = _get(values, "S-Parameter elements")
    if _v in (None, ''):
        parts.append("要测量的 S 参数元素 = [1 1]")
    else:
        parts.append("要测量的 S 参数元素 = " + _one(_v))
    # Workspace variable name：要填值或数据，取实例值或占位符
    _v = _get(values, "Workspace variable name")
    if _v in (None, ''):
        parts.append("用于将测量数据存储到 MATLAB 工作区的变量名称 = 'SparamObjOut'")
    else:
        parts.append("用于将测量数据存储到 MATLAB 工作区的变量名称 = " + _one(_v))
    # Input frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input frequency (Hz)")
    if _v in (None, ''):
        parts.append("DUT 的载波频率 = 2.1e9")
    else:
        parts.append("DUT 的载波频率 = " + _one(_v))
    # Baseband bandwidth (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Baseband bandwidth (Hz)")
    if _v in (None, ''):
        parts.append("输入信号的基带带宽 = 10e6")
    else:
        parts.append("输入信号的基带带宽 = " + _one(_v))
    # Reference Impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference Impedance (Ohm)")
    if _v in (None, ''):
        parts.append("S 参数测量的阻抗 = 50")
    else:
        parts.append("S 参数测量的阻抗 = " + _one(_v))
    # Show S-Parameter spectrum：开关量，if/else 分支
    _v = _get(values, "Show S-Parameter spectrum")
    if _v is None:
        parts.append("查看指定 S 参数在指定频率带宽上的测量值 = 关")
    elif _on(_v):
        parts.append("查看指定 S 参数在指定频率带宽上的测量值 = 开")
    else:
        parts.append("查看指定 S 参数在指定频率带宽上的测量值 = 关")
    # Ground and hide negative terminals：开关量，if/else 分支
    _v = _get(values, "Ground and hide negative terminals")
    if _v is None:
        parts.append("在内部接地并隐藏 RF 电路端子 = 开")
    elif _on(_v):
        parts.append("在内部接地并隐藏 RF 电路端子 = 开")
    else:
        parts.append("在内部接地并隐藏 RF 电路端子 = 关")
    # FFT Length：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT Length")
    if _v in (None, ''):
        parts.append("FFT 频点数 = 128")
    else:
        parts.append("FFT 频点数 = " + _one(_v))
    # Measurement Time：要填值或数据，取实例值或占位符
    _v = _get(values, "Measurement Time")
    if _v in (None, ''):
        parts.append("总持续时间 12.8 = μs")
    else:
        parts.append("总持续时间 12.8 = " + _one(_v))
    # Ratio of wait time to measurement time：要填值或数据，取实例值或占位符
    _v = _get(values, "Ratio of wait time to measurement time")
    if _v in (None, ''):
        parts.append("顺序测量之间的间歇 = 0")
    else:
        parts.append("顺序测量之间的间歇 = " + _one(_v))
    # Ratio of Envelope to Baseband bandwidths：要填值或数据，取实例值或占位符
    _v = _get(values, "Ratio of Envelope to Baseband bandwidths")
    if _v in (None, ''):
        parts.append("内部求解器包络带宽与测量带宽之比 = 8")
    else:
        parts.append("内部求解器包络带宽与测量带宽之比 = " + _one(_v))
    # Adjust for steady state external signals：开关量，if/else 分支
    _v = _get(values, "Adjust for steady state external signals")
    if _v is None:
        parts.append("针对大稳态信号进行调整 = 关")
    elif _on(_v):
        parts.append("针对大稳态信号进行调整 = 开")
    else:
        parts.append("针对大稳态信号进行调整 = 关")
    # Output frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output frequency (Hz)")
    if _v in (None, ''):
        parts.append("输出载波频率 = 2.1e9")
    else:
        parts.append("输出载波频率 = " + _one(_v))
    # Approximate transient as small signal：开关量，if/else 分支
    _v = _get(values, "Approximate transient as small signal")
    if _v is None:
        parts.append("为瞬态小信号分析选择小频率子集 = 关")
    elif _on(_v):
        parts.append("为瞬态小信号分析选择小频率子集 = 开")
    else:
        parts.append("为瞬态小信号分析选择小频率子集 = 关")
    # Use all steady-state simulation frequencies for small signal analysis：开关量，if/else 分支
    _v = _get(values, "Use all steady-state simulation frequencies for small signal analysis")
    if _v is None:
        parts.append("使用为全谐波平衡非线性解自动选择的所有频率 = 开")
    elif _on(_v):
        parts.append("使用为全谐波平衡非线性解自动选择的所有频率 = 开")
    else:
        parts.append("使用为全谐波平衡非线性解自动选择的所有频率 = 关")
    # Small signal frequencies (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Small signal frequencies (Hz)")
    if _v in (None, ''):
        parts.append("承载小信号瞬态的频点 = 2.1e9")
    else:
        parts.append("承载小信号瞬态的频点 = " + _one(_v))
    # Populate Frequencies：按钮型，只有帮助说明
    parts.append("用于选择小信号瞬态频率的工具")

