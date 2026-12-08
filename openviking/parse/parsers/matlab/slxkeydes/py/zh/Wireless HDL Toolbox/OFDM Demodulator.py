# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Wireless HDL Toolbox/Modulation/OFDM_Demodulator.md
"""块描述：OFDM Demodulator（Wireless HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "OFDM Demodulator"
TITLE = "OFDM Demodulator"
TOOLBOX = "Wireless HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Wireless HDL Toolbox/Modulation/OFDM_Demodulator.md",
    "Communications Toolbox/Modulation/Digital Baseband Modulation/OFDM/OFDM_Demodulator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "解调时域 OFDM 样本并返回用于自定义通信协议的子载波"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "OFDM Demodulator 模块解调时域正交频分复用 (OFDM) 样本，并基于 OFDM 参数输出子载波。该模块支持 5G 新空口 (NR) 标准、长期演进 (LTE) [[1]](ofdmdemodulator.html#mw_7bce9c6c-5ddb-48db-8296-854f83cb224e)、无线局域网 (WLAN 802.11a/g/n/ac) [[2]](ofdmdemodulator.html#mw_8d9eb242-a450-4027-a664-a…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "输入数据 scalar | column vector"),
    ("valid", "input", "指示有效的输入数据 scalar"),
    ("FFTLen", "input", "FFT 长度 scalar"),
    ("CPLen", "input", "循环前缀长度 scalar"),
    ("numLgSc", "input", "OFDM 符号的左侧保护载波数量 scalar"),
    ("numRgSc", "input", "OFDM 符号的右侧保护载波数量 scalar"),
    ("CPFraction", "input", "CP Fraction real positive scalar"),
    ("reset", "input", "清除内部状态 scalar"),
    ("data", "output", "解调后的输出数据 scalar | column vector"),
    ("valid", "output", "指示有效的输出数据 scalar"),
    ("ready", "output", "指示模块已就绪 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("OFDM parameters source", "OFDM parameters source", "OFDM 参数的来源", "choice", "Property"),
    ("Maximum FFT length", "Maximum FFT length", "FFT 长度的最大长度", "choice", "FFT length 64"),
    ("FFT length", "FFT length", "FFT 长度", "choice", "FFT 64"),
    ("Cyclic prefix length", "Cyclic prefix length", "循环前缀长度", "value", "16"),
    ("Number of left guard subcarriers", "Number of left guard subcarriers", "OFDM 符号最左侧的保护频带子载波数量", "value", "OFDM symbol 6"),
    ("Number of right guard subcarriers", "Number of right guard subcarriers", "OFDM 符号最右侧的保护频带子载波数量", "value", "OFDM symbol 5"),
    ("Enable CP fraction", "Enable CP fraction", "CP 小数启用器", "toggle", "off"),
    ("CP fraction source", "CP fraction source", "CP 小数来源类型", "choice", "Property"),
    ("CP fraction", "CP fraction", "要移除的循环前缀百分比", "choice", "0.55"),
    ("Remove DC subcarrier", "Remove DC subcarrier", "排除或包含 DC 子载波", "toggle", "on"),
    ("Enable reset input port", "Enable reset input port", "重置信号", "toggle", "off"),
    ("Divide butterfly outputs by two", "Divide butterfly outputs by two", "将 FFT 蝶形输出除以 2", "toggle", "off"),
    ("Rounding Method", "Rounding Method", "内部定点计算的舍入模式", "choice", "Floor"),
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
    # OFDM parameters source：选择量，按文档取值分支
    _v = _get(values, "OFDM parameters source")
    if _v is None:
        parts.append("OFDM 参数的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("OFDM 参数的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("OFDM 参数的来源 = Input port")
    else:
        parts.append("OFDM 参数的来源 = " + _one(_v))
    # Maximum FFT length：选择量，按文档取值分支
    _v = _get(values, "Maximum FFT length")
    if _v is None:
        parts.append("FFT 长度的最大长度 = 64")
    elif _same(_v, "FFT length 64"):
        parts.append("FFT 长度的最大长度 = 64")
    elif _same(_v, "power of 2 in range from 8 to 65,536"):
        parts.append("FFT 长度的最大长度 = power of 2 in range from 8 to 65,536")
    else:
        parts.append("FFT 长度的最大长度 = " + _one(_v))
    # FFT length：选择量，按文档取值分支
    _v = _get(values, "FFT length")
    if _v is None:
        parts.append("FFT 长度 = 64")
    elif _same(_v, "FFT 64"):
        parts.append("FFT 长度 = 64")
    elif _same(_v, "power of 2 in range from 8 to 65,536"):
        parts.append("FFT 长度 = power of 2 in range from 8 to 65,536")
    else:
        parts.append("FFT 长度 = " + _one(_v))
    # Cyclic prefix length：要填值或数据，取实例值或占位符
    _v = _get(values, "Cyclic prefix length")
    if _v in (None, ''):
        parts.append("循环前缀长度 = 16")
    else:
        parts.append("循环前缀长度 = " + _one(_v))
    # Number of left guard subcarriers：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of left guard subcarriers")
    if _v in (None, ''):
        parts.append("OFDM 符号最左侧的保护频带子载波数量 = 6")
    else:
        parts.append("OFDM 符号最左侧的保护频带子载波数量 = " + _one(_v))
    # Number of right guard subcarriers：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of right guard subcarriers")
    if _v in (None, ''):
        parts.append("OFDM 符号最右侧的保护频带子载波数量 = 5")
    else:
        parts.append("OFDM 符号最右侧的保护频带子载波数量 = " + _one(_v))
    # Enable CP fraction：开关量，if/else 分支
    _v = _get(values, "Enable CP fraction")
    if _v is None:
        parts.append("CP 小数启用器 = 关")
    elif _on(_v):
        parts.append("CP 小数启用器 = 开")
    else:
        parts.append("CP 小数启用器 = 关")
    # CP fraction source：选择量，按文档取值分支
    _v = _get(values, "CP fraction source")
    if _v is None:
        parts.append("CP 小数来源类型 = Property")
    elif _same(_v, "Property"):
        parts.append("CP 小数来源类型 = Property")
    elif _same(_v, "Input port"):
        parts.append("CP 小数来源类型 = Input port")
    else:
        parts.append("CP 小数来源类型 = " + _one(_v))
    # CP fraction：选择量，按文档取值分支
    _v = _get(values, "CP fraction")
    if _v is None:
        parts.append("要移除的循环前缀百分比 = 0.55")
    elif _same(_v, "0.55"):
        parts.append("要移除的循环前缀百分比 = 0.55")
    elif _same(_v, "range from 0 to 1"):
        parts.append("要移除的循环前缀百分比 = range from 0 to 1")
    else:
        parts.append("要移除的循环前缀百分比 = " + _one(_v))
    # Remove DC subcarrier：开关量，if/else 分支
    _v = _get(values, "Remove DC subcarrier")
    if _v is None:
        parts.append("排除或包含 DC 子载波 = 开")
    elif _on(_v):
        parts.append("排除或包含 DC 子载波 = 开")
    else:
        parts.append("排除或包含 DC 子载波 = 关")
    # Enable reset input port：开关量，if/else 分支
    _v = _get(values, "Enable reset input port")
    if _v is None:
        parts.append("重置信号 = 关")
    elif _on(_v):
        parts.append("重置信号 = 开")
    else:
        parts.append("重置信号 = 关")
    # Divide butterfly outputs by two：开关量，if/else 分支
    _v = _get(values, "Divide butterfly outputs by two")
    if _v is None:
        parts.append("将 FFT 蝶形输出除以 2 = 关")
    elif _on(_v):
        parts.append("将 FFT 蝶形输出除以 2 = 开")
    else:
        parts.append("将 FFT 蝶形输出除以 2 = 关")
    # Rounding Method：选择量，按文档取值分支
    _v = _get(values, "Rounding Method")
    if _v is None:
        parts.append("内部定点计算的舍入模式 = Floor")
    elif _same(_v, "Floor"):
        parts.append("内部定点计算的舍入模式 = Floor")
    elif _same(_v, "Ceiling"):
        parts.append("内部定点计算的舍入模式 = Ceiling")
    elif _same(_v, "Convergent"):
        parts.append("内部定点计算的舍入模式 = Convergent")
    elif _same(_v, "Nearest"):
        parts.append("内部定点计算的舍入模式 = Nearest")
    elif _same(_v, "Round"):
        parts.append("内部定点计算的舍入模式 = Round")
    elif _same(_v, "Zero"):
        parts.append("内部定点计算的舍入模式 = Zero")
    else:
        parts.append("内部定点计算的舍入模式 = " + _one(_v))

