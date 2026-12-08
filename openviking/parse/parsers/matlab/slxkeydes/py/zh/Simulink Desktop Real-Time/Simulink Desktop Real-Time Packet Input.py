# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Desktop Real-Time/Packet_Input.md
"""块描述：Simulink Desktop Real-Time Packet Input（Simulink Desktop Real-Time，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Simulink Desktop Real-Time Packet Input"
TITLE = "Packet Input"
TOOLBOX = "Simulink Desktop Real-Time"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Desktop Real-Time/Packet_Input.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从通信通道读取二进制数据或 CAN 消息"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Packet Input 模块从端口或文件读取未格式化的二进制数据。将 Packet Input 模块添加到模型后，双击该模块以设置其参数。 驱动必须是以下之一： Standard Devices > File、Standard Devices > Serial Port、Standard Devices > TCP Protocol、Standard Devices > UDP Protocol、Kvase…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Output Data", "output", "从通信通道接收的数据 vector"),
    ("Data Ready", "output", "数据就绪端口（可选） 1 | 0"),
    ("Data Error", "output", "数据错误端口（可选） 1 | 0"),
    ("Timestamp", "output", "数据包时间戳端口（可选） double"),
    ("Missed Ticks", "output", "错过的节拍计数（可选） double"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Install new board", "Install new board", "注册板卡 < no board selected >", "value", None),
    ("Delete current board", "Delete current board", "删除当前板卡 (button)", "value", None),
    ("Board setup", "Board setup", "设置板卡 (button)", "value", None),
    ("Sample time", "Sample time", "模块的采样时间", "choice", "0.1"),
    ("Maximum missed ticks", "Maximum missed ticks", "模型可以落后内核的定时器节拍数", "value", "10"),
    ("Show “Missed Ticks” port", "Show “Missed Ticks” port", "将错过的节拍数发送到 Missed Ticks 端口", "choice", "'off'"),
    ("Yield CPU when waiting", "Yield CPU when waiting", "内核等待硬件时让出 CPU", "choice", "'off'"),
    ("Packet identifier", "Packet identifier", "数据包的标识符", "value", "1"),
    ("Extended identifier", "Extended identifier", "数据包的扩展标识符（仅 CAN 板卡）", "choice", "(CAN boards only) 'off'"),
    ("Input packet size", "Input packet size", "每个输入数据包包含的字节数", "value", "32"),
    ("Block output data types", "Block output data types", "数据包中数据的输出类型和分组", "value", "'4*double'"),
    ("Input packet field byte order", "Input packet field byte order", "从设备获取的数据包的字节顺序 Little", "choice", "Endian"),
    ("Show “Data Ready” port", "Show “Data Ready” port", "添加端口 Data Ready，在有数据可用时信号为 1", "choice", "'off'"),
    ("Show “Data Error” port", "Show “Data Error” port", "添加端口 Data Error，在发生错误时信号为 1", "choice", "'off'"),
    ("Show packet timestamp port", "Show packet timestamp port", "添加端口 Timestamp，用于输出 CAN 消息时间戳", "choice", "'off'"),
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
    # Install new board：要填值或数据，取实例值或占位符
    _v = _get(values, "Install new board")
    if _v not in (None, ''):
        parts.append("注册板卡 < no board selected > = " + _one(_v))
    # Delete current board：要填值或数据，取实例值或占位符
    _v = _get(values, "Delete current board")
    if _v not in (None, ''):
        parts.append("删除当前板卡 (button) = " + _one(_v))
    # Board setup：要填值或数据，取实例值或占位符
    _v = _get(values, "Board setup")
    if _v not in (None, ''):
        parts.append("设置板卡 (button) = " + _one(_v))
    # Sample time：选择量，按文档取值分支
    _v = _get(values, "Sample time")
    if _v is None:
        parts.append("模块的采样时间 = 0.1")
    elif _same(_v, "0.1"):
        parts.append("模块的采样时间 = 0.1")
    elif _same(_v, "double"):
        parts.append("模块的采样时间 = double")
    else:
        parts.append("模块的采样时间 = " + _one(_v))
    # Maximum missed ticks：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum missed ticks")
    if _v in (None, ''):
        parts.append("模型可以落后内核的定时器节拍数 = 10")
    else:
        parts.append("模型可以落后内核的定时器节拍数 = " + _one(_v))
    # Show “Missed Ticks” port：选择量，按文档取值分支
    _v = _get(values, "Show “Missed Ticks” port")
    if _v is None:
        parts.append("将错过的节拍数发送到 Missed Ticks 端口 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("将错过的节拍数发送到 Missed Ticks 端口 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("将错过的节拍数发送到 Missed Ticks 端口 = 'on'")
    else:
        parts.append("将错过的节拍数发送到 Missed Ticks 端口 = " + _one(_v))
    # Yield CPU when waiting：选择量，按文档取值分支
    _v = _get(values, "Yield CPU when waiting")
    if _v is None:
        parts.append("内核等待硬件时让出 CPU = 'off'")
    elif _same(_v, "'off'"):
        parts.append("内核等待硬件时让出 CPU = 'off'")
    elif _same(_v, "'on'"):
        parts.append("内核等待硬件时让出 CPU = 'on'")
    else:
        parts.append("内核等待硬件时让出 CPU = " + _one(_v))
    # Packet identifier：要填值或数据，取实例值或占位符
    _v = _get(values, "Packet identifier")
    if _v in (None, ''):
        parts.append("数据包的标识符 = 1")
    else:
        parts.append("数据包的标识符 = " + _one(_v))
    # Extended identifier：选择量，按文档取值分支
    _v = _get(values, "Extended identifier")
    if _v is None:
        parts.append("数据包的扩展标识符（仅 CAN 板卡） = 'off'")
    elif _same(_v, "(CAN boards only) 'off'"):
        parts.append("数据包的扩展标识符（仅 CAN 板卡） = 'off'")
    elif _same(_v, "'on'"):
        parts.append("数据包的扩展标识符（仅 CAN 板卡） = 'on'")
    else:
        parts.append("数据包的扩展标识符（仅 CAN 板卡） = " + _one(_v))
    # Input packet size：要填值或数据，取实例值或占位符
    _v = _get(values, "Input packet size")
    if _v in (None, ''):
        parts.append("每个输入数据包包含的字节数 = 32")
    else:
        parts.append("每个输入数据包包含的字节数 = " + _one(_v))
    # Block output data types：要填值或数据，取实例值或占位符
    _v = _get(values, "Block output data types")
    if _v in (None, ''):
        parts.append("数据包中数据的输出类型和分组 = '4*double'")
    else:
        parts.append("数据包中数据的输出类型和分组 = " + _one(_v))
    # Input packet field byte order：选择量，按文档取值分支
    _v = _get(values, "Input packet field byte order")
    if _v is None:
        parts.append("从设备获取的数据包的字节顺序 Little = Endian")
    elif _same(_v, "Endian"):
        parts.append("从设备获取的数据包的字节顺序 Little = Endian")
    elif _same(_v, "Big Endian"):
        parts.append("从设备获取的数据包的字节顺序 Little = Big Endian")
    else:
        parts.append("从设备获取的数据包的字节顺序 Little = " + _one(_v))
    # Show “Data Ready” port：选择量，按文档取值分支
    _v = _get(values, "Show “Data Ready” port")
    if _v is None:
        parts.append("添加端口 Data Ready，在有数据可用时信号为 1 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("添加端口 Data Ready，在有数据可用时信号为 1 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("添加端口 Data Ready，在有数据可用时信号为 1 = 'on'")
    else:
        parts.append("添加端口 Data Ready，在有数据可用时信号为 1 = " + _one(_v))
    # Show “Data Error” port：选择量，按文档取值分支
    _v = _get(values, "Show “Data Error” port")
    if _v is None:
        parts.append("添加端口 Data Error，在发生错误时信号为 1 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("添加端口 Data Error，在发生错误时信号为 1 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("添加端口 Data Error，在发生错误时信号为 1 = 'on'")
    else:
        parts.append("添加端口 Data Error，在发生错误时信号为 1 = " + _one(_v))
    # Show packet timestamp port：选择量，按文档取值分支
    _v = _get(values, "Show packet timestamp port")
    if _v is None:
        parts.append("添加端口 Timestamp，用于输出 CAN 消息时间戳 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("添加端口 Timestamp，用于输出 CAN 消息时间戳 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("添加端口 Timestamp，用于输出 CAN 消息时间戳 = 'on'")
    else:
        parts.append("添加端口 Timestamp，用于输出 CAN 消息时间戳 = " + _one(_v))

