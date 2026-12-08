# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/DAC/Measurements & Testbenches/DAC_DC_Measurement.md
"""块描述：DACDCMeasurement（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DACDCMeasurement"
TITLE = "DAC DC Measurement"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/DAC/Measurements & Testbenches/DAC_DC_Measurement.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "测量 DAC 输出的 DC 性能指标"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "DAC DC Measurement 模块测量 DAC 的 DC 性能指标，例如偏移误差、增益误差、积分非线性 (INL) 和微分非线性 (DNL) 误差。您可以使用 DAC DC Measurement 模块验证 Mixed-Signal Blockset™ 中提供的 DAC 架构模型，也可以使用自行实现的 DAC。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("digital", "input", "来自 DAC 的数字输入信号 scalar"),
    ("analog", "input", "来自 DAC 的转换后模拟信号 scalar"),
    ("start", "input", "用于启动转换的外部时钟 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input polarity", "Input polarity", "DAC 输入信号的极性", "choice", "Bipolar"),
    ("Reference (V)", "Reference (V)", "参考电压", "value", "2"),
    ("Bias (V)", "Bias (V)", "添加到输出的偏置电压", "value", "0"),
    ("Settling time (s)", "Settling time (s)", "输出稳定所需的时间", "value", "3e-7"),
    ("Hold off time (s)", "Hold off time (s)", "测量分析前的延迟", "value", "1e-3"),
    ("Number of bits", "Number of bits", "输入字的位数", "value", "10"),
    ("Start conversion frequency (Hz)", "Start conversion frequency (Hz)", "内部启动转换时钟的频率", "value", "1e6"),
    ("Recommended simulation stop time (s)", "Recommended simulation stop time (s)", "仿真必须运行以获得有意义结果的最短时间", "value", "0.02148"),
    ("Endpoint", "Endpoint", "使用端点法测量 DNL、INL", "toggle", "on"),
    ("Best fit", "Best fit", "使用最佳拟合方法测量 DNL、INL", "toggle", "on"),
    ("Output result to base workspace", "Output result to base workspace", "将详细测试结果存储到基础工作区", "toggle", "off"),
    ("Workspace variable name", "Workspace variable name", "存储详细测试结果的变量名称", "choice", "dac_dc_out"),
    ("Plot", "Plot", "绘制测量结果 button", "action", None),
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
    # Input polarity：选择量，按文档取值分支
    _v = _get(values, "Input polarity")
    if _v is None:
        parts.append("DAC 输入信号的极性 = Bipolar")
    elif _same(_v, "Bipolar"):
        parts.append("DAC 输入信号的极性 = Bipolar")
    elif _same(_v, "Unipolar"):
        parts.append("DAC 输入信号的极性 = Unipolar")
    else:
        parts.append("DAC 输入信号的极性 = " + _one(_v))
    # Reference (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference (V)")
    if _v in (None, ''):
        parts.append("参考电压 = 2")
    else:
        parts.append("参考电压 = " + _one(_v))
    # Bias (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias (V)")
    if _v in (None, ''):
        parts.append("添加到输出的偏置电压 = 0")
    else:
        parts.append("添加到输出的偏置电压 = " + _one(_v))
    # Settling time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time (s)")
    if _v in (None, ''):
        parts.append("输出稳定所需的时间 = 3e-7")
    else:
        parts.append("输出稳定所需的时间 = " + _one(_v))
    # Hold off time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Hold off time (s)")
    if _v in (None, ''):
        parts.append("测量分析前的延迟 = 1e-3")
    else:
        parts.append("测量分析前的延迟 = " + _one(_v))
    # Number of bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bits")
    if _v in (None, ''):
        parts.append("输入字的位数 = 10")
    else:
        parts.append("输入字的位数 = " + _one(_v))
    # Start conversion frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Start conversion frequency (Hz)")
    if _v in (None, ''):
        parts.append("内部启动转换时钟的频率 = 1e6")
    else:
        parts.append("内部启动转换时钟的频率 = " + _one(_v))
    # Recommended simulation stop time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Recommended simulation stop time (s)")
    if _v in (None, ''):
        parts.append("仿真必须运行以获得有意义结果的最短时间 = 0.02148")
    else:
        parts.append("仿真必须运行以获得有意义结果的最短时间 = " + _one(_v))
    # Endpoint：开关量，if/else 分支
    _v = _get(values, "Endpoint")
    if _v is None:
        parts.append("使用端点法测量 DNL、INL = 开")
    elif _on(_v):
        parts.append("使用端点法测量 DNL、INL = 开")
    else:
        parts.append("使用端点法测量 DNL、INL = 关")
    # Best fit：开关量，if/else 分支
    _v = _get(values, "Best fit")
    if _v is None:
        parts.append("使用最佳拟合方法测量 DNL、INL = 开")
    elif _on(_v):
        parts.append("使用最佳拟合方法测量 DNL、INL = 开")
    else:
        parts.append("使用最佳拟合方法测量 DNL、INL = 关")
    # Output result to base workspace：开关量，if/else 分支
    _v = _get(values, "Output result to base workspace")
    if _v is None:
        parts.append("将详细测试结果存储到基础工作区 = 关")
    elif _on(_v):
        parts.append("将详细测试结果存储到基础工作区 = 开")
    else:
        parts.append("将详细测试结果存储到基础工作区 = 关")
    # Workspace variable name：选择量，按文档取值分支
    _v = _get(values, "Workspace variable name")
    if _v is None:
        parts.append("存储详细测试结果的变量名称 = dac_dc_out")
    elif _same(_v, "dac_dc_out"):
        parts.append("存储详细测试结果的变量名称 = dac_dc_out")
    elif _same(_v, "character string"):
        parts.append("存储详细测试结果的变量名称 = character string")
    else:
        parts.append("存储详细测试结果的变量名称 = " + _one(_v))
    # Plot：按钮型，只有帮助说明
    parts.append("绘制测量结果")

