# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Wireless HDL Toolbox/Modulation/Symbol_Demodulator.md
"""块描述：Symbol Demodulator（Wireless HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Symbol Demodulator"
TITLE = "Symbol Demodulator"
TOOLBOX = "Wireless HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Wireless HDL Toolbox/Modulation/Symbol_Demodulator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将复星座符号解调为一组 LLR 值或数据位"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Symbol Demodulator 模块将复星座符号解调为一组对数似然比 (LLR) 值或数据位。此模块接受均衡后的复数据符号以及 samplecontrol 总线或 valid 信号，并根据所选输出类型输出解调后的 LLR 值或数据位以及 samplecontrol 总线或 valid 信号。此模块提供将输出类型选择为向量或标量的选项，并提供用于指定噪声方差的输入端口。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "数据符号 real-valued scalar | complex-valued scalar"),
    ("valid", "input", "有效输入数据指示 scalar"),
    ("ctrl", "input", "伴随样本流的控制信号 samplecontrol bus"),
    ("modSel", "input", "调制选择 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7"),
    ("nVar", "input", "噪声方差 real-valued positive scalar"),
    ("data", "output", "解调后的 LLR 值或数据位 scalar | real-valued column vector"),
    ("ctrl", "output", "伴随样本流的控制信号 samplecontrol bus"),
    ("valid", "output", "输出数据有效指示 scalar"),
    ("ready", "output", "指示模块已就绪 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Modulation source", "Modulation source", "调制类型来源", "choice", "Property"),
    ("Modulation", "Modulation", "调制类型", "value", "BPSK"),
    ("Maximum modulation", "Maximum modulation", "最大调制类型", "value", "256-QAM"),
    ("Constellation ordering", "Constellation ordering", "星座排序", "choice", "Default"),
    ("Constellation mapping", "Constellation mapping", "星座映射", "value", "[2, 3, 1, 0, 6, 7, 5, 4, 14, 15, 13, 12, 10, 11, 9, 8]"),
    ("Decision type", "Decision type", "解映射类型", "choice", "Approximate log-likelihood ratio"),
    ("Phase offset", "Phase offset", "星座点的相位偏移", "value", "pi/2"),
    ("Output type", "Output type", "输出类型", "value", None),
    ("Normalization method", "Normalization method", "缩放信号星座", "choice", "Unit average power"),
    ("Minimum distance between symbols", "Minimum distance between symbols", "符号间最小距离", "choice", "2"),
    ("Enable noise variance input port", "Enable noise variance input port", "启用噪声方差端口的选项", "toggle", "off"),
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
    # Modulation source：选择量，按文档取值分支
    _v = _get(values, "Modulation source")
    if _v is None:
        parts.append("调制类型来源 = Property")
    elif _same(_v, "Property"):
        parts.append("调制类型来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("调制类型来源 = Input port")
    else:
        parts.append("调制类型来源 = " + _one(_v))
    # Modulation：要填值或数据，取实例值或占位符
    _v = _get(values, "Modulation")
    if _v in (None, ''):
        parts.append("调制类型 = BPSK")
    else:
        parts.append("调制类型 = " + _one(_v))
    # Maximum modulation：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum modulation")
    if _v in (None, ''):
        parts.append("最大调制类型 = 256-QAM")
    else:
        parts.append("最大调制类型 = " + _one(_v))
    # Constellation ordering：选择量，按文档取值分支
    _v = _get(values, "Constellation ordering")
    if _v is None:
        parts.append("星座排序 = Default")
    elif _same(_v, "Default"):
        parts.append("星座排序 = Default")
    elif _same(_v, "User-defined"):
        parts.append("星座排序 = User-defined")
    else:
        parts.append("星座排序 = " + _one(_v))
    # Constellation mapping：要填值或数据，取实例值或占位符
    _v = _get(values, "Constellation mapping")
    if _v in (None, ''):
        parts.append("星座映射 = [2, 3, 1, 0, 6, 7, 5, 4, 14, 15, 13, 12, 10, 11, 9, 8]")
    else:
        parts.append("星座映射 = " + _one(_v))
    # Decision type：选择量，按文档取值分支
    _v = _get(values, "Decision type")
    if _v is None:
        parts.append("解映射类型 = Approximate log-likelihood ratio")
    elif _same(_v, "Approximate log-likelihood ratio"):
        parts.append("解映射类型 = Approximate log-likelihood ratio")
    elif _same(_v, "Hard"):
        parts.append("解映射类型 = Hard")
    else:
        parts.append("解映射类型 = " + _one(_v))
    # Phase offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset")
    if _v in (None, ''):
        parts.append("星座点的相位偏移 = pi/2")
    else:
        parts.append("星座点的相位偏移 = " + _one(_v))
    # Output type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output type")
    if _v not in (None, ''):
        parts.append("输出类型 = " + _one(_v))
    # Normalization method：选择量，按文档取值分支
    _v = _get(values, "Normalization method")
    if _v is None:
        parts.append("缩放信号星座 = Unit average power")
    elif _same(_v, "Unit average power"):
        parts.append("缩放信号星座 = Unit average power")
    elif _same(_v, "Custom"):
        parts.append("缩放信号星座 = Custom")
    else:
        parts.append("缩放信号星座 = " + _one(_v))
    # Minimum distance between symbols：选择量，按文档取值分支
    _v = _get(values, "Minimum distance between symbols")
    if _v is None:
        parts.append("符号间最小距离 = 2")
    elif _same(_v, "2"):
        parts.append("符号间最小距离 = 2")
    elif _same(_v, "values in the range from 1/32 to 2"):
        parts.append("符号间最小距离 = values in the range from 1/32 to 2")
    else:
        parts.append("符号间最小距离 = " + _one(_v))
    # Enable noise variance input port：开关量，if/else 分支
    _v = _get(values, "Enable noise variance input port")
    if _v is None:
        parts.append("启用噪声方差端口的选项 = 关")
    elif _on(_v):
        parts.append("启用噪声方差端口的选项 = 开")
    else:
        parts.append("启用噪声方差端口的选项 = 关")

