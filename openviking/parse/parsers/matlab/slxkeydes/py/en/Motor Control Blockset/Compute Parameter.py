# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset/Signal Management/Compute_Parameter.md
"""块描述：Compute Parameter（Motor Control Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Compute Parameter"
TITLE = "Compute Parameter"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset/Signal Management/Compute_Parameter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Extend functionality of blocks by enabling additional inputs"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Compute Parameter block extends the functionality of compatible blocks available in the current model."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("N pp", "input", "Number of pole pairs available in motor scalar"),
    ("R", "input", "Stator winding resistance scalar"),
    ("R s", "input", "Stator winding resistance scalar"),
    ("L d", "input", "Stator winding inductance along d -axis scalar"),
    ("L q", "input", "Stator winding inductance along q -axis scalar"),
    ("L ls", "input", "Stator leakage inductance of induction motor scalar"),
    ("L lr", "input", "Rotor leakage inductance of induction motor scalar"),
    ("L m", "input", "Magnetizing inductance of induction motor scalar"),
    ("f cutoff", "input", "Cutoff frequency of internal highpass filter scalar"),
    ("NumSlits", "input", "Number of slits per phase scalar"),
    ("CountsPerSlit", "input", "Number of counts generated for every slit scalar"),
    ("ω 1 (RPM)", "input", "Speed (after motor starts) at which I-F control stops scalar"),
    ("ω 2 (RPM)", "input", "Speed required to re-enter I-F control scalar"),
    ("ω max", "input", "Maximum supported mechanical speed scalar"),
    ("Imax (A)", "input", "Maximum motor current during I-F control scalar"),
    ("Max(Δω/Δt) (RPM/s)", "input", "Maximum rate of speed change during I-F control scalar"),
    ("I DecayRate (A/s)", "input", "Maximum rate of current decay during I-F control scalar"),
    ("ζ", "input", "Speed oscillation damping coefficient value scalar"),
    ("T Idle (s)", "input", "Time of constant speed and current scalar"),
    ("K EEMF", "input", "Extended EMF observer gain scalar"),
    ("f EEMF cutoff", "input", "Cutoff frequency of EEMF filter scalar"),
    ("f Spd cutoff", "input", "Cutoff frequency of speed filter scalar"),
    ("f cutoff", "input", "Cutoff frequency of lowpass filter scalar"),
    ("K Spd p", "input", "Proportional gain of the speed observer scalar"),
    ("K Spd i", "input", "Integral gain of the speed observer scalar"),
    ("K p", "input", "Proportional controller gain scalar"),
    ("K i", "input", "Integral gain of the controller scalar"),
    ("UseInternalK p K i", "input", "Use internal gains of the controller 0 | 1"),
    ("f max", "input", "Maximum applicable input frequency scalar"),
    ("ParameterBus", "output", "Computed parameters for compatible blocks bus"),
    ("CountsPerRev", "output", "Number of counts per revolution scalar"),
    ("1/CountsPerRev", "output", "Inverse of number of counts per revolution scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Relative path of compatible block that needs functional extension", "Relative path of compatible block that needs functional extension", "Relative path of compatible block", "choice", "blank"),
    ("Get a list of supported block paths in the model", "Get a list of supported block paths in the model", "Obtain list of compatible block paths button", "action", None),
    ("Supported block paths", "Supported block paths", "List of compatible block paths display cell", "value", None),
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
    # Relative path of compatible block that needs functional extension：选择量，按文档取值分支
    _v = _get(values, "Relative path of compatible block that needs functional extension")
    if _v is None:
        parts.append("Relative path of compatible block = blank")
    elif _same(_v, "blank"):
        parts.append("Relative path of compatible block = blank")
    elif _same(_v, "string"):
        parts.append("Relative path of compatible block = string")
    else:
        parts.append("Relative path of compatible block = " + _one(_v))
    # Get a list of supported block paths in the model：按钮型，只有帮助说明
    parts.append("Obtain list of compatible block paths")
    # Supported block paths：要填值或数据，取实例值或占位符
    _v = _get(values, "Supported block paths")
    if _v not in (None, ''):
        parts.append("List of compatible block paths display cell = " + _one(_v))

