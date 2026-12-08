# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/F280015x/MCAN_Receive.md
"""块描述：codertarget.armM4.blocks.CANFDRead（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "codertarget.armM4.blocks.CANFDRead"
TITLE = "MCAN Receive"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/F280015x/MCAN_Receive.md",
    "C2000 Microcontroller Blockset/F28003x/MCAN_Receive.md",
    "C2000 Microcontroller Blockset/F28p55x/MCAN_Receive.md",
    "C2000 Microcontroller Blockset/F28p65x/MCAN_Receive.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/MCAN_Receive.md",
    "C2000 Microcontroller Blockset/F2838x/M4/MCAN_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从 CAN 总线读取数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "MCAN Receive 模块从连接到硬件的控制器局域网 (CAN) 读取消息。 在 Unpacked 模式下，该模块输出未打包 CAN 消息的不同字段。 在 Packed 模式下，该模块输出 Simulink® 总线信号。要从 Simulink 总线信号中提取数据，请将其连接到 CAN-FD Unpack 模块。 MCAN Receive 模块从 CAN 接收消息并将其传送到 Simulink 模型。它会在每个时间步输出一条消息或所有消息，具体取决于模块参数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Msg", "output", "CAN 消息 vector | scalar"),
    ("Data", "output", "消息数据 vector | scalar"),
    ("Status", "output", "接收消息的状态 scalar"),
    ("CAN identifier(ID)", "output", "CAN 消息标识符 scalar"),
    ("Length(LEN)", "output", "CAN 消息长度 scalar"),
    ("Remote transmission request(RTR)", "output", "远程帧状态 scalar"),
    ("Bit rate switch(BRS)", "output", "比特率切换状态 scalar"),
    ("Extended identifier(XTD)", "output", "扩展或标准标识符 scalar"),
    ("Frame data format(FDF)", "output", "CAN 帧数据格式 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("MCAN module", "MCAN module", "CAN 模块", "choice", "A"),
    ("Read source", "Read source", "CAN 接收消息源", "choice", "Buffers"),
    ("Buffer number (0-63)", "Buffer number (0-63)", "缓冲区编号", "choice", "0"),
    ("Output Type", "Output Type", "消息输出类型", "choice", "Packed"),
    ("Output Status", "Output Status", "启用输出状态", "toggle", "off"),
    ("Sample Time", "Sample Time", "读取消息的时间间隔", "value", "0.1"),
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
    # MCAN module：选择量，按文档取值分支
    _v = _get(values, "MCAN module")
    if _v is None:
        parts.append("CAN 模块 = A")
    elif _same(_v, "A"):
        parts.append("CAN 模块 = A")
    elif _same(_v, "B"):
        parts.append("CAN 模块 = B")
    else:
        parts.append("CAN 模块 = " + _one(_v))
    # Read source：选择量，按文档取值分支
    _v = _get(values, "Read source")
    if _v is None:
        parts.append("CAN 接收消息源 = Buffers")
    elif _same(_v, "Buffers"):
        parts.append("CAN 接收消息源 = Buffers")
    elif _same(_v, "FIFO 0"):
        parts.append("CAN 接收消息源 = FIFO 0")
    elif _same(_v, "FIFO 1"):
        parts.append("CAN 接收消息源 = FIFO 1")
    else:
        parts.append("CAN 接收消息源 = " + _one(_v))
    # Buffer number (0-63)：选择量，按文档取值分支
    _v = _get(values, "Buffer number (0-63)")
    if _v is None:
        parts.append("缓冲区编号 = 0")
    elif _same(_v, "0"):
        parts.append("缓冲区编号 = 0")
    elif _same(_v, "1"):
        parts.append("缓冲区编号 = 1")
    elif _same(_v, "2..."):
        parts.append("缓冲区编号 = 2...")
    else:
        parts.append("缓冲区编号 = " + _one(_v))
    # Output Type：选择量，按文档取值分支
    _v = _get(values, "Output Type")
    if _v is None:
        parts.append("消息输出类型 = Packed")
    elif _same(_v, "Packed"):
        parts.append("消息输出类型 = Packed")
    elif _same(_v, "Unpacked"):
        parts.append("消息输出类型 = Unpacked")
    else:
        parts.append("消息输出类型 = " + _one(_v))
    # Output Status：开关量，if/else 分支
    _v = _get(values, "Output Status")
    if _v is None:
        parts.append("启用输出状态 = 关")
    elif _on(_v):
        parts.append("启用输出状态 = 开")
    else:
        parts.append("启用输出状态 = 关")
    # Sample Time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample Time")
    if _v in (None, ''):
        parts.append("读取消息的时间间隔 = 0.1")
    else:
        parts.append("读取消息的时间间隔 = " + _one(_v))

