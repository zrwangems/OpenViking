# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Wireless HDL Toolbox/Error Detection and Correction/LDPC_Decoder.md
"""块描述：LDPC Decoder（Wireless HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "LDPC Decoder"
TITLE = "LDPC Decoder"
TOOLBOX = "Wireless HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Wireless HDL Toolbox/Error Detection and Correction/LDPC_Decoder.md",
    "Communications Toolbox/Error Detection and Correction/Block/LDPC_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "解码准循环低密度奇偶校验码"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "LDPC Decoder 模块实现准循环低密度奇偶校验 (QC-LDPC) 解码器，具有便于硬件实现的控制信号。该模块接受对数似然比 (LLR) 值和控制信号流，并输出解码比特、控制信号流以及指示模块是否已准备好接受新输入的信号。 该模块提供选项，可使用归一化最小和近似算法或最小和近似算法实现分层置信传播。LDPC Decoder 模块支持具有指定奇偶校验矩阵和块大小的标量和 N 元素列向量输入。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "输入 LLR 值 scalar | column vector"),
    ("ctrl", "input", "伴随样本流的控制信号 samplecontrol bus"),
    ("iter", "input", "迭代次数 scalar"),
    ("data", "output", "解码数据比特 scalar | column vector"),
    ("ctrl", "output", "伴随样本流的控制信号 samplecontrol bus"),
    ("actIter", "output", "实际迭代次数 scalar"),
    ("parityCheck", "output", "奇偶校验状态指示 scalar"),
    ("nextFrame", "output", "准备好接受新输入 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Parity-check matrix", "Parity-check matrix", "QC-LDPC 矩阵", "value", "[5 14 12 1 2 37 45 26 24 0 3 -1 34 7 46 10 -1 -1 -1 -1; 0 35 1 26 0 10 16 16 34 4 2 23 0 51 -1 49 20 -1 -1 -1; 12 28 22 46 3 16 51 2 25 29 19 18 52 -1 37 -1 34 39 -1 -1; 0 51 16 31 13 39 27 33 8 27 53 13 -1 52 33 -1 -1 38 7 -1; 36 6 3 51 4 19 4 45 48 9 -1 11 22 23 43 -1 -1 -1 14 1]"),
    ("Block size", "Block size", "块大小", "value", "56"),
    ("Algorithm", "Algorithm", "算法类型", "choice", "Min-sum"),
    ("Scaling factor", "Scaling factor", "缩放因子", "value", "0.75"),
    ("Decoding termination criteria", "Decoding termination criteria", "终止条件", "choice", "Max"),
    ("Source for number of iterations", "Source for number of iterations", "迭代次数的来源选择", "choice", "Property"),
    ("Number of iterations", "Number of iterations", "迭代次数", "value", "8"),
    ("Maximum number of iterations", "Maximum number of iterations", "最大迭代次数", "value", "8"),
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
    # Parity-check matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Parity-check matrix")
    if _v in (None, ''):
        parts.append("QC-LDPC 矩阵 = [5 14 12 1 2 37 45 26 24 0 3 -1 34 7 46 10 -1 -1 -1 -1; 0 35 1 26 0 10 16 16 34 4 2 23 0 51 -1 49 20 -1 -1 -1; 12 28 22 46 3 16 51 2 25 29 19 18 52 -1 37 -1 34 39 -1 -1; 0 51 16 31 13 39 27 33 8 27 53 13 -1 52 33 -1 -1 38 7 -1; 36 6 3 51 4 19 4 45 48 9 -1 11 22 23 43 -1 -1 -1 14 1]")
    else:
        parts.append("QC-LDPC 矩阵 = " + _one(_v))
    # Block size：要填值或数据，取实例值或占位符
    _v = _get(values, "Block size")
    if _v in (None, ''):
        parts.append("块大小 = 56")
    else:
        parts.append("块大小 = " + _one(_v))
    # Algorithm：选择量，按文档取值分支
    _v = _get(values, "Algorithm")
    if _v is None:
        parts.append("算法类型 = Min-sum")
    elif _same(_v, "Min-sum"):
        parts.append("算法类型 = Min-sum")
    elif _same(_v, "Normalized min-sum"):
        parts.append("算法类型 = Normalized min-sum")
    else:
        parts.append("算法类型 = " + _one(_v))
    # Scaling factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Scaling factor")
    if _v in (None, ''):
        parts.append("缩放因子 = 0.75")
    else:
        parts.append("缩放因子 = " + _one(_v))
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
        parts.append("迭代次数 = 8")
    else:
        parts.append("迭代次数 = " + _one(_v))
    # Maximum number of iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of iterations")
    if _v in (None, ''):
        parts.append("最大迭代次数 = 8")
    else:
        parts.append("最大迭代次数 = " + _one(_v))
    # Enable parity check output port：开关量，if/else 分支
    _v = _get(values, "Enable parity check output port")
    if _v is None:
        parts.append("奇偶校验状态 = 关")
    elif _on(_v):
        parts.append("奇偶校验状态 = 开")
    else:
        parts.append("奇偶校验状态 = 关")

