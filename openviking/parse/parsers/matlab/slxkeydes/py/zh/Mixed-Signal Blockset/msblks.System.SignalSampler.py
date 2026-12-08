# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/Utilities/Signal_Sampler.md
"""块描述：msblks.System.SignalSampler（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "msblks.System.SignalSampler"
TITLE = "Signal Sampler"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/Utilities/Signal_Sampler.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在输入时钟的边沿对输入信号采样"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Signal Sampler 模块估计输入固定步长离散采样信号在特定时间的值，该时间通常位于两个采样时间之间。模块使用精确的时间输入值以及对信号进行线性插值来获得此估计值。 Signal Sampler 模块将从上一次采样到时钟跳变发生的确切时间的时间间隔计算为相对于采样间隔的模余数。模块使用线性插值计算新的输出采样值。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("signal", "input", "固定步长离散输入信号 scalar"),
    ("clock", "input", "饱和但已采样的时钟波形 scalar"),
    ("clock_time", "input", "时钟跳变的精确时间 scalar"),
    ("DecisionThreshold", "input", "锁存输出切换极性的电压 scalar"),
    ("sample", "output", "时钟边沿处的采样输出值 scalar | -1 | -1"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Clock edge", "Clock edge", "确定何时对输入信号采样", "choice", "Rising"),
    ("Output mode", "Output mode", "确定输出采样模式", "choice", "Continuous"),
    ("Simulate using", "Simulate using", "选择仿真模式", "choice", "Code generation"),
    ("DecisionThresholdPort", "DecisionThresholdPort", "开启判决阈值端口", "toggle", "on"),
    ("Latch decision threshold", "Latch decision threshold", "锁存输出切换极性的电压", "value", "0"),
    ("Latch sensitivity", "Latch sensitivity", "为使锁存输出切换到正确极性所需的高于或低于判决阈值的电压", "value", "0"),
    ("Symbol time (s)", "Symbol time (s)", "单个符号持续时间", "value", "100e-12"),
    ("Sample interval (s)", "Sample interval (s)", "波形的均匀时间步长", "value", "6.25e-12"),
    ("Modulation (2:NRZ, 3:PAM3, 4:PAM4)", "Modulation (2:NRZ, 3:PAM3, 4:PAM4)", "调制方案", "choice", "2"),
    ("Input waveform type", "Input waveform type", "输入波形类型", "choice", "Sample"),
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
    # Clock edge：选择量，按文档取值分支
    _v = _get(values, "Clock edge")
    if _v is None:
        parts.append("确定何时对输入信号采样 = Rising")
    elif _same(_v, "Rising"):
        parts.append("确定何时对输入信号采样 = Rising")
    elif _same(_v, "Falling"):
        parts.append("确定何时对输入信号采样 = Falling")
    else:
        parts.append("确定何时对输入信号采样 = " + _one(_v))
    # Output mode：选择量，按文档取值分支
    _v = _get(values, "Output mode")
    if _v is None:
        parts.append("确定输出采样模式 = Continuous")
    elif _same(_v, "Continuous"):
        parts.append("确定输出采样模式 = Continuous")
    elif _same(_v, "Latched"):
        parts.append("确定输出采样模式 = Latched")
    else:
        parts.append("确定输出采样模式 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("选择仿真模式 = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("选择仿真模式 = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("选择仿真模式 = Interpreted execution")
    else:
        parts.append("选择仿真模式 = " + _one(_v))
    # DecisionThresholdPort：开关量，if/else 分支
    _v = _get(values, "DecisionThresholdPort")
    if _v is None:
        parts.append("开启判决阈值端口 = 开")
    elif _on(_v):
        parts.append("开启判决阈值端口 = 开")
    else:
        parts.append("开启判决阈值端口 = 关")
    # Latch decision threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Latch decision threshold")
    if _v in (None, ''):
        parts.append("锁存输出切换极性的电压 = 0")
    else:
        parts.append("锁存输出切换极性的电压 = " + _one(_v))
    # Latch sensitivity：要填值或数据，取实例值或占位符
    _v = _get(values, "Latch sensitivity")
    if _v in (None, ''):
        parts.append("为使锁存输出切换到正确极性所需的高于或低于判决阈值的电压 = 0")
    else:
        parts.append("为使锁存输出切换到正确极性所需的高于或低于判决阈值的电压 = " + _one(_v))
    # Symbol time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol time (s)")
    if _v in (None, ''):
        parts.append("单个符号持续时间 = 100e-12")
    else:
        parts.append("单个符号持续时间 = " + _one(_v))
    # Sample interval (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample interval (s)")
    if _v in (None, ''):
        parts.append("波形的均匀时间步长 = 6.25e-12")
    else:
        parts.append("波形的均匀时间步长 = " + _one(_v))
    # Modulation (2:NRZ, 3:PAM3, 4:PAM4)：选择量，按文档取值分支
    _v = _get(values, "Modulation (2:NRZ, 3:PAM3, 4:PAM4)")
    if _v is None:
        parts.append("调制方案 = 2")
    elif _same(_v, "2"):
        parts.append("调制方案 = 2")
    elif _same(_v, "3"):
        parts.append("调制方案 = 3")
    elif _same(_v, "4"):
        parts.append("调制方案 = 4")
    else:
        parts.append("调制方案 = " + _one(_v))
    # Input waveform type：选择量，按文档取值分支
    _v = _get(values, "Input waveform type")
    if _v is None:
        parts.append("输入波形类型 = Sample")
    elif _same(_v, "Sample"):
        parts.append("输入波形类型 = Sample")
    elif _same(_v, "Impulse"):
        parts.append("输入波形类型 = Impulse")
    else:
        parts.append("输入波形类型 = " + _one(_v))

