# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/DAC/Architectures/Segmented_DAC.md
"""块描述：Segmented DAC（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Segmented DAC"
TITLE = "Segmented DAC"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/DAC/Architectures/Segmented_DAC.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用较小 DAC 的排列将大数字输入转换为模拟信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Segmented DAC 模块通过将大数字信号拆分到多个较小 DAC 上，将其转换为模拟输出。 Segmented DAC 模块最多支持五个二进制加权分段 DAC。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("digital", "input", "数字输入信号 integer"),
    ("start", "input", "用于启动转换的外部时钟 scalar"),
    ("analog", "output", "转换后的模拟输出信号 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input polarity", "Input polarity", "定义 DAC 输入数据极性", "choice", "Unipolar"),
    ("Use external start clock", "Use external start clock", "连接到外部启动转换时钟", "toggle", "on"),
    ("Conversion start frequency (Hz)", "Conversion start frequency (Hz)", "内部启动转换时钟的频率", "value", "1e6"),
    ("Reference (V)", "Reference (V)", "DAC 输出参考幅度", "value", "0.5"),
    ("Bias (V)", "Bias (V)", "代码零的模拟输出与模拟零之间的差", "value", "0"),
    ("Settling time (s)", "Settling time (s)", "输出稳定所需的时间", "value", "2e-7"),
    ("Settling time tolerance (LSB)", "Settling time tolerance (LSB)", "计算稳定时间的容差", "value", "0.5"),
    ("Bit width", "Bit width", "DAC 段的物理输入位数 integer scalar greater than or equal to 2", "value", None),
    ("Bits", "Bits", "每个段的位范围 vector", "value", None),
    ("Topology", "Topology", "基础 DAC 段的拓扑 Binary Weighted", "value", None),
    ("Offset error", "Offset error", "偏移量化步长", "value", "0"),
    ("Offset error unit", "Offset error unit", "Offset error 的单位", "choice", "LSB"),
    ("Gain error", "Gain error", "DAC 传输曲线斜率的误差", "value", "DAC transfer curve 0"),
    ("Gain error unit", "Gain error unit", "增益误差的单位", "choice", "LSB"),
    ("Move selected segment up", "Move selected segment up", "将所选段上移一行 button", "action", None),
    ("Move selected segment down", "Move selected segment down", "将所选段下移一行 button", "action", None),
    ("New Segment", "New Segment", "添加新 DAC 段 button", "action", None),
    ("Duplicate Selected", "Duplicate Selected", "复制所选段 button", "action", None),
    ("Delete Selected", "Delete Selected", "删除所选段 button", "action", None),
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
        parts.append("定义 DAC 输入数据极性 = Unipolar")
    elif _same(_v, "Unipolar"):
        parts.append("定义 DAC 输入数据极性 = Unipolar")
    elif _same(_v, "Bipolar"):
        parts.append("定义 DAC 输入数据极性 = Bipolar")
    else:
        parts.append("定义 DAC 输入数据极性 = " + _one(_v))
    # Use external start clock：开关量，if/else 分支
    _v = _get(values, "Use external start clock")
    if _v is None:
        parts.append("连接到外部启动转换时钟 = 开")
    elif _on(_v):
        parts.append("连接到外部启动转换时钟 = 开")
    else:
        parts.append("连接到外部启动转换时钟 = 关")
    # Conversion start frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Conversion start frequency (Hz)")
    if _v in (None, ''):
        parts.append("内部启动转换时钟的频率 = 1e6")
    else:
        parts.append("内部启动转换时钟的频率 = " + _one(_v))
    # Reference (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference (V)")
    if _v in (None, ''):
        parts.append("DAC 输出参考幅度 = 0.5")
    else:
        parts.append("DAC 输出参考幅度 = " + _one(_v))
    # Bias (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Bias (V)")
    if _v in (None, ''):
        parts.append("代码零的模拟输出与模拟零之间的差 = 0")
    else:
        parts.append("代码零的模拟输出与模拟零之间的差 = " + _one(_v))
    # Settling time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time (s)")
    if _v in (None, ''):
        parts.append("输出稳定所需的时间 = 2e-7")
    else:
        parts.append("输出稳定所需的时间 = " + _one(_v))
    # Settling time tolerance (LSB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time tolerance (LSB)")
    if _v in (None, ''):
        parts.append("计算稳定时间的容差 = 0.5")
    else:
        parts.append("计算稳定时间的容差 = " + _one(_v))
    # Bit width：要填值或数据，取实例值或占位符
    _v = _get(values, "Bit width")
    if _v not in (None, ''):
        parts.append("DAC 段的物理输入位数 integer scalar greater than or equal to 2 = " + _one(_v))
    # Bits：要填值或数据，取实例值或占位符
    _v = _get(values, "Bits")
    if _v not in (None, ''):
        parts.append("每个段的位范围 vector = " + _one(_v))
    # Topology：要填值或数据，取实例值或占位符
    _v = _get(values, "Topology")
    if _v not in (None, ''):
        parts.append("基础 DAC 段的拓扑 Binary Weighted = " + _one(_v))
    # Offset error：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset error")
    if _v in (None, ''):
        parts.append("偏移量化步长 = 0")
    else:
        parts.append("偏移量化步长 = " + _one(_v))
    # Offset error unit：选择量，按文档取值分支
    _v = _get(values, "Offset error unit")
    if _v is None:
        parts.append("Offset error 的单位 = LSB")
    elif _same(_v, "LSB"):
        parts.append("Offset error 的单位 = LSB")
    elif _same(_v, "FS"):
        parts.append("Offset error 的单位 = FS")
    elif _same(_v, "%FS"):
        parts.append("Offset error 的单位 = %FS")
    else:
        parts.append("Offset error 的单位 = " + _one(_v))
    # Gain error：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain error")
    if _v in (None, ''):
        parts.append("DAC 传输曲线斜率的误差 = 0")
    else:
        parts.append("DAC 传输曲线斜率的误差 = " + _one(_v))
    # Gain error unit：选择量，按文档取值分支
    _v = _get(values, "Gain error unit")
    if _v is None:
        parts.append("增益误差的单位 = LSB")
    elif _same(_v, "LSB"):
        parts.append("增益误差的单位 = LSB")
    elif _same(_v, "FS"):
        parts.append("增益误差的单位 = FS")
    elif _same(_v, "%FS"):
        parts.append("增益误差的单位 = %FS")
    else:
        parts.append("增益误差的单位 = " + _one(_v))
    # Move selected segment up：按钮型，只有帮助说明
    parts.append("将所选段上移一行")
    # Move selected segment down：按钮型，只有帮助说明
    parts.append("将所选段下移一行")
    # New Segment：按钮型，只有帮助说明
    parts.append("添加新 DAC 段")
    # Duplicate Selected：按钮型，只有帮助说明
    parts.append("复制所选段")
    # Delete Selected：按钮型，只有帮助说明
    parts.append("删除所选段")

