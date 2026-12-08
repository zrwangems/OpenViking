# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/C2802x/ADC.md
"""块描述：ADC Type 3-5（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ADC Type 3-5"
TITLE = "ADC"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2802x/ADC.md",
    "C2000 Microcontroller Blockset/C2803x/ADC.md",
    "C2000 Microcontroller Blockset/C2805x/ADC.md",
    "C2000 Microcontroller Blockset/C2806x/ADC.md",
    "C2000 Microcontroller Blockset/F280013x/ADC.md",
    "C2000 Microcontroller Blockset/F280015x/ADC.md",
    "C2000 Microcontroller Blockset/F28002x/ADC.md",
    "C2000 Microcontroller Blockset/F28003x/ADC.md",
    "C2000 Microcontroller Blockset/F28004x/ADC.md",
    "C2000 Microcontroller Blockset/F2807x/ADC.md",
    "C2000 Microcontroller Blockset/F2837xD/ADC.md",
    "C2000 Microcontroller Blockset/F2837xS/ADC.md",
    "C2000 Microcontroller Blockset/F28p55x/ADC.md",
    "C2000 Microcontroller Blockset/F28p65x/ADC.md",
    "C2000 Microcontroller Blockset/F29H85x/ADC.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/ADC.md",
    "C2000 Microcontroller Blockset/F28M35x/C28x/ADC.md",
    "C2000 Microcontroller Blockset/F28M36x/C28x/ADC.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "配置 ADC 以对模拟引脚进行采样并输出数字数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "配置 3 型至 5 型 ADC 输出从 DSP 上的 ADC 引脚收集的持续数据流。有关 ADC 类型的更多信息，请参阅 C2000 实时控制外设参考指南。 ADC 模块允许读取一个 ADC 通道。使用多个 ADC 模块读取多个 ADC 通道。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Data", "output", "ADC 数据 向量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("ADC Module", "ADC 模块", "选择要使用的模块", "choice", "A"),
    ("ADC Resolution", "ADC 分辨率", "选择 12 位或 16 位分辨率 12-bit", "choice", "(Single-ended input)"),
    ("ADC mode", "ADC 模式", "选择 ADC 模式", "choice", "Single-ended input"),
    ("Sampling mode", "采样模式", "选择采样类型", "choice", "Single"),
    ("SOC trigger number", "SOC 触发器编号", "转换开始编号", "choice", "SOC0"),
    ("SOCx acquisition window", "SOCx 采集窗口", "收购期长度", "choice", "7"),
    ("SOCx trigger source", "SOCx 触发器源", "触发转化开始的来源", "choice", "Software"),
    ("ADCINT will trigger SOCx", "ADCINT 将触发 SOCx", "使用 ADC 中断触发 SoC No", "choice", "ADCINT"),
    ("Sample time", "采样时间", "模块读取数据的时间间隔 0.1", "value", None),
    ("Data type", "数据类型", "选择输出数据类型", "value", "uint16"),
    ("Post interrupt at EOC trigger", "在 EOC 触发时发出中断", "ADC 触发时发出中断", "toggle", "Off"),
    ("Interrupt selection", "中断选择", "ADC 中断选择", "choice", "ADCINT1"),
    ("ADC# continuous mode", "ADC# 连续模式", "生成 ADC 中断", "choice", "ADCINT1"),
    ("Conversions channel", "转换通道", "选择此 ADC 转换适用的 ADC 通道", "choice", "ADCINA0"),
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
    # ADC 模块：选择量，按文档取值分支
    _v = _get(values, "ADC Module")
    if _v is None:
        parts.append("选择要使用的模块 = A")
    elif _same(_v, "A"):
        parts.append("选择要使用的模块 = A")
    elif _same(_v, "B"):
        parts.append("选择要使用的模块 = B")
    elif _same(_v, "A and B"):
        parts.append("选择要使用的模块 = A and B")
    else:
        parts.append("选择要使用的模块 = " + _one(_v))
    # ADC 分辨率：选择量，按文档取值分支
    _v = _get(values, "ADC Resolution")
    if _v is None:
        parts.append("选择 12 位或 16 位分辨率 12-bit = (Single-ended input)")
    elif _same(_v, "(Single-ended input)"):
        parts.append("选择 12 位或 16 位分辨率 12-bit = (Single-ended input)")
    elif _same(_v, "16-bit (Differential inputs)"):
        parts.append("选择 12 位或 16 位分辨率 12-bit = 16-bit (Differential inputs)")
    else:
        parts.append("选择 12 位或 16 位分辨率 12-bit = " + _one(_v))
    # ADC 模式：选择量，按文档取值分支
    _v = _get(values, "ADC mode")
    if _v is None:
        parts.append("选择 ADC 模式 = Single-ended input")
    elif _same(_v, "Single-ended input"):
        parts.append("选择 ADC 模式 = Single-ended input")
    elif _same(_v, "Differential inputs"):
        parts.append("选择 ADC 模式 = Differential inputs")
    else:
        parts.append("选择 ADC 模式 = " + _one(_v))
    # 采样模式：选择量，按文档取值分支
    _v = _get(values, "Sampling mode")
    if _v is None:
        parts.append("选择采样类型 = Single")
    elif _same(_v, "Single"):
        parts.append("选择采样类型 = Single")
    elif _same(_v, "Simultaneous"):
        parts.append("选择采样类型 = Simultaneous")
    else:
        parts.append("选择采样类型 = " + _one(_v))
    # SOC 触发器编号：选择量，按文档取值分支
    _v = _get(values, "SOC trigger number")
    if _v is None:
        parts.append("转换开始编号 = SOC0")
    elif _same(_v, "SOC0"):
        parts.append("转换开始编号 = SOC0")
    elif _same(_v, "SOC1"):
        parts.append("转换开始编号 = SOC1")
    elif _same(_v, "SOC2"):
        parts.append("转换开始编号 = SOC2")
    else:
        parts.append("转换开始编号 = " + _one(_v))
    # SOCx 采集窗口：选择量，按文档取值分支
    _v = _get(values, "SOCx acquisition window")
    if _v is None:
        parts.append("收购期长度 = 7")
    elif _same(_v, "7"):
        parts.append("收购期长度 = 7")
    elif _same(_v, "8"):
        parts.append("收购期长度 = 8")
    else:
        parts.append("收购期长度 = " + _one(_v))
    # SOCx 触发器源：选择量，按文档取值分支
    _v = _get(values, "SOCx trigger source")
    if _v is None:
        parts.append("触发转化开始的来源 = Software")
    elif _same(_v, "Software"):
        parts.append("触发转化开始的来源 = Software")
    elif _same(_v, "EVA"):
        parts.append("触发转化开始的来源 = EVA")
    elif _same(_v, "External pin"):
        parts.append("触发转化开始的来源 = External pin")
    else:
        parts.append("触发转化开始的来源 = " + _one(_v))
    # ADCINT 将触发 SOCx：选择量，按文档取值分支
    _v = _get(values, "ADCINT will trigger SOCx")
    if _v is None:
        parts.append("使用 ADC 中断触发 SoC No = ADCINT")
    elif _same(_v, "ADCINT"):
        parts.append("使用 ADC 中断触发 SoC No = ADCINT")
    elif _same(_v, "ADCINT1"):
        parts.append("使用 ADC 中断触发 SoC No = ADCINT1")
    elif _same(_v, "ADCINT2"):
        parts.append("使用 ADC 中断触发 SoC No = ADCINT2")
    else:
        parts.append("使用 ADC 中断触发 SoC No = " + _one(_v))
    # 采样时间：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v not in (None, ''):
        parts.append("模块读取数据的时间间隔 0.1 = " + _one(_v))
    # 数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("选择输出数据类型 = uint16")
    else:
        parts.append("选择输出数据类型 = " + _one(_v))
    # 在 EOC 触发时发出中断：开关量，if/else 分支
    _v = _get(values, "Post interrupt at EOC trigger")
    if _v is None:
        parts.append("ADC 触发时发出中断 = 关")
    elif _on(_v):
        parts.append("ADC 触发时发出中断 = 开")
    else:
        parts.append("ADC 触发时发出中断 = 关")
    # 中断选择：选择量，按文档取值分支
    _v = _get(values, "Interrupt selection")
    if _v is None:
        parts.append("ADC 中断选择 = ADCINT1")
    elif _same(_v, "ADCINT1"):
        parts.append("ADC 中断选择 = ADCINT1")
    elif _same(_v, "ADCINT2"):
        parts.append("ADC 中断选择 = ADCINT2")
    else:
        parts.append("ADC 中断选择 = " + _one(_v))
    # ADC# 连续模式：选择量，按文档取值分支
    _v = _get(values, "ADC# continuous mode")
    if _v is None:
        parts.append("生成 ADC 中断 = ADCINT1")
    elif _same(_v, "ADCINT1"):
        parts.append("生成 ADC 中断 = ADCINT1")
    elif _same(_v, "ADCINT2"):
        parts.append("生成 ADC 中断 = ADCINT2")
    else:
        parts.append("生成 ADC 中断 = " + _one(_v))
    # 转换通道：选择量，按文档取值分支
    _v = _get(values, "Conversions channel")
    if _v is None:
        parts.append("选择此 ADC 转换适用的 ADC 通道 = ADCINA0")
    elif _same(_v, "ADCINA0"):
        parts.append("选择此 ADC 转换适用的 ADC 通道 = ADCINA0")
    elif _same(_v, "ADCINA1"):
        parts.append("选择此 ADC 转换适用的 ADC 通道 = ADCINA1")
    elif _same(_v, "ADCINA2"):
        parts.append("选择此 ADC 转换适用的 ADC 通道 = ADCINA2")
    else:
        parts.append("选择此 ADC 转换适用的 ADC 通道 = " + _one(_v))

