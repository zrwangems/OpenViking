# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/SerDes Toolbox/Utilities/Stimulus.md
"""块描述：Stimulus（SerDes Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Stimulus"
TITLE = "Stimulus"
TOOLBOX = "SerDes Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "SerDes Toolbox/Utilities/Stimulus.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "设置波形生成方法以及要在 SerDes 模型中仿真的符号数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Stimulus 定义如何创建波形以及要在 SerDes Toolbox™ 模型中仿真的符号数。您可以直接指定 PAMn 符号模式，或定义二进制到 PAMn 的映射方案。 当您在 SerDes IBIS-AMI Manager 对话框中启用时钟转发时，可以使用 Stimulus 模块根据外部时钟时间数组或波形生成时钟时间。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("WaveOut", "output", "输出具有特定 PRBS 模式的信号 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of symbols", "Number of symbols", "用于仿真的激励模式长度", "value", "20000"),
    ("Use recommended simulation stop time", "Use recommended simulation stop time", "将建议的仿真停止时间设置为仿真停止时间", "toggle", "on"),
    ("Waveform creation method", "Waveform creation method", "定义激励波形的创建方式 Random", "value", "Symbols"),
    ("Random symbols seed", "Random symbols seed", "用于生成随机符号波形的种子", "value", "1431655765"),
    ("PRBS order", "PRBS order", "伪随机二进制序列的阶数", "value", "11"),
    ("PRBS seed", "PRBS seed", "伪随机二进制序列的种子", "value", "1"),
    ("Reverse PRBS in time", "Reverse PRBS in time", "通过反转特征多项式的抽头位置来在时间上反转 PRBS", "toggle", "off"),
    ("Invert PRBS in voltage", "Invert PRBS in voltage", "通过翻转 0 和 1 的值来反转 PRBS 的电压", "toggle", "off"),
    ("Symbol pattern", "Symbol pattern", "以符号时间间隔分布的符号整数向量", "value", "[0 0 1 0 0 1 1 0 1 0 1 1 1 1 0]"),
    ("Binary pattern", "Binary pattern", "以采样时间间隔分布的 1 和 0 向量", "value", "[0 0 0 1 0 0 1 0 1 1 0 0 1 1 1 1 1 0 0 0 1 1 0 1 1 1 0 1 0 1 0]"),
    ("Symbol voltage pattern", "Symbol voltage pattern", "以符号时间间隔分布的符号电压向量", "value", "1/2*[1 1 1 1 -1 -1 -1 -1]"),
    ("Sampled voltage pattern", "Sampled voltage pattern", "以采样间隔分布的电压向量", "value", "[zeros(1,(SymbolTime/SampleInterval)),ones(1,(SymbolTime/SampleInterval))]-0.5"),
    ("Sub symbol time delay (s)", "Sub symbol time delay (s)", "按符号时间取模延迟激励波形", "value", "0"),
    ("Change in IBIS-AMI Manager", "Change in IBIS-AMI Manager", "修改 Rx_Use_Clock_Input 保留的 AMI 参数 button", "action", None),
    ("Generate Clock or Strobe Waveform", "Generate Clock or Strobe Waveform", "根据波形参数生成时钟或选通波形", "toggle", "off"),
    ("Use External Waveform or Clock Times Array", "Use External Waveform or Clock Times Array", "使用外部波形进行转发", "toggle", "on"),
    ("Include Analog Channel Model in clock waveform", "Include Analog Channel Model in clock waveform", "在时钟波形中包含模拟通道模型", "toggle", "on"),
    ("Clock Pattern", "Clock Pattern", "转发时钟模式", "toggle", "off"),
    ("Strobe Pattern", "Strobe Pattern", "转发选通模式", "toggle", "on"),
    ("Delay (s)", "Delay (s)", "延迟转发时钟", "value", "0"),
    ("Burst Length", "Burst Length", "选通突发模式之间的符号数", "value", "16"),
    ("Idle Length", "Idle Length", "突发之间的符号数", "value", "8"),
    ("Preamble", "Preamble", "添加到每个突发开头的额外时钟周期数", "value", "2"),
    ("Postamble", "Postamble", "添加到每个突发末尾的额外时钟周期数", "value", "0"),
    ("Include Transmitter Jitter", "Include Transmitter Jitter", "在转发的时钟中包含发射机抖动", "toggle", "on"),
    ("Tx_Dj (UI)", "Tx_Dj (UI)", "发射机确定性抖动", "value", "0"),
    ("Tx_Rj (UI)", "Tx_Rj (UI)", "发射机随机抖动", "value", "0"),
    ("Tx_DCD (UI)", "Tx_DCD (UI)", "发射机占空比失真", "value", "0"),
    ("Tx_Sj (UI)", "Tx_Sj (UI)", "发射机正弦抖动", "value", "0"),
    ("Tx_Sj_Frequency (Hz)", "Tx_Sj_Frequency (Hz)", "发射机正弦抖动频率", "value", "0"),
    ("Waveform Name", "Waveform Name", "工作区中波形参数的名称", "choice", "defaultClockWave"),
    ("Waveform Delay (s)", "Waveform Delay (s)", "延迟转发时钟", "value", "0"),
    ("Clock Times Name", "Clock Times Name", "工作区中时钟时间参数的名称", "choice", "defaultClockTimes"),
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
    # Number of symbols：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of symbols")
    if _v in (None, ''):
        parts.append("用于仿真的激励模式长度 = 20000")
    else:
        parts.append("用于仿真的激励模式长度 = " + _one(_v))
    # Use recommended simulation stop time：开关量，if/else 分支
    _v = _get(values, "Use recommended simulation stop time")
    if _v is None:
        parts.append("将建议的仿真停止时间设置为仿真停止时间 = 开")
    elif _on(_v):
        parts.append("将建议的仿真停止时间设置为仿真停止时间 = 开")
    else:
        parts.append("将建议的仿真停止时间设置为仿真停止时间 = 关")
    # Waveform creation method：要填值或数据，取实例值或占位符
    _v = _get(values, "Waveform creation method")
    if _v in (None, ''):
        parts.append("定义激励波形的创建方式 Random = Symbols")
    else:
        parts.append("定义激励波形的创建方式 Random = " + _one(_v))
    # Random symbols seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Random symbols seed")
    if _v in (None, ''):
        parts.append("用于生成随机符号波形的种子 = 1431655765")
    else:
        parts.append("用于生成随机符号波形的种子 = " + _one(_v))
    # PRBS order：要填值或数据，取实例值或占位符
    _v = _get(values, "PRBS order")
    if _v in (None, ''):
        parts.append("伪随机二进制序列的阶数 = 11")
    else:
        parts.append("伪随机二进制序列的阶数 = " + _one(_v))
    # PRBS seed：要填值或数据，取实例值或占位符
    _v = _get(values, "PRBS seed")
    if _v in (None, ''):
        parts.append("伪随机二进制序列的种子 = 1")
    else:
        parts.append("伪随机二进制序列的种子 = " + _one(_v))
    # Reverse PRBS in time：开关量，if/else 分支
    _v = _get(values, "Reverse PRBS in time")
    if _v is None:
        parts.append("通过反转特征多项式的抽头位置来在时间上反转 PRBS = 关")
    elif _on(_v):
        parts.append("通过反转特征多项式的抽头位置来在时间上反转 PRBS = 开")
    else:
        parts.append("通过反转特征多项式的抽头位置来在时间上反转 PRBS = 关")
    # Invert PRBS in voltage：开关量，if/else 分支
    _v = _get(values, "Invert PRBS in voltage")
    if _v is None:
        parts.append("通过翻转 0 和 1 的值来反转 PRBS 的电压 = 关")
    elif _on(_v):
        parts.append("通过翻转 0 和 1 的值来反转 PRBS 的电压 = 开")
    else:
        parts.append("通过翻转 0 和 1 的值来反转 PRBS 的电压 = 关")
    # Symbol pattern：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol pattern")
    if _v in (None, ''):
        parts.append("以符号时间间隔分布的符号整数向量 = [0 0 1 0 0 1 1 0 1 0 1 1 1 1 0]")
    else:
        parts.append("以符号时间间隔分布的符号整数向量 = " + _one(_v))
    # Binary pattern：要填值或数据，取实例值或占位符
    _v = _get(values, "Binary pattern")
    if _v in (None, ''):
        parts.append("以采样时间间隔分布的 1 和 0 向量 = [0 0 0 1 0 0 1 0 1 1 0 0 1 1 1 1 1 0 0 0 1 1 0 1 1 1 0 1 0 1 0]")
    else:
        parts.append("以采样时间间隔分布的 1 和 0 向量 = " + _one(_v))
    # Symbol voltage pattern：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbol voltage pattern")
    if _v in (None, ''):
        parts.append("以符号时间间隔分布的符号电压向量 = 1/2*[1 1 1 1 -1 -1 -1 -1]")
    else:
        parts.append("以符号时间间隔分布的符号电压向量 = " + _one(_v))
    # Sampled voltage pattern：要填值或数据，取实例值或占位符
    _v = _get(values, "Sampled voltage pattern")
    if _v in (None, ''):
        parts.append("以采样间隔分布的电压向量 = [zeros(1,(SymbolTime/SampleInterval)),ones(1,(SymbolTime/SampleInterval))]-0.5")
    else:
        parts.append("以采样间隔分布的电压向量 = " + _one(_v))
    # Sub symbol time delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sub symbol time delay (s)")
    if _v in (None, ''):
        parts.append("按符号时间取模延迟激励波形 = 0")
    else:
        parts.append("按符号时间取模延迟激励波形 = " + _one(_v))
    # Change in IBIS-AMI Manager：按钮型，只有帮助说明
    parts.append("修改 Rx_Use_Clock_Input 保留的 AMI 参数")
    # Generate Clock or Strobe Waveform：开关量，if/else 分支
    _v = _get(values, "Generate Clock or Strobe Waveform")
    if _v is None:
        parts.append("根据波形参数生成时钟或选通波形 = 关")
    elif _on(_v):
        parts.append("根据波形参数生成时钟或选通波形 = 开")
    else:
        parts.append("根据波形参数生成时钟或选通波形 = 关")
    # Use External Waveform or Clock Times Array：开关量，if/else 分支
    _v = _get(values, "Use External Waveform or Clock Times Array")
    if _v is None:
        parts.append("使用外部波形进行转发 = 开")
    elif _on(_v):
        parts.append("使用外部波形进行转发 = 开")
    else:
        parts.append("使用外部波形进行转发 = 关")
    # Include Analog Channel Model in clock waveform：开关量，if/else 分支
    _v = _get(values, "Include Analog Channel Model in clock waveform")
    if _v is None:
        parts.append("在时钟波形中包含模拟通道模型 = 开")
    elif _on(_v):
        parts.append("在时钟波形中包含模拟通道模型 = 开")
    else:
        parts.append("在时钟波形中包含模拟通道模型 = 关")
    # Clock Pattern：开关量，if/else 分支
    _v = _get(values, "Clock Pattern")
    if _v is None:
        parts.append("转发时钟模式 = 关")
    elif _on(_v):
        parts.append("转发时钟模式 = 开")
    else:
        parts.append("转发时钟模式 = 关")
    # Strobe Pattern：开关量，if/else 分支
    _v = _get(values, "Strobe Pattern")
    if _v is None:
        parts.append("转发选通模式 = 开")
    elif _on(_v):
        parts.append("转发选通模式 = 开")
    else:
        parts.append("转发选通模式 = 关")
    # Delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Delay (s)")
    if _v in (None, ''):
        parts.append("延迟转发时钟 = 0")
    else:
        parts.append("延迟转发时钟 = " + _one(_v))
    # Burst Length：要填值或数据，取实例值或占位符
    _v = _get(values, "Burst Length")
    if _v in (None, ''):
        parts.append("选通突发模式之间的符号数 = 16")
    else:
        parts.append("选通突发模式之间的符号数 = " + _one(_v))
    # Idle Length：要填值或数据，取实例值或占位符
    _v = _get(values, "Idle Length")
    if _v in (None, ''):
        parts.append("突发之间的符号数 = 8")
    else:
        parts.append("突发之间的符号数 = " + _one(_v))
    # Preamble：要填值或数据，取实例值或占位符
    _v = _get(values, "Preamble")
    if _v in (None, ''):
        parts.append("添加到每个突发开头的额外时钟周期数 = 2")
    else:
        parts.append("添加到每个突发开头的额外时钟周期数 = " + _one(_v))
    # Postamble：要填值或数据，取实例值或占位符
    _v = _get(values, "Postamble")
    if _v in (None, ''):
        parts.append("添加到每个突发末尾的额外时钟周期数 = 0")
    else:
        parts.append("添加到每个突发末尾的额外时钟周期数 = " + _one(_v))
    # Include Transmitter Jitter：开关量，if/else 分支
    _v = _get(values, "Include Transmitter Jitter")
    if _v is None:
        parts.append("在转发的时钟中包含发射机抖动 = 开")
    elif _on(_v):
        parts.append("在转发的时钟中包含发射机抖动 = 开")
    else:
        parts.append("在转发的时钟中包含发射机抖动 = 关")
    # Tx_Dj (UI)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tx_Dj (UI)")
    if _v in (None, ''):
        parts.append("发射机确定性抖动 = 0")
    else:
        parts.append("发射机确定性抖动 = " + _one(_v))
    # Tx_Rj (UI)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tx_Rj (UI)")
    if _v in (None, ''):
        parts.append("发射机随机抖动 = 0")
    else:
        parts.append("发射机随机抖动 = " + _one(_v))
    # Tx_DCD (UI)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tx_DCD (UI)")
    if _v in (None, ''):
        parts.append("发射机占空比失真 = 0")
    else:
        parts.append("发射机占空比失真 = " + _one(_v))
    # Tx_Sj (UI)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tx_Sj (UI)")
    if _v in (None, ''):
        parts.append("发射机正弦抖动 = 0")
    else:
        parts.append("发射机正弦抖动 = " + _one(_v))
    # Tx_Sj_Frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tx_Sj_Frequency (Hz)")
    if _v in (None, ''):
        parts.append("发射机正弦抖动频率 = 0")
    else:
        parts.append("发射机正弦抖动频率 = " + _one(_v))
    # Waveform Name：选择量，按文档取值分支
    _v = _get(values, "Waveform Name")
    if _v is None:
        parts.append("工作区中波形参数的名称 = defaultClockWave")
    elif _same(_v, "defaultClockWave"):
        parts.append("工作区中波形参数的名称 = defaultClockWave")
    elif _same(_v, "character string"):
        parts.append("工作区中波形参数的名称 = character string")
    else:
        parts.append("工作区中波形参数的名称 = " + _one(_v))
    # Waveform Delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Waveform Delay (s)")
    if _v in (None, ''):
        parts.append("延迟转发时钟 = 0")
    else:
        parts.append("延迟转发时钟 = " + _one(_v))
    # Clock Times Name：选择量，按文档取值分支
    _v = _get(values, "Clock Times Name")
    if _v is None:
        parts.append("工作区中时钟时间参数的名称 = defaultClockTimes")
    elif _same(_v, "defaultClockTimes"):
        parts.append("工作区中时钟时间参数的名称 = defaultClockTimes")
    elif _same(_v, "character string"):
        parts.append("工作区中时钟时间参数的名称 = character string")
    else:
        parts.append("工作区中时钟时间参数的名称 = " + _one(_v))

