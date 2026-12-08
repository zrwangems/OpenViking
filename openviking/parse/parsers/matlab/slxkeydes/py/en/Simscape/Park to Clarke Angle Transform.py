# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simscape/Electrical/Control/Mathematical Transforms/Park_to_Clarke_Angle_Transform.md
"""块描述：Park to Clarke Angle Transform（Simscape，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Park to Clarke Angle Transform"
TITLE = "Park to Clarke Angle Transform"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/Mathematical Transforms/Park_to_Clarke_Angle_Transform.md",
    "Motor Control Blockset HDL Support/Controls/Math Transforms/Inverse_Park_Transform.md",
    "Motor Control Blockset/Controls/Math Transforms/Inverse_Park_Transform.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Implement dq0 to αβ0 transform"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Park to Clarke Angle Transform block converts the direct, quadrature, and zero components in a rotating reference frame to alpha, beta, and zero components in a stationary reference frame."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("dq0", "input", "d - q axis and zero components vector"),
    ("d", "input", "Direct-axis component scalar"),
    ("q", "input", "Quadrature-axis component scalar"),
    ("θ e", "input", "Rotational angle scalar | in radians"),
    ("sinθ e", "input", "Sine value of rotational angle scalar"),
    ("cosθ e", "input", "Cosine value of rotational angle scalar"),
    ("αβ0", "output", "α - β axis and zero components vector"),
    ("α", "output", "Alpha-axis component scalar"),
    ("β", "output", "Beta-axis component scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Alpha-axis alignment", "Alpha-axis alignment", "dq0 reference frame alignment", "choice", "Q-axis"),
    ("Use block for embedded implementation (requires Motor Control Blockset™)", "Use block for embedded implementation (requires Motor Control Blockset™)", "Option to use block for embedded implementation", "toggle", "off"),
    ("Number of inputs", "Number of inputs", "Number of block inputs", "choice", "Two inputs"),
    ("Theta input", "Theta input", "Type of position input Sine and", "choice", "Cosine electrical position"),
    ("Theta units", "Theta units", "Unit of electrical position input", "choice", "Per-unit"),
    ("Number of data points for lookup table", "Number of data points for lookup table", "Size of lookup table array", "value", "1024"),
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
    # Alpha-axis alignment：选择量，按文档取值分支
    _v = _get(values, "Alpha-axis alignment")
    if _v is None:
        parts.append("dq0 reference frame alignment = Q-axis")
    elif _same(_v, "Q-axis"):
        parts.append("dq0 reference frame alignment = Q-axis")
    elif _same(_v, "D-axis"):
        parts.append("dq0 reference frame alignment = D-axis")
    else:
        parts.append("dq0 reference frame alignment = " + _one(_v))
    # Use block for embedded implementation (requires Motor Control Blockset™)：开关量，if/else 分支
    _v = _get(values, "Use block for embedded implementation (requires Motor Control Blockset™)")
    if _v is None:
        parts.append("Option to use block for embedded implementation = off")
    elif _on(_v):
        parts.append("Option to use block for embedded implementation = on")
    else:
        parts.append("Option to use block for embedded implementation = off")
    # Number of inputs：选择量，按文档取值分支
    _v = _get(values, "Number of inputs")
    if _v is None:
        parts.append("Number of block inputs = Two inputs")
    elif _same(_v, "Two inputs"):
        parts.append("Number of block inputs = Two inputs")
    elif _same(_v, "Three inputs"):
        parts.append("Number of block inputs = Three inputs")
    else:
        parts.append("Number of block inputs = " + _one(_v))
    # Theta input：选择量，按文档取值分支
    _v = _get(values, "Theta input")
    if _v is None:
        parts.append("Type of position input Sine and = Cosine electrical position")
    elif _same(_v, "Cosine electrical position"):
        parts.append("Type of position input Sine and = Cosine electrical position")
    elif _same(_v, "Electrical position"):
        parts.append("Type of position input Sine and = Electrical position")
    else:
        parts.append("Type of position input Sine and = " + _one(_v))
    # Theta units：选择量，按文档取值分支
    _v = _get(values, "Theta units")
    if _v is None:
        parts.append("Unit of electrical position input = Per-unit")
    elif _same(_v, "Per-unit"):
        parts.append("Unit of electrical position input = Per-unit")
    elif _same(_v, "Radians"):
        parts.append("Unit of electrical position input = Radians")
    elif _same(_v, "Degrees"):
        parts.append("Unit of electrical position input = Degrees")
    else:
        parts.append("Unit of electrical position input = " + _one(_v))
    # Number of data points for lookup table：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of data points for lookup table")
    if _v in (None, ''):
        parts.append("Size of lookup table array = 1024")
    else:
        parts.append("Size of lookup table array = " + _one(_v))

