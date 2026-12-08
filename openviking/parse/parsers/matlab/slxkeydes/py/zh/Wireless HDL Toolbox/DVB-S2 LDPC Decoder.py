# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Wireless HDL Toolbox/Error Detection and Correction/DVB_S2_LDPC_Decoder.md
"""块描述：DVB-S2 LDPC Decoder（Wireless HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "DVB-S2 LDPC Decoder"
TITLE = "DVB-S2 LDPC Decoder"
TOOLBOX = "Wireless HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Wireless HDL Toolbox/Error Detection and Correction/DVB_S2_LDPC_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "根据 DVB-S2 标准解码 LDPC 码"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "DVB-S2 LDPC Decoder 模块使用分层置信传播并采用最小和近似与归一化最小和近似算法来实现低密度奇偶校验 (LDPC) 解码器，以根据数字视频广播卫星第二代 (DVB-S2) 标准解码 LDPC 码。该模块接受对数似然比 (LLR) 值、控制信号流、帧类型和码率作为输入，并输出解码比特、控制信号流以及指示模块何时准备好接受新输入的信号。 DVB-S2 LDPC Decoder 模块支持提前终止，有助于在高信噪比 (SNR) 条件下提高解码性能和收敛速度。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "LLR 值 scalar | column vector (since R2025a)"),
    ("ctrl", "input", "伴随样本流的控制信号 samplecontrol bus"),
    ("frameType", "input", "FEC 帧类型 scalar"),
    ("codeRateIdx", "input", "码率索引 integer"),
    ("iter", "input", "迭代次数 scalar"),
    ("scalingFactorIdx", "input", "缩放因子索引 scalar"),
    ("data", "output", "解码比特 scalar | column vector (since R2025a)"),
    ("ctrl", "output", "伴随样本流的控制信号 samplecontrol bus"),
    ("nextFrame", "output", "模块就绪指示 scalar"),
    ("parityCheck", "output", "奇偶校验状态指示 scalar"),
    ("actIter", "output", "实际迭代次数 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("FEC frame source", "FEC frame source", "FEC 帧来源", "choice", "Input port"),
    ("FEC frame type", "FEC frame type", "FEC 帧类型", "choice", "Normal"),
    ("Parallelism level", "Parallelism level", "并行度级别", "choice", "45"),
    ("Code rate source", "Code rate source", "码率来源", "choice", "Property"),
    ("Code rate", "Code rate", "码率", "value", "1/4"),
    ("Algorithm", "Algorithm", "LDPC 解码算法", "choice", "Min-sum"),
    ("Source for scaling factor", "Source for scaling factor", "缩放因子来源", "choice", "Property"),
    ("Scaling factor", "Scaling factor", "归一化最小和解码的缩放因子", "value", "0.75"),
    ("Decoding termination criteria", "Decoding termination criteria", "终止条件", "choice", "Max"),
    ("Source for number of iterations", "Source for number of iterations", "迭代次数的来源选择", "choice", "Property"),
    ("Number of iterations", "Number of iterations", "解码迭代次数", "value", "8"),
    ("Maximum number of iterations", "Maximum number of iterations", "最大解码迭代次数", "value", "8"),
    ("Enable parity check output port", "Enable parity check output port", "奇偶校验状态", "toggle", "off"),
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
    # FEC frame source：选择量，按文档取值分支
    _v = _get(values, "FEC frame source")
    if _v is None:
        parts.append("FEC 帧来源 = Input port")
    elif _same(_v, "Input port"):
        parts.append("FEC 帧来源 = Input port")
    elif _same(_v, "Property"):
        parts.append("FEC 帧来源 = Property")
    else:
        parts.append("FEC 帧来源 = " + _one(_v))
    # FEC frame type：选择量，按文档取值分支
    _v = _get(values, "FEC frame type")
    if _v is None:
        parts.append("FEC 帧类型 = Normal")
    elif _same(_v, "Normal"):
        parts.append("FEC 帧类型 = Normal")
    elif _same(_v, "Short"):
        parts.append("FEC 帧类型 = Short")
    else:
        parts.append("FEC 帧类型 = " + _one(_v))
    # Parallelism level：选择量，按文档取值分支
    _v = _get(values, "Parallelism level")
    if _v is None:
        parts.append("并行度级别 = 45")
    elif _same(_v, "45"):
        parts.append("并行度级别 = 45")
    elif _same(_v, "180"):
        parts.append("并行度级别 = 180")
    else:
        parts.append("并行度级别 = " + _one(_v))
    # Code rate source：选择量，按文档取值分支
    _v = _get(values, "Code rate source")
    if _v is None:
        parts.append("码率来源 = Property")
    elif _same(_v, "Property"):
        parts.append("码率来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("码率来源 = Input port")
    else:
        parts.append("码率来源 = " + _one(_v))
    # Code rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Code rate")
    if _v in (None, ''):
        parts.append("码率 = 1/4")
    else:
        parts.append("码率 = " + _one(_v))
    # Algorithm：选择量，按文档取值分支
    _v = _get(values, "Algorithm")
    if _v is None:
        parts.append("LDPC 解码算法 = Min-sum")
    elif _same(_v, "Min-sum"):
        parts.append("LDPC 解码算法 = Min-sum")
    elif _same(_v, "Normalized min-sum"):
        parts.append("LDPC 解码算法 = Normalized min-sum")
    else:
        parts.append("LDPC 解码算法 = " + _one(_v))
    # Source for scaling factor：选择量，按文档取值分支
    _v = _get(values, "Source for scaling factor")
    if _v is None:
        parts.append("缩放因子来源 = Property")
    elif _same(_v, "Property"):
        parts.append("缩放因子来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("缩放因子来源 = Input port")
    else:
        parts.append("缩放因子来源 = " + _one(_v))
    # Scaling factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Scaling factor")
    if _v in (None, ''):
        parts.append("归一化最小和解码的缩放因子 = 0.75")
    else:
        parts.append("归一化最小和解码的缩放因子 = " + _one(_v))
    # Decoding termination criteria：选择量，按文档取值分支
    _v = _get(values, "Decoding termination criteria")
    if _v is None:
        parts.append("终止条件 = Max")
    elif _same(_v, "Max"):
        parts.append("终止条件 = Max")
    elif _same(_v, "Early"):
        parts.append("终止条件 = Early")
    else:
        parts.append("终止条件 = " + _one(_v))
    # Source for number of iterations：选择量，按文档取值分支
    _v = _get(values, "Source for number of iterations")
    if _v is None:
        parts.append("迭代次数的来源选择 = Property")
    elif _same(_v, "Property"):
        parts.append("迭代次数的来源选择 = Property")
    elif _same(_v, "Input port"):
        parts.append("迭代次数的来源选择 = Input port")
    else:
        parts.append("迭代次数的来源选择 = " + _one(_v))
    # Number of iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of iterations")
    if _v in (None, ''):
        parts.append("解码迭代次数 = 8")
    else:
        parts.append("解码迭代次数 = " + _one(_v))
    # Maximum number of iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of iterations")
    if _v in (None, ''):
        parts.append("最大解码迭代次数 = 8")
    else:
        parts.append("最大解码迭代次数 = " + _one(_v))
    # Enable parity check output port：开关量，if/else 分支
    _v = _get(values, "Enable parity check output port")
    if _v is None:
        parts.append("奇偶校验状态 = 关")
    elif _on(_v):
        parts.append("奇偶校验状态 = 开")
    else:
        parts.append("奇偶校验状态 = 关")

