# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/SoC Blockset/Memory/Memory_Controller.md
"""块描述：Memory Controller（SoC Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Memory Controller"
TITLE = "Memory Controller"
TOOLBOX = "SoC Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "SoC Blockset/Memory/Memory_Controller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Arbitrate memory transactions for one or more Memory Channel blocks"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Memory Controller block arbitrates between masters and grants them unique access to shared memory. Configure this block to support multiple channels with various arbitration protocols."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("burstReq N", "input", "Request for memory access scalar"),
    ("burstDone N", "output", "Signal toward master scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Hardware board", "Hardware board", "View or modify current hardware settings Read-only: name of current hardware board", "value", None),
    ("Memory selection", "Memory selection", "Choose between memory regions", "choice", "PS memory"),
    ("Number of masters", "Number of masters", "Number of masters connected to this controller", "value", "2"),
    ("Interconnect arbitration", "Interconnect arbitration", "Arbitration policy", "choice", "Round robin"),
    ("Use hardware board settings", "Use hardware board settings", "Use hardware implementation settings from the configuration parameters", "toggle", "off"),
    ("Bandwidth", "Bandwidth", "Bandwidth for transactions towards external memory Read-only: scalar", "value", None),
    ("Frequency (MHz)", "Frequency (MHz)", "Controller clock frequency, in", "value", "MHz 200"),
    ("Data width (bits)", "Data width (bits)", "Bit width of datapath", "value", "64"),
    ("Bandwidth derating (%)", "Bandwidth derating (%)", "Memory transaction inefficiencies 0-100", "value", None),
    ("Request to first transfer (in clocks)", "Request to first transfer (in clocks)", "Number of clock cycles between request and start of transfer nonnegative integer", "value", None),
    ("Last transfer to transaction complete (in clocks)", "Last transfer to transaction complete (in clocks)", "Number of clock cycles between the end of transfer and completion of transaction nonnegative integer", "value", None),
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
    # Hardware board：要填值或数据，取实例值或占位符
    _v = _get(values, "Hardware board")
    if _v not in (None, ''):
        parts.append("View or modify current hardware settings Read-only: name of current hardware board = " + _one(_v))
    # Memory selection：选择量，按文档取值分支
    _v = _get(values, "Memory selection")
    if _v is None:
        parts.append("Choose between memory regions = PS memory")
    elif _same(_v, "PS memory"):
        parts.append("Choose between memory regions = PS memory")
    elif _same(_v, "PL memory"):
        parts.append("Choose between memory regions = PL memory")
    else:
        parts.append("Choose between memory regions = " + _one(_v))
    # Number of masters：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of masters")
    if _v in (None, ''):
        parts.append("Number of masters connected to this controller = 2")
    else:
        parts.append("Number of masters connected to this controller = " + _one(_v))
    # Interconnect arbitration：选择量，按文档取值分支
    _v = _get(values, "Interconnect arbitration")
    if _v is None:
        parts.append("Arbitration policy = Round robin")
    elif _same(_v, "Round robin"):
        parts.append("Arbitration policy = Round robin")
    elif _same(_v, "Fixed port priority"):
        parts.append("Arbitration policy = Fixed port priority")
    else:
        parts.append("Arbitration policy = " + _one(_v))
    # Use hardware board settings：开关量，if/else 分支
    _v = _get(values, "Use hardware board settings")
    if _v is None:
        parts.append("Use hardware implementation settings from the configuration parameters = off")
    elif _on(_v):
        parts.append("Use hardware implementation settings from the configuration parameters = on")
    else:
        parts.append("Use hardware implementation settings from the configuration parameters = off")
    # Bandwidth：要填值或数据，取实例值或占位符
    _v = _get(values, "Bandwidth")
    if _v not in (None, ''):
        parts.append("Bandwidth for transactions towards external memory Read-only: scalar = " + _one(_v))
    # Frequency (MHz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency (MHz)")
    if _v in (None, ''):
        parts.append("Controller clock frequency, in = MHz 200")
    else:
        parts.append("Controller clock frequency, in = " + _one(_v))
    # Data width (bits)：要填值或数据，取实例值或占位符
    _v = _get(values, "Data width (bits)")
    if _v in (None, ''):
        parts.append("Bit width of datapath = 64")
    else:
        parts.append("Bit width of datapath = " + _one(_v))
    # Bandwidth derating (%)：要填值或数据，取实例值或占位符
    _v = _get(values, "Bandwidth derating (%)")
    if _v not in (None, ''):
        parts.append("Memory transaction inefficiencies 0-100 = " + _one(_v))
    # Request to first transfer (in clocks)：要填值或数据，取实例值或占位符
    _v = _get(values, "Request to first transfer (in clocks)")
    if _v not in (None, ''):
        parts.append("Number of clock cycles between request and start of transfer nonnegative integer = " + _one(_v))
    # Last transfer to transaction complete (in clocks)：要填值或数据，取实例值或占位符
    _v = _get(values, "Last transfer to transaction complete (in clocks)")
    if _v not in (None, ''):
        parts.append("Number of clock cycles between the end of transfer and completion of transaction nonnegative integer = " + _one(_v))

