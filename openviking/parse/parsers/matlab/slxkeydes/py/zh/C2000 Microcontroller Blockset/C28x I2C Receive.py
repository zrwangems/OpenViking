# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/C2802x/I2C_Receive.md
"""块描述：C28x I2C Receive（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "C28x I2C Receive"
TITLE = "I2C Receive"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2802x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/C2803x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/C2805x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/C2806x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/C280x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/C2833x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/C2834x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F280013x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F280015x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F28002x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F28003x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F28004x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F2807x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F2837xD/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F2837xS/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F28p55x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F28p65x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F28M35x/C28x/I2C_Receive.md",
    "C2000 Microcontroller Blockset/F28M36x/C28x/I2C_Receive.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "配置集成电路间通信 (I2C) 模块以从 I2C 总线接收数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "I2C Receive 模块配置集成电路间 (I2C) 模块，使其能够从双线 I2C 串行总线接收数据。I2C Receive 模块支持处理器与外部外设或其他控制器之间的 I2C 总线通信。该模块既可以运行在外设模式下，也可以运行在控制器模式下。 当 I2C 模块配置为控制器时，该模块会从外围设备接收数据。当 I2C 模块配置为外设时，该模块会从控制器接收数据。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("SAR", "input", "外设地址寄存器值 标量"),
    ("RD", "output", "从 I2C 总线接收的数据 标量 | 向量"),
    ("status", "output", "I2C 通信状态 标量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Module", "模块", "通信模块", "choice", "I2C_A"),
    ("Addressing format", "寻址格式", "通信地址格式 7", "choice", "addressing"),
    ("Peripheral address source", "外设地址源", "I2C 外设的外设地址源", "choice", "Specify via dialog"),
    ("Peripheral address register", "外设地址寄存器", "外设地址寄存器值", "value", "80"),
    ("Bit count", "位计数", "通信比特计数", "value", "8"),
    ("Read data length", "读取的数据长度", "接收的数据长度", "value", "1"),
    ("Initial output", "初始输出", "I2C 节点输出对模型的价值", "value", "I2C node output to model 0"),
    ("Set NACK bit", "设置 NACK 位", "I2C 应答周期中的 NACK 位", "toggle", "off"),
    ("Enable stop condition", "启用停止条件", "停止消息发送到 I2C Transmit 模块", "toggle", "off"),
    ("Output receiving status", "输出接收状态", "指示 I2C Receive 模块何时接收到消息", "toggle", "off"),
    ("Sample time", "采样时间", "从", "value", "I2C device 0.001"),
    ("Data type", "数据类型", "数据向量中的数据类型", "choice", "int8"),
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
        parts.append("通信模块 = I2C_A")
    elif _same(_v, "I2C_A"):
        parts.append("通信模块 = I2C_A")
    elif _same(_v, "I2C_B"):
        parts.append("通信模块 = I2C_B")
    else:
        parts.append("通信模块 = " + _one(_v))
    # 寻址格式：选择量，按文档取值分支
    _v = _get(values, "Addressing format")
    if _v is None:
        parts.append("通信地址格式 7 = 位寻址")
    elif _same(_v, "addressing"):
        parts.append("通信地址格式 7 = 位寻址")
    elif _same(_v, "10–Bit addressing"):
        parts.append("通信地址格式 7 = 10 位寻址")
    elif _same(_v, "Free data format"):
        parts.append("通信地址格式 7 = 自由数据格式")
    else:
        parts.append("通信地址格式 7 = " + _one(_v))
    # 外设地址源：选择量，按文档取值分支
    _v = _get(values, "Peripheral address source")
    if _v is None:
        parts.append("I2C 外设的外设地址源 = 通过对话框指定")
    elif _same(_v, "Specify via dialog"):
        parts.append("I2C 外设的外设地址源 = 通过对话框指定")
    elif _same(_v, "Input port"):
        parts.append("I2C 外设的外设地址源 = 输入端口")
    else:
        parts.append("I2C 外设的外设地址源 = " + _one(_v))
    # 外设地址寄存器：要填值或数据，取实例值或占位符
    _v = _get(values, "Peripheral address register")
    if _v in (None, ''):
        parts.append("外设地址寄存器值 = 80")
    else:
        parts.append("外设地址寄存器值 = " + _one(_v))
    # 位计数：要填值或数据，取实例值或占位符
    _v = _get(values, "Bit count")
    if _v in (None, ''):
        parts.append("通信比特计数 = 8")
    else:
        parts.append("通信比特计数 = " + _one(_v))
    # 读取的数据长度：要填值或数据，取实例值或占位符
    _v = _get(values, "Read data length")
    if _v in (None, ''):
        parts.append("接收的数据长度 = 1")
    else:
        parts.append("接收的数据长度 = " + _one(_v))
    # 初始输出：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial output")
    if _v in (None, ''):
        parts.append("I2C 节点输出对模型的价值 = 0")
    else:
        parts.append("I2C 节点输出对模型的价值 = " + _one(_v))
    # 设置 NACK 位：开关量，if/else 分支
    _v = _get(values, "Set NACK bit")
    if _v is None:
        parts.append("I2C 应答周期中的 NACK 位 = 关")
    elif _on(_v):
        parts.append("I2C 应答周期中的 NACK 位 = 开")
    else:
        parts.append("I2C 应答周期中的 NACK 位 = 关")
    # 启用停止条件：开关量，if/else 分支
    _v = _get(values, "Enable stop condition")
    if _v is None:
        parts.append("停止消息发送到 I2C Transmit 模块 = 关")
    elif _on(_v):
        parts.append("停止消息发送到 I2C Transmit 模块 = 开")
    else:
        parts.append("停止消息发送到 I2C Transmit 模块 = 关")
    # 输出接收状态：开关量，if/else 分支
    _v = _get(values, "Output receiving status")
    if _v is None:
        parts.append("指示 I2C Receive 模块何时接收到消息 = 关")
    elif _on(_v):
        parts.append("指示 I2C Receive 模块何时接收到消息 = 开")
    else:
        parts.append("指示 I2C Receive 模块何时接收到消息 = 关")
    # 采样时间：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("从 = I2C 设备读取数据的频率 0.001")
    else:
        parts.append("从 = " + _one(_v))
    # 数据类型：选择量，按文档取值分支
    _v = _get(values, "Data type")
    if _v is None:
        parts.append("数据向量中的数据类型 = int8")
    elif _same(_v, "int8"):
        parts.append("数据向量中的数据类型 = int8")
    elif _same(_v, "uint8"):
        parts.append("数据向量中的数据类型 = uint8")
    elif _same(_v, "int16"):
        parts.append("数据向量中的数据类型 = int16")
    elif _same(_v, "uint16"):
        parts.append("数据向量中的数据类型 = uint16")
    elif _same(_v, "int32"):
        parts.append("数据向量中的数据类型 = int32")
    elif _same(_v, "uint32"):
        parts.append("数据向量中的数据类型 = uint32")
    else:
        parts.append("数据向量中的数据类型 = " + _one(_v))

