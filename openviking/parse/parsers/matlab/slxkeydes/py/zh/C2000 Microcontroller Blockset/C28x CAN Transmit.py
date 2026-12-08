# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/F280015x/CAN_Transmit.md
"""块描述：C28x CAN Transmit（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "C28x CAN Transmit"
TITLE = "CAN Transmit"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/F280015x/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/F28003x/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/F28p65x/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/C2803x/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/C2805x/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/C2806x/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/C280x/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/C281x/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/C2833x/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/C2834x/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/F280013x/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/F28002x/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/F28004x/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/F2807x/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/F2837xD/CAN_Transmit.md",
    "C2000 Microcontroller Blockset/F2837xS/CAN_Transmit.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将串行数据发送到 CAN 总线"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "MCAN Transmit 模块将消息发送到与硬件相连的控制器局域网 (CAN)。 在 Raw data 模式下，该模块接受 uint8 类型的 1 维数组。在 CAN msg 模式下，该模块接受来自 CAN-FD Pack 模块的 Simulink® 总线信号。 注意 在 MCAN Transmit 模块中，如果发送 FIFO 已满，则不会发送数据。 使用模块参数对话框指定 Data Format 及其属性。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("TX", "input", "输入数据端口 vector | scalar"),
    ("Status", "output", "CAN 消息传输状态 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Data format", "Data format", "数据输出类型", "choice", "Raw data"),
    ("Frame format", "Frame format", "帧格式类型", "choice", "CAN-FD"),
    ("Identifier Type", "Identifier Type", "消息标识符类型 Standard", "choice", "(11-bit identifier)"),
    ("Identifier", "Identifier", "消息标识符", "choice", "100"),
    ("Length (bytes)", "Length (bytes)", "消息长度", "value", "64"),
    ("Remote Frame", "Remote Frame", "启用远程消息", "toggle", "off"),
    ("Enable bit rate switching", "Enable bit rate switching", "启用比特率切换消息", "toggle", "off"),
    ("Output Status", "Output Status", "启用输出状态", "toggle", "off"),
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
    # Data format：选择量，按文档取值分支
    _v = _get(values, "Data format")
    if _v is None:
        parts.append("数据输出类型 = Raw data")
    elif _same(_v, "Raw data"):
        parts.append("数据输出类型 = Raw data")
    elif _same(_v, "CAN Msg"):
        parts.append("数据输出类型 = CAN Msg")
    else:
        parts.append("数据输出类型 = " + _one(_v))
    # Frame format：选择量，按文档取值分支
    _v = _get(values, "Frame format")
    if _v is None:
        parts.append("帧格式类型 = CAN-FD")
    elif _same(_v, "CAN-FD"):
        parts.append("帧格式类型 = CAN-FD")
    elif _same(_v, "Classic CAN"):
        parts.append("帧格式类型 = Classic CAN")
    else:
        parts.append("帧格式类型 = " + _one(_v))
    # Identifier Type：选择量，按文档取值分支
    _v = _get(values, "Identifier Type")
    if _v is None:
        parts.append("消息标识符类型 Standard = (11-bit identifier)")
    elif _same(_v, "(11-bit identifier)"):
        parts.append("消息标识符类型 Standard = (11-bit identifier)")
    elif _same(_v, "Extended (29-bit identifier)"):
        parts.append("消息标识符类型 Standard = Extended (29-bit identifier)")
    else:
        parts.append("消息标识符类型 Standard = " + _one(_v))
    # Identifier：选择量，按文档取值分支
    _v = _get(values, "Identifier")
    if _v is None:
        parts.append("消息标识符 = 100")
    elif _same(_v, "100"):
        parts.append("消息标识符 = 100")
    elif _same(_v, "numeric identifier of length 11 or 29 bits"):
        parts.append("消息标识符 = numeric identifier of length 11 or 29 bits")
    else:
        parts.append("消息标识符 = " + _one(_v))
    # Length (bytes)：要填值或数据，取实例值或占位符
    _v = _get(values, "Length (bytes)")
    if _v in (None, ''):
        parts.append("消息长度 = 64")
    else:
        parts.append("消息长度 = " + _one(_v))
    # Remote Frame：开关量，if/else 分支
    _v = _get(values, "Remote Frame")
    if _v is None:
        parts.append("启用远程消息 = 关")
    elif _on(_v):
        parts.append("启用远程消息 = 开")
    else:
        parts.append("启用远程消息 = 关")
    # Enable bit rate switching：开关量，if/else 分支
    _v = _get(values, "Enable bit rate switching")
    if _v is None:
        parts.append("启用比特率切换消息 = 关")
    elif _on(_v):
        parts.append("启用比特率切换消息 = 开")
    else:
        parts.append("启用比特率切换消息 = 关")
    # Output Status：开关量，if/else 分支
    _v = _get(values, "Output Status")
    if _v is None:
        parts.append("启用输出状态 = 关")
    elif _on(_v):
        parts.append("启用输出状态 = 开")
    else:
        parts.append("启用输出状态 = 关")

