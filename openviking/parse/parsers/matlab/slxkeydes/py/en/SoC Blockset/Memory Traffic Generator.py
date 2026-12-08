# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/SoC Blockset/Memory/Memory_Traffic_Generator.md
"""块描述：Memory Traffic Generator（SoC Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Memory Traffic Generator"
TITLE = "Memory Traffic Generator"
TOOLBOX = "SoC Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "SoC Blockset/Memory/Memory_Traffic_Generator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Generate traffic towards memory controller"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "When connected to a memory controller, the Memory Traffic Generator block generates read or write requests to the memory, acting as a master."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("burstDone", "input", "End of burst and access to memory scalar"),
    ("burstReq", "output", "Request memory access from memory controller scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Show Memory Controller ports", "Show Memory Controller ports", "Show input and output ports", "toggle", "on"),
    ("Memory selection", "Memory selection", "Choose between memory regions", "choice", "PS memory"),
    ("Request type", "Request type", "Choose between write or read request", "choice", "Writer"),
    ("Total burst requests", "Total burst requests", "Number of burst requests to generate", "value", "100"),
    ("Burst size (bytes)", "Burst size (bytes)", "Size of generated burst transactions", "value", "256"),
    ("Time between bursts (s)", "Time between bursts (s)", "Simulation time between burst requests", "choice", "1e-6"),
    ("Allow simulation only parameters", "Allow simulation only parameters", "Configure additional parameters for simulation only", "toggle", "on"),
    ("First burst time", "First burst time", "Simulation time for initial burst request", "choice", "10e-6"),
    ("Random time between bursts (s)", "Random time between bursts (s)", "Range of simulation time for recurring requests", "value", "[1e-6 1e-6]"),
    ("Wait for burst done", "Wait for burst done", "Wait for burst-done signal before generating next request", "toggle", "off"),
    ("Enable assertion", "Enable assertion", "Enable verbose information", "toggle", "off"),
    ("View performance plots", "View performance plots", "Display performance metrics button", "action", None),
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
    # Show Memory Controller ports：开关量，if/else 分支
    _v = _get(values, "Show Memory Controller ports")
    if _v is None:
        parts.append("Show input and output ports = on")
    elif _on(_v):
        parts.append("Show input and output ports = on")
    else:
        parts.append("Show input and output ports = off")
    # Memory selection：选择量，按文档取值分支
    _v = _get(values, "Memory selection")
    if _v is None:
        parts.append("Choose between memory regions = PS memory")
    elif _same(_v, "PS memory"):
        parts.append("Choose between memory regions = PS memory")
    elif _same(_v, "PL memory"):
        parts.append("Choose between memory regions = PL memory")
    else:
        parts.append("Choose between memory regions = " + _one(_v))
    # Request type：选择量，按文档取值分支
    _v = _get(values, "Request type")
    if _v is None:
        parts.append("Choose between write or read request = Writer")
    elif _same(_v, "Writer"):
        parts.append("Choose between write or read request = Writer")
    elif _same(_v, "Reader"):
        parts.append("Choose between write or read request = Reader")
    else:
        parts.append("Choose between write or read request = " + _one(_v))
    # Total burst requests：要填值或数据，取实例值或占位符
    _v = _get(values, "Total burst requests")
    if _v in (None, ''):
        parts.append("Number of burst requests to generate = 100")
    else:
        parts.append("Number of burst requests to generate = " + _one(_v))
    # Burst size (bytes)：要填值或数据，取实例值或占位符
    _v = _get(values, "Burst size (bytes)")
    if _v in (None, ''):
        parts.append("Size of generated burst transactions = 256")
    else:
        parts.append("Size of generated burst transactions = " + _one(_v))
    # Time between bursts (s)：选择量，按文档取值分支
    _v = _get(values, "Time between bursts (s)")
    if _v is None:
        parts.append("Simulation time between burst requests = 1e-6")
    elif _same(_v, "1e-6"):
        parts.append("Simulation time between burst requests = 1e-6")
    elif _same(_v, "time, in seconds"):
        parts.append("Simulation time between burst requests = time, in seconds")
    else:
        parts.append("Simulation time between burst requests = " + _one(_v))
    # Allow simulation only parameters：开关量，if/else 分支
    _v = _get(values, "Allow simulation only parameters")
    if _v is None:
        parts.append("Configure additional parameters for simulation only = on")
    elif _on(_v):
        parts.append("Configure additional parameters for simulation only = on")
    else:
        parts.append("Configure additional parameters for simulation only = off")
    # First burst time：选择量，按文档取值分支
    _v = _get(values, "First burst time")
    if _v is None:
        parts.append("Simulation time for initial burst request = 10e-6")
    elif _same(_v, "10e-6"):
        parts.append("Simulation time for initial burst request = 10e-6")
    elif _same(_v, "time, in seconds"):
        parts.append("Simulation time for initial burst request = time, in seconds")
    else:
        parts.append("Simulation time for initial burst request = " + _one(_v))
    # Random time between bursts (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Random time between bursts (s)")
    if _v in (None, ''):
        parts.append("Range of simulation time for recurring requests = [1e-6 1e-6]")
    else:
        parts.append("Range of simulation time for recurring requests = " + _one(_v))
    # Wait for burst done：开关量，if/else 分支
    _v = _get(values, "Wait for burst done")
    if _v is None:
        parts.append("Wait for burst-done signal before generating next request = off")
    elif _on(_v):
        parts.append("Wait for burst-done signal before generating next request = on")
    else:
        parts.append("Wait for burst-done signal before generating next request = off")
    # Enable assertion：开关量，if/else 分支
    _v = _get(values, "Enable assertion")
    if _v is None:
        parts.append("Enable verbose information = off")
    elif _on(_v):
        parts.append("Enable verbose information = on")
    else:
        parts.append("Enable verbose information = off")
    # View performance plots：按钮型，只有帮助说明
    parts.append("Display performance metrics")

