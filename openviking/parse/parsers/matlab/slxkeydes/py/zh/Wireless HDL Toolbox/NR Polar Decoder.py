# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Wireless HDL Toolbox/Error Detection and Correction/NR_Polar_Decoder.md
"""块描述：NR Polar Decoder（Wireless HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "NR Polar Decoder"
TITLE = "NR Polar Decoder"
TOOLBOX = "Wireless HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Wireless HDL Toolbox/Error Detection and Correction/NR_Polar_Decoder.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "根据 5G NR 标准执行极化解码"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "NR Polar Decoder 模块实现具有便于硬件实现的控制信号的流式极化解码器。5G NR 标准使用极化码对 DCI、UCI 和 BCH 传输信道进行信道编码。 您必须指定链路方向，因为 5G NR 标准为下行和上行消息定义的编码方案不同。下行消息采用交织进行编码，并使用 24 位的 CRC 长度。上行消息不使用交织，并使用 6 或 11 的 CRC 长度。 该模块实现 CRC 辅助的连续取消列表解码器。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "输入样本 scalar"),
    ("ctrl", "input", "伴随样本流的控制信号 samplecontrol bus"),
    ("K", "input", "信息块的长度（以位为单位） positive integer"),
    ("E", "input", "速率匹配后的输出长度（以位为单位） scalar positive integer"),
    ("RNTI", "input", "目标 RNTI 16-bit unsigned integer"),
    ("data", "output", "解码后的数据位 scalar"),
    ("ctrl", "output", "伴随样本流的控制信号 samplecontrol bus"),
    ("err", "output", "CRC 结果 scalar"),
    ("nextFrame", "output", "准备好接受新输入 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Link direction", "Link direction", "5G NR 链路方向", "choice", "Downlink"),
    ("List length", "List length", "解码路径数", "choice", "2"),
    ("Configuration source", "Configuration source", "K 和 E 的来源", "choice", "Property"),
    ("Message length (K)", "Message length (K)", "信息块的长度（以位为单位）", "value", "56"),
    ("Rate-matched length (E)", "Rate-matched length (E)", "速率匹配后的输出长度（以位为单位）", "value", "864"),
    ("Full checksum mismatch", "Full checksum mismatch", "返回最终解码阶段的校验和", "toggle", "off"),
    ("Enable target RNTI port", "Enable target RNTI port", "用于指定目标 RNTI 值的可选端口", "toggle", "off"),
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
    # Link direction：选择量，按文档取值分支
    _v = _get(values, "Link direction")
    if _v is None:
        parts.append("5G NR 链路方向 = Downlink")
    elif _same(_v, "Downlink"):
        parts.append("5G NR 链路方向 = Downlink")
    elif _same(_v, "Uplink"):
        parts.append("5G NR 链路方向 = Uplink")
    else:
        parts.append("5G NR 链路方向 = " + _one(_v))
    # List length：选择量，按文档取值分支
    _v = _get(values, "List length")
    if _v is None:
        parts.append("解码路径数 = 2")
    elif _same(_v, "2"):
        parts.append("解码路径数 = 2")
    elif _same(_v, "4"):
        parts.append("解码路径数 = 4")
    elif _same(_v, "8"):
        parts.append("解码路径数 = 8")
    else:
        parts.append("解码路径数 = " + _one(_v))
    # Configuration source：选择量，按文档取值分支
    _v = _get(values, "Configuration source")
    if _v is None:
        parts.append("K 和 E 的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("K 和 E 的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("K 和 E 的来源 = Input port")
    else:
        parts.append("K 和 E 的来源 = " + _one(_v))
    # Message length (K)：要填值或数据，取实例值或占位符
    _v = _get(values, "Message length (K)")
    if _v in (None, ''):
        parts.append("信息块的长度（以位为单位） = 56")
    else:
        parts.append("信息块的长度（以位为单位） = " + _one(_v))
    # Rate-matched length (E)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rate-matched length (E)")
    if _v in (None, ''):
        parts.append("速率匹配后的输出长度（以位为单位） = 864")
    else:
        parts.append("速率匹配后的输出长度（以位为单位） = " + _one(_v))
    # Full checksum mismatch：开关量，if/else 分支
    _v = _get(values, "Full checksum mismatch")
    if _v is None:
        parts.append("返回最终解码阶段的校验和 = 关")
    elif _on(_v):
        parts.append("返回最终解码阶段的校验和 = 开")
    else:
        parts.append("返回最终解码阶段的校验和 = 关")
    # Enable target RNTI port：开关量，if/else 分支
    _v = _get(values, "Enable target RNTI port")
    if _v is None:
        parts.append("用于指定目标 RNTI 值的可选端口 = 关")
    elif _on(_v):
        parts.append("用于指定目标 RNTI 值的可选端口 = 开")
    else:
        parts.append("用于指定目标 RNTI 值的可选端口 = 关")

