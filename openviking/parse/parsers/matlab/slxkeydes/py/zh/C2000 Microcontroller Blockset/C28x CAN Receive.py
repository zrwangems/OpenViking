# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/C2803x/CAN_Receive.md
"""块描述：C28x CAN Receive（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "C28x CAN Receive"
TITLE = "CAN Receive"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2803x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/C2805x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/C2806x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/C280x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/C281x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/C2833x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/C2834x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F280013x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F28002x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F28004x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F2807x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F2837xD/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F2837xS/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F280015x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F28003x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F28p65x/CAN_Receive.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/CAN_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "增强型控制器局域网接收邮箱"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "CAN Receive 模块生成源代码，用于通过 CAN 邮箱接收增强型控制器局域网 (CAN) 消息。处理器上的 CAN 模块提供串行通信功能，并有 32 个可配置为接收或发送的邮箱。该模块支持标准格式或扩展格式的 CAN 数据帧。 该模块支持 CAN 或 DCAN，具体取决于 C2000 处理器的类型。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("f()", "output", "函数调用端口 标量"),
    ("Msg", "output", "消息数据端口 向量"),
    ("len", "output", "输出消息的长度 标量"),
    ("ID", "output", "输出消息标识符 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Module", "模块", "模块配置的 CAN 模块", "choice", "CAN_A"),
    ("Mailbox number(0–31)", "邮箱编号(0–31)", "设置邮箱号码寄存器", "value", "(MBNR) 0"),
    ("Message identifier", "消息标识符", "设置消息标识符寄存器", "choice", "(MID) bin2dec('111000111')"),
    ("Message type", "消息类型", "消息标识符类型 标准(11", "choice", "(11-bit identifier)"),
    ("Enable acceptance filter", "启用接受过滤器", "启用以使用 ID 过滤功能", "toggle", "off"),
    ("Message identifier mask", "消息标识符掩码", "标识符掩码", "choice", "0"),
    ("Sample time", "采样时间", "邮箱轮询新邮件的频率", "value", "1"),
    ("Data type", "数据类型", "输出消息数据类型", "choice", "uint16"),
    ("Initial output", "初始输出", "在接收数据之前设置输出", "value", "0"),
    ("Action when message not received", "Action when message not received", "当未收到新的", "choice", "Output last message received"),
    ("Output message ID", "输出消息 ID", "输出消息标识符状态", "toggle", "off"),
    ("Output message length", "输出消息长度", "输出消息长度（以字节为单位）", "toggle", "off"),
    ("Post interrupt when message is received", "消息接收时发出中断", "收到消息时发布异步中断", "toggle", "off"),
    ("Interrupt line", "中断线", "异步中断的中断线", "choice", "0"),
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
    # 模块：选择量，按文档取值分支
    _v = _get(values, "Module")
    if _v is None:
        parts.append("模块配置的 CAN 模块 = CAN_A")
    elif _same(_v, "CAN_A"):
        parts.append("模块配置的 CAN 模块 = CAN_A")
    elif _same(_v, "CAN_B"):
        parts.append("模块配置的 CAN 模块 = CAN_B")
    else:
        parts.append("模块配置的 CAN 模块 = " + _one(_v))
    # 邮箱编号(0–31)：要填值或数据，取实例值或占位符
    _v = _get(values, "Mailbox number(0–31)")
    if _v in (None, ''):
        parts.append("设置邮箱号码寄存器 = (MBNR) 的值 0")
    else:
        parts.append("设置邮箱号码寄存器 = " + _one(_v))
    # 消息标识符：选择量，按文档取值分支
    _v = _get(values, "Message identifier")
    if _v is None:
        parts.append("设置消息标识符寄存器 = (MID) 的值 bin2dec('111000111')")
    elif _same(_v, "(MID) bin2dec('111000111')"):
        parts.append("设置消息标识符寄存器 = (MID) 的值 bin2dec('111000111')")
    elif _same(_v, "numeric identifier of length 11 or 29 bits"):
        parts.append("设置消息标识符寄存器 = 长度为 11 位或 29 位的数字标识符")
    else:
        parts.append("设置消息标识符寄存器 = " + _one(_v))
    # 消息类型：选择量，按文档取值分支
    _v = _get(values, "Message type")
    if _v is None:
        parts.append("消息标识符类型 标准(11 = 位标识符)")
    elif _same(_v, "(11-bit identifier)"):
        parts.append("消息标识符类型 标准(11 = 位标识符)")
    elif _same(_v, "Extended (29-bit identifier)"):
        parts.append("消息标识符类型 标准(11 = 扩展(29 位标识符)")
    else:
        parts.append("消息标识符类型 标准(11 = " + _one(_v))
    # 启用接受过滤器：开关量，if/else 分支
    _v = _get(values, "Enable acceptance filter")
    if _v is None:
        parts.append("启用以使用 ID 过滤功能 = 关")
    elif _on(_v):
        parts.append("启用以使用 ID 过滤功能 = 开")
    else:
        parts.append("启用以使用 ID 过滤功能 = 关")
    # 消息标识符掩码：选择量，按文档取值分支
    _v = _get(values, "Message identifier mask")
    if _v is None:
        parts.append("标识符掩码 = 0")
    elif _same(_v, "0"):
        parts.append("标识符掩码 = 0")
    elif _same(_v, "1"):
        parts.append("标识符掩码 = 1")
    elif _same(_v, "numeric identifier of length 11 or 29 bits"):
        parts.append("标识符掩码 = 长度为 11 位或 29 位的数字标识符")
    else:
        parts.append("标识符掩码 = " + _one(_v))
    # 采样时间：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("邮箱轮询新邮件的频率 = 1")
    else:
        parts.append("邮箱轮询新邮件的频率 = " + _one(_v))
    # 数据类型：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("输出消息数据类型 = uint16")
    elif _same(_v, "uint16"):
        parts.append("输出消息数据类型 = uint16")
    elif _same(_v, "uint8"):
        parts.append("输出消息数据类型 = uint8")
    elif _same(_v, "uint32"):
        parts.append("输出消息数据类型 = uint32")
    elif _same(_v, "CAN_MESSAGE_TYPE"):
        parts.append("输出消息数据类型 = CAN_MESSAGE_TYPE")
    else:
        parts.append("输出消息数据类型 = " + _one(_v))
    # 初始输出：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial output")
    if _v in (None, ''):
        parts.append("在接收数据之前设置输出 = 0")
    else:
        parts.append("在接收数据之前设置输出 = " + _one(_v))
    # Action when message not received：选择量，按文档取值分支
    _v = _get(values, "Action when message not received")
    if _v is None:
        parts.append("当未收到新的 = CAN 消息时执行的操作 输出上次收到的消息")
    elif _same(_v, "Output last message received"):
        parts.append("当未收到新的 = CAN 消息时执行的操作 输出上次收到的消息")
    elif _same(_v, "Reset all fields to zero"):
        parts.append("当未收到新的 = Reset all fields to zero")
    else:
        parts.append("当未收到新的 = " + _one(_v))
    # 输出消息 ID：开关量，if/else 分支
    _v = _get(values, "Output message ID")
    if _v is None:
        parts.append("输出消息标识符状态 = 关")
    elif _on(_v):
        parts.append("输出消息标识符状态 = 开")
    else:
        parts.append("输出消息标识符状态 = 关")
    # 输出消息长度：开关量，if/else 分支
    _v = _get(values, "Output message length")
    if _v is None:
        parts.append("输出消息长度（以字节为单位） = 关")
    elif _on(_v):
        parts.append("输出消息长度（以字节为单位） = 开")
    else:
        parts.append("输出消息长度（以字节为单位） = 关")
    # 消息接收时发出中断：开关量，if/else 分支
    _v = _get(values, "Post interrupt when message is received")
    if _v is None:
        parts.append("收到消息时发布异步中断 = 关")
    elif _on(_v):
        parts.append("收到消息时发布异步中断 = 开")
    else:
        parts.append("收到消息时发布异步中断 = 关")
    # 中断线：选择量，按文档取值分支
    _v = _get(values, "Interrupt line")
    if _v is None:
        parts.append("异步中断的中断线 = 0")
    elif _same(_v, "0"):
        parts.append("异步中断的中断线 = 0")
    elif _same(_v, "1"):
        parts.append("异步中断的中断线 = 1")
    else:
        parts.append("异步中断的中断线 = " + _one(_v))

