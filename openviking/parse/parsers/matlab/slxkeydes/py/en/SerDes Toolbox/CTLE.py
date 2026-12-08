# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/SerDes Toolbox/Datapath Blocks/CTLE.md
"""块描述：CTLE（SerDes Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CTLE"
TITLE = "CTLE"
TOOLBOX = "SerDes Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "SerDes Toolbox/Datapath Blocks/CTLE.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Models continuous time linear equalizer (CTLE)"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The CTLE block applies a linear peaking filter to equalize the frequency response of a sample-by-sample input signal. The equalization process reduces distortions resulting from lossy channels."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("WaveIn", "input", "Input baseband signal scalar | vector"),
    ("WaveOut", "output", "Estimated channel output scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Mode", "Mode", "CTLE operating mode", "choice", "Adapt"),
    ("Slice select", "Slice select", "Select which corner of 3D", "value", None),
    ("Configuration select", "Configuration select", "Select which member of transfer function to apply in fixed mode", "value", "0"),
    ("Specification", "Specification", "Input specification for CTLE response", "value", "'DC Gain and Peaking Gain'"),
    ("DC gain (dB)", "DC gain (dB)", "Gain at zero frequency", "value", "[0:-1:-8]"),
    ("Peaking gain (dB)", "Peaking gain (dB)", "Difference between AC and DC gain", "value", "[0:8]"),
    ("AC gain (dB)", "AC gain (dB)", "Gain at peaking frequency", "value", "0"),
    ("Peaking frequency (Hz)", "Peaking frequency (Hz)", "Approximate frequency at which", "value", "CTLE transfer function peaks 5e9"),
    ("Gain pole zero matrix", "Gain pole zero matrix", "Gain pole zero matrix", "value", None),
    ("Visualize Response", "Visualize Response", "Plot CTLE response button", "action", None),
    ("Launch CTLE Fitter App", "Launch CTLE Fitter App", "Launch CTLE Fitter app button", "action", None),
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
    # Mode：选择量，按文档取值分支
    _v = _get(values, "Mode")
    if _v is None:
        parts.append("CTLE operating mode = Adapt")
    elif _same(_v, "Adapt"):
        parts.append("CTLE operating mode = Adapt")
    elif _same(_v, "Off"):
        parts.append("CTLE operating mode = Off")
    elif _same(_v, "Fixed"):
        parts.append("CTLE operating mode = Fixed")
    else:
        parts.append("CTLE operating mode = " + _one(_v))
    # Slice select：要填值或数据，取实例值或占位符
    _v = _get(values, "Slice select")
    if _v not in (None, ''):
        parts.append("Select which corner of 3D = " + _one(_v))
    # Configuration select：要填值或数据，取实例值或占位符
    _v = _get(values, "Configuration select")
    if _v in (None, ''):
        parts.append("Select which member of transfer function to apply in fixed mode = 0")
    else:
        parts.append("Select which member of transfer function to apply in fixed mode = " + _one(_v))
    # Specification：要填值或数据，取实例值或占位符
    _v = _get(values, "Specification")
    if _v in (None, ''):
        parts.append("Input specification for CTLE response = 'DC Gain and Peaking Gain'")
    else:
        parts.append("Input specification for CTLE response = " + _one(_v))
    # DC gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "DC gain (dB)")
    if _v in (None, ''):
        parts.append("Gain at zero frequency = [0:-1:-8]")
    else:
        parts.append("Gain at zero frequency = " + _one(_v))
    # Peaking gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Peaking gain (dB)")
    if _v in (None, ''):
        parts.append("Difference between AC and DC gain = [0:8]")
    else:
        parts.append("Difference between AC and DC gain = " + _one(_v))
    # AC gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "AC gain (dB)")
    if _v in (None, ''):
        parts.append("Gain at peaking frequency = 0")
    else:
        parts.append("Gain at peaking frequency = " + _one(_v))
    # Peaking frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Peaking frequency (Hz)")
    if _v in (None, ''):
        parts.append("Approximate frequency at which = CTLE transfer function peaks 5e9")
    else:
        parts.append("Approximate frequency at which = " + _one(_v))
    # Gain pole zero matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain pole zero matrix")
    if _v not in (None, ''):
        parts.append("Gain pole zero matrix = " + _one(_v))
    # Visualize Response：按钮型，只有帮助说明
    parts.append("Plot CTLE response")
    # Launch CTLE Fitter App：按钮型，只有帮助说明
    parts.append("Launch CTLE Fitter app")

