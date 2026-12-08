# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox/Modulation/Digital Baseband Modulation/APSK/M_APSK_Demodulator_Baseband.md
"""块描述：M-APSK Demodulator Baseband（Communications Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "M-APSK Demodulator Baseband"
TITLE = "M-APSK Demodulator Baseband"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox/Modulation/Digital Baseband Modulation/APSK/M_APSK_Demodulator_Baseband.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "M 进制振幅相移键控 (APSK) 解调"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "M-APSK Demodulator Baseband 模块对 M 进制振幅相移键控 (APSK) 已调信号的基带表示进行解调。M 是 M-APSK 的调制阶数。有关 M-APSK 解调的说明，请参阅 APSK 硬解调和 APSK 软解调。 注意 M-APSK Demodulator Baseband 专门适用于多环 PSK 星座。对于单环 PSK 星座，请使用 M-PSK Demodulator Baseband。 此图标显示启用了所有端口的模块："

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "APSK 已调信号 scalar | vector | matrix"),
    ("Var", "input", "噪声方差 positive scalar | vector of positive values"),
    ("Out", "output", "解调信号 scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Constellation points per circle", "Constellation points per circle", "每个 PSK 环的星座点数", "value", "[4,12]"),
    ("Radius of each circle", "Radius of each circle", "每个 PSK 环的半径", "value", "[0.5,1]"),
    ("Phase offset of each circle (rad)", "Phase offset of each circle (rad)", "每个 PSK 环的相位偏移", "value", "[pi/4,pi/12]"),
    ("Symbol mapping", "Symbol mapping", "符号映射", "choice", "Auto"),
    ("Custom symbol mapping", "Custom symbol mapping", "Custom symbol mapping", "value", "[0,4,12,8,1,3,2,6,7,5,13,15,14,10,11,9]"),
    ("Output type", "Output type", "输出类型", "value", None),
    ("Decision type", "Decision type", "解调判决类型", "choice", "Hard decision"),
    ("Noise variance source", "Noise variance source", "噪声方差源", "choice", "Property"),
    ("Noise variance", "Noise variance", "噪声方差", "value", "1"),
    ("Output data type", "Output data type", "输出数据类型", "choice", "double"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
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
    # Constellation points per circle：要填值或数据，取实例值或占位符
    _v = _get(values, "Constellation points per circle")
    if _v in (None, ''):
        parts.append("每个 PSK 环的星座点数 = [4,12]")
    else:
        parts.append("每个 PSK 环的星座点数 = " + _one(_v))
    # Radius of each circle：要填值或数据，取实例值或占位符
    _v = _get(values, "Radius of each circle")
    if _v in (None, ''):
        parts.append("每个 PSK 环的半径 = [0.5,1]")
    else:
        parts.append("每个 PSK 环的半径 = " + _one(_v))
    # Phase offset of each circle (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase offset of each circle (rad)")
    if _v in (None, ''):
        parts.append("每个 PSK 环的相位偏移 = [pi/4,pi/12]")
    else:
        parts.append("每个 PSK 环的相位偏移 = " + _one(_v))
    # Symbol mapping：选择量，按文档取值分支
    _v = _get(values, "Symbol mapping")
    if _v is None:
        parts.append("符号映射 = Auto")
    elif _same(_v, "Auto"):
        parts.append("符号映射 = Auto")
    elif _same(_v, "Contourwise-gray"):
        parts.append("符号映射 = Contourwise-gray")
    elif _same(_v, "Gray"):
        parts.append("符号映射 = Gray")
    elif _same(_v, "User-defined"):
        parts.append("符号映射 = User-defined")
    else:
        parts.append("符号映射 = " + _one(_v))
    # Custom symbol mapping：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom symbol mapping")
    if _v in (None, ''):
        parts.append("Custom symbol mapping = [0,4,12,8,1,3,2,6,7,5,13,15,14,10,11,9]")
    else:
        parts.append("Custom symbol mapping = " + _one(_v))
    # Output type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output type")
    if _v not in (None, ''):
        parts.append("输出类型 = " + _one(_v))
    # Decision type：选择量，按文档取值分支
    _v = _get(values, "Decision type")
    if _v is None:
        parts.append("解调判决类型 = Hard decision")
    elif _same(_v, "Hard decision"):
        parts.append("解调判决类型 = Hard decision")
    elif _same(_v, "Log-likelihood ratio"):
        parts.append("解调判决类型 = Log-likelihood ratio")
    elif _same(_v, "Approximate log-likelihood ratio"):
        parts.append("解调判决类型 = Approximate log-likelihood ratio")
    else:
        parts.append("解调判决类型 = " + _one(_v))
    # Noise variance source：选择量，按文档取值分支
    _v = _get(values, "Noise variance source")
    if _v is None:
        parts.append("噪声方差源 = Property")
    elif _same(_v, "Property"):
        parts.append("噪声方差源 = Property")
    elif _same(_v, "Input port"):
        parts.append("噪声方差源 = Input port")
    else:
        parts.append("噪声方差源 = " + _one(_v))
    # Noise variance：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise variance")
    if _v in (None, ''):
        parts.append("噪声方差 = 1")
    else:
        parts.append("噪声方差 = " + _one(_v))
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("输出数据类型 = double")
    elif _same(_v, "double"):
        parts.append("输出数据类型 = double")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真类型 = Code generation")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))

