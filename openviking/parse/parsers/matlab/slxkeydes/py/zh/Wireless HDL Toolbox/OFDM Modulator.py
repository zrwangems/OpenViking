# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Wireless HDL Toolbox/Modulation/OFDM_Modulator.md
"""块描述：OFDM Modulator（Wireless HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "OFDM Modulator"
TITLE = "OFDM Modulator"
TOOLBOX = "Wireless HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Wireless HDL Toolbox/Modulation/OFDM_Modulator.md",
    "Communications Toolbox/Modulation/Digital Baseband Modulation/OFDM/OFDM_Modulator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "为自定义通信协议将频域 OFDM 子载波调制为时域样本"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "OFDM Modulator 模块基于 OFDM 参数将频域正交频分复用 (OFDM) 子载波调制为时域样本。该模块支持 5G 新空口 (NR) 标准、长期演进 (LTE) [[1]](ofdmmodulator.html#mw_339f26a9-e625-433e-8177-0fb780a9ecbe)、无线局域网 (WLAN 802.11a/g/n/ac) [[2]](ofdmmodulator.html#mw_edc67537-00c1-498d-b8ad-f527354…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("data", "input", "输入数据 scalar | column vector"),
    ("valid", "input", "指示有效的输入数据 scalar"),
    ("FFTLen", "input", "FFT 长度 scalar"),
    ("CPLen", "input", "循环前缀长度 scalar"),
    ("numLgSc", "input", "OFDM 符号的左侧保护载波数量 scalar"),
    ("numRgSc", "input", "OFDM 符号的右侧保护载波数量 scalar"),
    ("reset", "input", "清除内部状态 scalar"),
    ("winLen", "input", "窗长度 scalar"),
    ("data", "output", "调制输出数据 scalar | column vector"),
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
    ("Insert DC Null", "Insert DC Null", "插入 DC 空位的选项", "toggle", "on"),
    ("Enable reset input port", "Enable reset input port", "重置信号", "toggle", "off"),
    ("Windowing", "Windowing", "频谱增长降低", "toggle", "off"),
    ("Window length", "Window length", "窗长度", "value", "4"),
    ("Maximum window length", "Maximum window length", "窗的最大长度", "value", "8"),
    ("Divide butterfly outputs by two", "Divide butterfly outputs by two", "将 FFT 蝶形输出除以 2", "toggle", "on"),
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
    elif _same(_v, "power of 2 in range from 8 to 65, 536"):
        parts.append("FFT 长度 = power of 2 in range from 8 to 65, 536")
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
    # Insert DC Null：开关量，if/else 分支
    _v = _get(values, "Insert DC Null")
    if _v is None:
        parts.append("插入 DC 空位的选项 = 开")
    elif _on(_v):
        parts.append("插入 DC 空位的选项 = 开")
    else:
        parts.append("插入 DC 空位的选项 = 关")
    # Enable reset input port：开关量，if/else 分支
    _v = _get(values, "Enable reset input port")
    if _v is None:
        parts.append("重置信号 = 关")
    elif _on(_v):
        parts.append("重置信号 = 开")
    else:
        parts.append("重置信号 = 关")
    # Windowing：开关量，if/else 分支
    _v = _get(values, "Windowing")
    if _v is None:
        parts.append("频谱增长降低 = 关")
    elif _on(_v):
        parts.append("频谱增长降低 = 开")
    else:
        parts.append("频谱增长降低 = 关")
    # Window length：要填值或数据，取实例值或占位符
    _v = _get(values, "Window length")
    if _v in (None, ''):
        parts.append("窗长度 = 4")
    else:
        parts.append("窗长度 = " + _one(_v))
    # Maximum window length：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum window length")
    if _v in (None, ''):
        parts.append("窗的最大长度 = 8")
    else:
        parts.append("窗的最大长度 = " + _one(_v))
    # Divide butterfly outputs by two：开关量，if/else 分支
    _v = _get(values, "Divide butterfly outputs by two")
    if _v is None:
        parts.append("将 FFT 蝶形输出除以 2 = 开")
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

