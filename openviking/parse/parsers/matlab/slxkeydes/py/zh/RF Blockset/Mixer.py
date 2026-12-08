# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Circuit Envelope/Elements/Mixer.md
"""块描述：Mixer（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Mixer"
TITLE = "Mixer"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Circuit Envelope/Elements/Mixer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在 RF 系统中对混频器建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Mixer 模块执行信号频率转换和非线性放大。 对于给定的 RF 输入信号 *V*RF = *A*RFcos(*ω*RFt) 以及 LO 输入信号 *V*LO = *A*cLOcos(*ω*LOt)，混频器将输入端口处的信号相乘： VinVLO=Aincos(ωint)ALOcos(ωLOt)=AinALO2cos[(ωin+ωLO)t]+AinALO2cos[(ωin−ωLO)t] 此混频将 RF 信号的频率转换为 ωRF + ωLO 和 ωRF – ωLO…"

# 端口：(名称, 方向, 说明)
PORTS = (
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Source of conversion gain", "Source of conversion gain", "转换增益的源参数", "choice", "Available power gain"),
    ("Available power gain", "Available power gain", "混频器的线性增益 0", "value", "dB"),
    ("Open circuit voltage gain", "Open circuit voltage gain", "开路电压增益 0", "value", "dB"),
    ("Polynomial coefficients", "Polynomial coefficients", "多项式阶数", "value", "[0 1]"),
    ("Input impedance (Ohm)", "Input impedance (Ohm)", "混频器的输入阻抗", "value", "50"),
    ("Output impedance (Ohm)", "Output impedance (Ohm)", "混频器的输出阻抗", "value", "50"),
    ("LO impedance (Ohm)", "LO impedance (Ohm)", "混频器", "value", "LO port of mixer inf"),
    ("Noise figure (dB)", "Noise figure (dB)", "混频器的单边带", "value", "IEEE noise figure of mixer 0 dB"),
    ("Ground and hide negative terminals", "Ground and hide negative terminals", "RF 电路端子接地", "toggle", "on"),
    ("Nonlinear polynomial type", "Nonlinear polynomial type", "多项式非线性", "choice", "Even and odd order"),
    ("Intercept points convention", "Intercept points convention", "截点约定", "choice", "Output"),
    ("IP2", "IP2", "二阶截点 inf", "value", "dBm"),
    ("IP3", "IP3", "三阶截点 inf", "value", "dBm"),
    ("1-dB gain compression power", "1-dB gain compression power", "1-dB gain compression power inf", "value", "dBm"),
    ("Output saturation power", "Output saturation power", "Output saturation power inf", "value", "dBm"),
    ("Gain compression at saturation", "Gain compression at saturation", "Gain compression at saturation inf", "value", "dBm"),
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
    # Source of conversion gain：选择量，按文档取值分支
    _v = _get(values, "Source of conversion gain")
    if _v is None:
        parts.append("转换增益的源参数 = Available power gain")
    elif _same(_v, "Available power gain"):
        parts.append("转换增益的源参数 = Available power gain")
    elif _same(_v, "Open circuit voltage gain"):
        parts.append("转换增益的源参数 = Open circuit voltage gain")
    elif _same(_v, "Polynomial coefficients"):
        parts.append("转换增益的源参数 = Polynomial coefficients")
    else:
        parts.append("转换增益的源参数 = " + _one(_v))
    # Available power gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Available power gain")
    if _v in (None, ''):
        parts.append("混频器的线性增益 0 = dB")
    else:
        parts.append("混频器的线性增益 0 = " + _one(_v))
    # Open circuit voltage gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Open circuit voltage gain")
    if _v in (None, ''):
        parts.append("开路电压增益 0 = dB")
    else:
        parts.append("开路电压增益 0 = " + _one(_v))
    # Polynomial coefficients：要填值或数据，取实例值或占位符
    _v = _get(values, "Polynomial coefficients")
    if _v in (None, ''):
        parts.append("多项式阶数 = [0 1]")
    else:
        parts.append("多项式阶数 = " + _one(_v))
    # Input impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input impedance (Ohm)")
    if _v in (None, ''):
        parts.append("混频器的输入阻抗 = 50")
    else:
        parts.append("混频器的输入阻抗 = " + _one(_v))
    # Output impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output impedance (Ohm)")
    if _v in (None, ''):
        parts.append("混频器的输出阻抗 = 50")
    else:
        parts.append("混频器的输出阻抗 = " + _one(_v))
    # LO impedance (Ohm)：要填值或数据，取实例值或占位符
    _v = _get(values, "LO impedance (Ohm)")
    if _v in (None, ''):
        parts.append("混频器 = LO 端口的阻抗 inf")
    else:
        parts.append("混频器 = " + _one(_v))
    # Noise figure (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise figure (dB)")
    if _v in (None, ''):
        parts.append("混频器的单边带 = IEEE 噪声系数 0 dB")
    else:
        parts.append("混频器的单边带 = " + _one(_v))
    # Ground and hide negative terminals：开关量，if/else 分支
    _v = _get(values, "Ground and hide negative terminals")
    if _v is None:
        parts.append("RF 电路端子接地 = 开")
    elif _on(_v):
        parts.append("RF 电路端子接地 = 开")
    else:
        parts.append("RF 电路端子接地 = 关")
    # Nonlinear polynomial type：选择量，按文档取值分支
    _v = _get(values, "Nonlinear polynomial type")
    if _v is None:
        parts.append("多项式非线性 = Even and odd order")
    elif _same(_v, "Even and odd order"):
        parts.append("多项式非线性 = Even and odd order")
    elif _same(_v, "Odd order"):
        parts.append("多项式非线性 = Odd order")
    else:
        parts.append("多项式非线性 = " + _one(_v))
    # Intercept points convention：选择量，按文档取值分支
    _v = _get(values, "Intercept points convention")
    if _v is None:
        parts.append("截点约定 = Output")
    elif _same(_v, "Output"):
        parts.append("截点约定 = Output")
    elif _same(_v, "Input"):
        parts.append("截点约定 = Input")
    else:
        parts.append("截点约定 = " + _one(_v))
    # IP2：要填值或数据，取实例值或占位符
    _v = _get(values, "IP2")
    if _v in (None, ''):
        parts.append("二阶截点 inf = dBm")
    else:
        parts.append("二阶截点 inf = " + _one(_v))
    # IP3：要填值或数据，取实例值或占位符
    _v = _get(values, "IP3")
    if _v in (None, ''):
        parts.append("三阶截点 inf = dBm")
    else:
        parts.append("三阶截点 inf = " + _one(_v))
    # 1-dB gain compression power：要填值或数据，取实例值或占位符
    _v = _get(values, "1-dB gain compression power")
    if _v in (None, ''):
        parts.append("1-dB gain compression power inf = dBm")
    else:
        parts.append("1-dB gain compression power inf = " + _one(_v))
    # Output saturation power：要填值或数据，取实例值或占位符
    _v = _get(values, "Output saturation power")
    if _v in (None, ''):
        parts.append("Output saturation power inf = dBm")
    else:
        parts.append("Output saturation power inf = " + _one(_v))
    # Gain compression at saturation：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain compression at saturation")
    if _v in (None, ''):
        parts.append("Gain compression at saturation inf = dBm")
    else:
        parts.append("Gain compression at saturation inf = " + _one(_v))

