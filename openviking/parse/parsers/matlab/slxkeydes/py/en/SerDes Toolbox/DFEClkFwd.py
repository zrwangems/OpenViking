# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/SerDes Toolbox/Datapath Blocks/DFEClkFwd.md
"""块描述：DFEClkFwd（SerDes Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DFEClkFwd"
TITLE = "DFEClkFwd"
TOOLBOX = "SerDes Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "SerDes Toolbox/Datapath Blocks/DFEClkFwd.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "DFE with Clock Forwarding in the receiver AMI model"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "In a parallel link channel, a separate clock (or strobe) signal is sent along with the data signals, which is used to latch each individual data bit. This is known as clock-forwarding."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("WaveIn", "input", "Input baseband signal scalar | vector"),
    ("WaveOut", "output", "Estimated channel output scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Mode", "Mode", "DFE operating mode", "choice", "Fixed"),
    ("Initial tap weights (V)", "Initial tap weights (V)", "Initial DFE tap weights", "value", "[0 0 0 0]"),
    ("Adaptive gain", "Adaptive gain", "Controls", "value", "DFE tap weight update rate 9.6e-5"),
    ("Adaptive step size (V)", "Adaptive step size (V)", "DFE adaptive step resolution", "value", "1e-06"),
    ("Minimum DFE tap value (V)", "Minimum DFE tap value (V)", "Minimum value of adapted taps", "value", "-1"),
    ("Maximum DFE tap value (V)", "Maximum DFE tap value (V)", "Maximum value of adapted taps", "value", "1"),
    ("2x tap weights", "2x tap weights", "Multiply DFE tap weights by a factor of two", "toggle", "on"),
    ("Phase offset (symbol time)", "Phase offset (symbol time)", "Manual clock phase offset", "value", "0"),
    ("Reference offset (ppm)", "Reference offset (ppm)", "Reference clock offset impairment", "value", "0"),
    ("Early/late count threshold", "Early/late count threshold", "Early or late", "value", "CDR count threshold to trigger phase update 5"),
    ("Step (symbol time)", "Step (symbol time)", "Clock phase resolution", "value", "0.005"),
    ("Sensitivity (V)", "Sensitivity (V)", "Sampling latch metastability voltage", "value", "0"),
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
    # Mode：选择量，按文档取值分支
    _v = _get(values, "Mode")
    if _v is None:
        parts.append("DFE operating mode = Fixed")
    elif _same(_v, "Fixed"):
        parts.append("DFE operating mode = Fixed")
    elif _same(_v, "Off"):
        parts.append("DFE operating mode = Off")
    elif _same(_v, "Adapt"):
        parts.append("DFE operating mode = Adapt")
    else:
        parts.append("DFE operating mode = " + _one(_v))
    # Initial tap weights (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial tap weights (V)")
    if _v in (None, ''):
        parts.append("Initial DFE tap weights = [0 0 0 0]")
    else:
        parts.append("Initial DFE tap weights = " + _one(_v))
    # Adaptive gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Adaptive gain")
    if _v in (None, ''):
        parts.append("Controls = DFE tap weight update rate 9.6e-5")
    else:
        parts.append("Controls = " + _one(_v))
    # Adaptive step size (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Adaptive step size (V)")
    if _v in (None, ''):
        parts.append("DFE adaptive step resolution = 1e-06")
    else:
        parts.append("DFE adaptive step resolution = " + _one(_v))
    # Minimum DFE tap value (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum DFE tap value (V)")
    if _v in (None, ''):
        parts.append("Minimum value of adapted taps = -1")
    else:
        parts.append("Minimum value of adapted taps = " + _one(_v))
    # Maximum DFE tap value (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum DFE tap value (V)")
    if _v in (None, ''):
        parts.append("Maximum value of adapted taps = 1")
    else:
        parts.append("Maximum value of adapted taps = " + _one(_v))
    # 2x tap weights：开关量，if/else 分支
    _v = _get(values, "2x tap weights")
    if _v is None:
        parts.append("Multiply DFE tap weights by a factor of two = on")
    elif _on(_v):
        parts.append("Multiply DFE tap weights by a factor of two = on")
    else:
        parts.append("Multiply DFE tap weights by a factor of two = off")
    # Phase offset (symbol time)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset (symbol time)")
    if _v in (None, ''):
        parts.append("Manual clock phase offset = 0")
    else:
        parts.append("Manual clock phase offset = " + _one(_v))
    # Reference offset (ppm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference offset (ppm)")
    if _v in (None, ''):
        parts.append("Reference clock offset impairment = 0")
    else:
        parts.append("Reference clock offset impairment = " + _one(_v))
    # Early/late count threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Early/late count threshold")
    if _v in (None, ''):
        parts.append("Early or late = CDR count threshold to trigger phase update 5")
    else:
        parts.append("Early or late = " + _one(_v))
    # Step (symbol time)：要填值或数据，取实例值或占位符
    _v = _get(values, "Step (symbol time)")
    if _v in (None, ''):
        parts.append("Clock phase resolution = 0.005")
    else:
        parts.append("Clock phase resolution = " + _one(_v))
    # Sensitivity (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensitivity (V)")
    if _v in (None, ''):
        parts.append("Sampling latch metastability voltage = 0")
    else:
        parts.append("Sampling latch metastability voltage = " + _one(_v))

