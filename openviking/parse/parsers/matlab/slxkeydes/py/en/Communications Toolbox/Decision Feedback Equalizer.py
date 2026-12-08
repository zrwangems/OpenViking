# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Communications Toolbox/Equalizers/Decision_Feedback_Equalizer.md
"""块描述：Decision Feedback Equalizer（Communications Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Decision Feedback Equalizer"
TITLE = "Decision Feedback Equalizer"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Communications Toolbox/Equalizers/Decision_Feedback_Equalizer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Equalize modulated signals using decision feedback filtering"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Decision Feedback Equalizer block uses a decision feedback filter tap delay line with a weighted sum to equalize modulated signals transmitted through a dispersive channel."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("in", "input", "Input signal column vector"),
    ("Desired", "input", "Training symbols column vector"),
    ("Train", "input", "Train equalizer flag boolean scalar"),
    ("Update", "input", "Update tap weights flag 1 | 0"),
    ("Reset", "input", "Reset equalizer flag 1 | 0"),
    ("Out", "output", "Equalized symbols column vector"),
    ("Err", "output", "Error signal column vector"),
    ("w", "output", "Tap weights column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Variable-Size Signals",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of forward taps", "Number of forward taps", "Number of forward equalizer taps", "value", "5"),
    ("Number of feedback taps", "Number of feedback taps", "Number of feedback equalizer taps", "value", "3"),
    ("Signal constellation", "Signal constellation", "Signal constellation", "value", "pskmod(0:3,4,pi/4)"),
    ("Number of input samples per symbol", "Number of input samples per symbol", "Number of input samples per symbol", "value", "1"),
    ("Adaptive algorithm", "Adaptive algorithm", "Adaptive algorithm", "choice", "LMS"),
    ("Step size", "Step size", "Step size", "value", "0.01"),
    ("Forgetting factor", "Forgetting factor", "Forgetting factor", "value", "0.99"),
    ("Initial inverse correlation matrix", "Initial inverse correlation matrix", "Initial inverse correlation matrix", "value", "0.1"),
    ("Reference tap", "Reference tap", "Reference tap", "value", "3"),
    ("Input signal delay (samples)", "Input signal delay (samples)", "Input signal delay", "value", "0"),
    ("Source of adapt weights flag", "Source of adapt weights flag", "Source of adapt tap weights request", "choice", "Property"),
    ("Adapt tap weights", "Adapt tap weights", "Adapt tap weights", "toggle", "on"),
    ("Initial tap weights source", "Initial tap weights source", "Source for initial tap weights", "choice", "Auto"),
    ("Initial weights", "Initial weights", "Initial tap weights 0 or", "value", "[0;0;1;0;0]"),
    ("Tap weight update period (symbols)", "Tap weight update period (symbols)", "Tap weight update period", "value", "1"),
    ("Enable training control input", "Enable training control input", "Enable training control input", "toggle", "off"),
    ("Update tap weights when not training", "Update tap weights when not training", "Update tap weights when not training", "toggle", "on"),
    ("Enable reset input", "Enable reset input", "Enable reset input", "toggle", "off"),
    ("Info", "Info", "Decision feedback equalizer information button", "action", None),
    ("Output error signal", "Output error signal", "Enable error signal output", "toggle", "off"),
    ("Output taps weights", "Output taps weights", "Enable tap weights output", "toggle", "off"),
    ("Simulate using", "Simulate using", "Type of simulation to run", "choice", "Code generation"),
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
    # Number of forward taps：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of forward taps")
    if _v in (None, ''):
        parts.append("Number of forward equalizer taps = 5")
    else:
        parts.append("Number of forward equalizer taps = " + _one(_v))
    # Number of feedback taps：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of feedback taps")
    if _v in (None, ''):
        parts.append("Number of feedback equalizer taps = 3")
    else:
        parts.append("Number of feedback equalizer taps = " + _one(_v))
    # Signal constellation：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal constellation")
    if _v in (None, ''):
        parts.append("Signal constellation = pskmod(0:3,4,pi/4)")
    else:
        parts.append("Signal constellation = " + _one(_v))
    # Number of input samples per symbol：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of input samples per symbol")
    if _v in (None, ''):
        parts.append("Number of input samples per symbol = 1")
    else:
        parts.append("Number of input samples per symbol = " + _one(_v))
    # Adaptive algorithm：选择量，按文档取值分支
    _v = _get(values, "Adaptive algorithm")
    if _v is None:
        parts.append("Adaptive algorithm = LMS")
    elif _same(_v, "LMS"):
        parts.append("Adaptive algorithm = LMS")
    elif _same(_v, "RLS"):
        parts.append("Adaptive algorithm = RLS")
    elif _same(_v, "CMA"):
        parts.append("Adaptive algorithm = CMA")
    else:
        parts.append("Adaptive algorithm = " + _one(_v))
    # Step size：要填值或数据，取实例值或占位符
    _v = _get(values, "Step size")
    if _v in (None, ''):
        parts.append("Step size = 0.01")
    else:
        parts.append("Step size = " + _one(_v))
    # Forgetting factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Forgetting factor")
    if _v in (None, ''):
        parts.append("Forgetting factor = 0.99")
    else:
        parts.append("Forgetting factor = " + _one(_v))
    # Initial inverse correlation matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial inverse correlation matrix")
    if _v in (None, ''):
        parts.append("Initial inverse correlation matrix = 0.1")
    else:
        parts.append("Initial inverse correlation matrix = " + _one(_v))
    # Reference tap：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference tap")
    if _v in (None, ''):
        parts.append("Reference tap = 3")
    else:
        parts.append("Reference tap = " + _one(_v))
    # Input signal delay (samples)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input signal delay (samples)")
    if _v in (None, ''):
        parts.append("Input signal delay = 0")
    else:
        parts.append("Input signal delay = " + _one(_v))
    # Source of adapt weights flag：选择量，按文档取值分支
    _v = _get(values, "Source of adapt weights flag")
    if _v is None:
        parts.append("Source of adapt tap weights request = Property")
    elif _same(_v, "Property"):
        parts.append("Source of adapt tap weights request = Property")
    elif _same(_v, "Input port"):
        parts.append("Source of adapt tap weights request = Input port")
    else:
        parts.append("Source of adapt tap weights request = " + _one(_v))
    # Adapt tap weights：开关量，if/else 分支
    _v = _get(values, "Adapt tap weights")
    if _v is None:
        parts.append("Adapt tap weights = on")
    elif _on(_v):
        parts.append("Adapt tap weights = on")
    else:
        parts.append("Adapt tap weights = off")
    # Initial tap weights source：选择量，按文档取值分支
    _v = _get(values, "Initial tap weights source")
    if _v is None:
        parts.append("Source for initial tap weights = Auto")
    elif _same(_v, "Auto"):
        parts.append("Source for initial tap weights = Auto")
    elif _same(_v, "Property"):
        parts.append("Source for initial tap weights = Property")
    else:
        parts.append("Source for initial tap weights = " + _one(_v))
    # Initial weights：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial weights")
    if _v in (None, ''):
        parts.append("Initial tap weights 0 or = [0;0;1;0;0]")
    else:
        parts.append("Initial tap weights 0 or = " + _one(_v))
    # Tap weight update period (symbols)：要填值或数据，取实例值或占位符
    _v = _get(values, "Tap weight update period (symbols)")
    if _v in (None, ''):
        parts.append("Tap weight update period = 1")
    else:
        parts.append("Tap weight update period = " + _one(_v))
    # Enable training control input：开关量，if/else 分支
    _v = _get(values, "Enable training control input")
    if _v is None:
        parts.append("Enable training control input = off")
    elif _on(_v):
        parts.append("Enable training control input = on")
    else:
        parts.append("Enable training control input = off")
    # Update tap weights when not training：开关量，if/else 分支
    _v = _get(values, "Update tap weights when not training")
    if _v is None:
        parts.append("Update tap weights when not training = on")
    elif _on(_v):
        parts.append("Update tap weights when not training = on")
    else:
        parts.append("Update tap weights when not training = off")
    # Enable reset input：开关量，if/else 分支
    _v = _get(values, "Enable reset input")
    if _v is None:
        parts.append("Enable reset input = off")
    elif _on(_v):
        parts.append("Enable reset input = on")
    else:
        parts.append("Enable reset input = off")
    # Info：按钮型，只有帮助说明
    parts.append("Decision feedback equalizer information")
    # Output error signal：开关量，if/else 分支
    _v = _get(values, "Output error signal")
    if _v is None:
        parts.append("Enable error signal output = off")
    elif _on(_v):
        parts.append("Enable error signal output = on")
    else:
        parts.append("Enable error signal output = off")
    # Output taps weights：开关量，if/else 分支
    _v = _get(values, "Output taps weights")
    if _v is None:
        parts.append("Enable tap weights output = off")
    elif _on(_v):
        parts.append("Enable tap weights output = on")
    else:
        parts.append("Enable tap weights output = off")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Type of simulation to run = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("Type of simulation to run = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("Type of simulation to run = Interpreted execution")
    else:
        parts.append("Type of simulation to run = " + _one(_v))

