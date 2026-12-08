# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/C2802x/SCI_Receive.md
"""块描述：C28x SCI Receive（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "C28x SCI Receive"
TITLE = "SCI Receive"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2802x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/C2803x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/C2805x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/C2806x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/C280x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/C281x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/C2833x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/C2834x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F280013x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F280015x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F28002x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F28003x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F28004x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F2807x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F2837xD/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F2837xS/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F28p55x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F28p65x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F28M35x/C28x/SCI_Receive.md",
    "C2000 Microcontroller Blockset/F28M36x/C28x/SCI_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "通过串行通信接口 (SCI) 从主机接收目标数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "SCI Receive 模块支持处理器与其他异步外设之间的异步串行数字通信。该模块使用指定的 SCI 硬件模块接收标量或向量数据。 每个模块的模型只能包含一个 SCI Receive 模块。C28x 处理器有四个 SCI 模块 - A、B、C 和 D。可用的 SCI 模块数量取决于所选处理器。您可以通过导航到 硬件实现 > Target hardware resources 来配置 SCI 模块。请确认这些设置符合您的应用程序要求。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Length", "input", "从输入端口接收到的数据长度 标量"),
    ("Data", "output", "从串行总线接收的数据 标量 | 向量"),
    ("status", "output", "串口通信状态 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("SCI module", "SCI 模块", "SCI 通信模块", "choice", "A"),
    ("Additional package header", "附加包头", "表示数据开始", "choice", "'S'"),
    ("Additional package terminator", "附加包终止符", "表示数据结尾", "choice", "'E'"),
    ("Number of retries for header receive check", "标头接收检查的重试次数", "自定义标头接收检查的重试次数", "value", "16"),
    ("Data type", "数据类型", "输出数据类型", "value", "uint8"),
    ("Data length option", "数据长度选项", "模块接收的数据长度", "choice", "Length via dialog"),
    ("Data length", "数据长度", "模块接收的数据类型数量", "value", "1"),
    ("Max data length", "最大数据长度", "模块接收的数据类型最大数量", "value", "1"),
    ("Initial output", "初始输出", "模块的默认值输出", "value", "0"),
    ("Action taken when connection times out", "Action taken when connection times out", "连接超时时选择输出类型", "choice", "Output the last received value"),
    ("Output value when connection times out", "Output value when connection times out", "连接超时时，模块的自定义输出值", "value", "0"),
    ("Sample time", "采样时间", "从", "value", "SCI device 0.1"),
    ("Wait until data received", "等待接收到数据", "请等待请求的数据可用", "toggle", "off"),
    ("Timeout", "超时", "模块等待接收数据的时间（以秒为单位）", "value", "inf"),
    ("Output receiving status", "输出接收状态", "串口通信状态", "toggle", "off"),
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
    # SCI 模块：选择量，按文档取值分支
    _v = _get(values, "SCI module")
    if _v is None:
        parts.append("SCI 通信模块 = A")
    elif _same(_v, "A"):
        parts.append("SCI 通信模块 = A")
    elif _same(_v, "B"):
        parts.append("SCI 通信模块 = B")
    elif _same(_v, "C"):
        parts.append("SCI 通信模块 = C")
    elif _same(_v, "D"):
        parts.append("SCI 通信模块 = D")
    else:
        parts.append("SCI 通信模块 = " + _one(_v))
    # 附加包头：选择量，按文档取值分支
    _v = _get(values, "Additional package header")
    if _v is None:
        parts.append("表示数据开始 = 'S'")
    elif _same(_v, "'S'"):
        parts.append("表示数据开始 = 'S'")
    elif _same(_v, "string"):
        parts.append("表示数据开始 = 字符串")
    elif _same(_v, "char"):
        parts.append("表示数据开始 = char")
    elif _same(_v, "number from 0 to 255"):
        parts.append("表示数据开始 = 0 到 255 之间的数字")
    else:
        parts.append("表示数据开始 = " + _one(_v))
    # 附加包终止符：选择量，按文档取值分支
    _v = _get(values, "Additional package terminator")
    if _v is None:
        parts.append("表示数据结尾 = 'E'")
    elif _same(_v, "'E'"):
        parts.append("表示数据结尾 = 'E'")
    elif _same(_v, "string"):
        parts.append("表示数据结尾 = 字符串")
    elif _same(_v, "char"):
        parts.append("表示数据结尾 = char")
    elif _same(_v, "number from 0 to 255"):
        parts.append("表示数据结尾 = 0 到 255 之间的数字")
    else:
        parts.append("表示数据结尾 = " + _one(_v))
    # 标头接收检查的重试次数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of retries for header receive check")
    if _v in (None, ''):
        parts.append("自定义标头接收检查的重试次数 = 16")
    else:
        parts.append("自定义标头接收检查的重试次数 = " + _one(_v))
    # 数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = uint8")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # 数据长度选项：选择量，按文档取值分支
    _v = _get(values, "Data length option")
    if _v is None:
        parts.append("模块接收的数据长度 = Length via dialog")
    elif _same(_v, "Length via dialog"):
        parts.append("模块接收的数据长度 = Length via dialog")
    elif _same(_v, "Length via input port"):
        parts.append("模块接收的数据长度 = Length via input port")
    elif _same(_v, "Variable length"):
        parts.append("模块接收的数据长度 = Variable length")
    else:
        parts.append("模块接收的数据长度 = " + _one(_v))
    # 数据长度：要填值或数据，取实例值或占位符
    _v = _get(values, "Data length")
    if _v in (None, ''):
        parts.append("模块接收的数据类型数量 = 1")
    else:
        parts.append("模块接收的数据类型数量 = " + _one(_v))
    # 最大数据长度：要填值或数据，取实例值或占位符
    _v = _get(values, "Max data length")
    if _v in (None, ''):
        parts.append("模块接收的数据类型最大数量 = 1")
    else:
        parts.append("模块接收的数据类型最大数量 = " + _one(_v))
    # 初始输出：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial output")
    if _v in (None, ''):
        parts.append("模块的默认值输出 = 0")
    else:
        parts.append("模块的默认值输出 = " + _one(_v))
    # Action taken when connection times out：选择量，按文档取值分支
    _v = _get(values, "Action taken when connection times out")
    if _v is None:
        parts.append("连接超时时选择输出类型 = 输出上次收到的值")
    elif _same(_v, "Output the last received value"):
        parts.append("连接超时时选择输出类型 = 输出上次收到的值")
    elif _same(_v, "Output custom value"):
        parts.append("连接超时时选择输出类型 = 输出自定义值")
    else:
        parts.append("连接超时时选择输出类型 = " + _one(_v))
    # Output value when connection times out：要填值或数据，取实例值或占位符
    _v = _get(values, "Output value when connection times out")
    if _v in (None, ''):
        parts.append("连接超时时，模块的自定义输出值 = 0")
    else:
        parts.append("连接超时时，模块的自定义输出值 = " + _one(_v))
    # 采样时间：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("从 = SCI 设备读取数据的频率 0.1")
    else:
        parts.append("从 = " + _one(_v))
    # 等待接收到数据：开关量，if/else 分支
    _v = _get(values, "Wait until data received")
    if _v is None:
        parts.append("请等待请求的数据可用 = 关")
    elif _on(_v):
        parts.append("请等待请求的数据可用 = 开")
    else:
        parts.append("请等待请求的数据可用 = 关")
    # 超时：要填值或数据，取实例值或占位符
    _v = _get(values, "Timeout")
    if _v in (None, ''):
        parts.append("模块等待接收数据的时间（以秒为单位） = inf")
    else:
        parts.append("模块等待接收数据的时间（以秒为单位） = " + _one(_v))
    # 输出接收状态：开关量，if/else 分支
    _v = _get(values, "Output receiving status")
    if _v is None:
        parts.append("串口通信状态 = 关")
    elif _on(_v):
        parts.append("串口通信状态 = 开")
    else:
        parts.append("串口通信状态 = 关")

