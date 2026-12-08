# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/F280013x/CMPSS.md
"""块描述：codertarget.tic2000.blocks.CMPSSBlock（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "codertarget.tic2000.blocks.CMPSSBlock"
TITLE = "CMPSS"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/F280013x/CMPSS.md",
    "C2000 Microcontroller Blockset/F280015x/CMPSS.md",
    "C2000 Microcontroller Blockset/F28002x/CMPSS.md",
    "C2000 Microcontroller Blockset/F28003x/CMPSS.md",
    "C2000 Microcontroller Blockset/F28004x/CMPSS.md",
    "C2000 Microcontroller Blockset/F2807x/CMPSS.md",
    "C2000 Microcontroller Blockset/F2837xD/CMPSS.md",
    "C2000 Microcontroller Blockset/F2837xS/CMPSS.md",
    "C2000 Microcontroller Blockset/F28p55x/CMPSS.md",
    "C2000 Microcontroller Blockset/F28p65x/CMPSS.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/CMPSS.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compare two input voltages on comparator pins"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Comparator Subsystem consists of two modules, Comparator High (COMPH) and Comparator Low (COMPH)."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("DAC", "input", "DAC module scalar"),
    ("REF", "input", "Ramp reference value scalar"),
    ("DEC", "input", "RAMP decrement value scalar"),
    ("DLY", "input", "RAMP delay value scalar"),
    ("LCLR", "input", "Latch clear scalar"),
    ("STS", "output", "Comparator status output scalar"),
    ("LTH", "output", "Comparator latch scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Comparator module", "Comparator module", "Indicates which module to use", "choice", "CMPSS1_COMPH"),
    ("Second input", "Second input", "Source of second input pin", "choice", "External pin"),
    ("DAC source select", "DAC source select", "Source of internal DAC", "choice", "DAC module"),
    ("Specify DAC/RAMP parameter(s) via", "Specify DAC/RAMP parameter(s) via", "Configure source DAC/RAMP value source", "choice", "Dialog"),
    ("DAC value (DACH)", "DAC value (DACH)", "Specify DAC value 0", "value", None),
    ("DAC initial value", "DAC initial value", "Specify DAC initial value 0", "value", None),
    ("RAMP reference value", "RAMP reference value", "Specify RAMP reference value 0", "value", None),
    ("RAMP decrement value", "RAMP decrement value", "Specify RAMP decrement value 0", "value", None),
    ("RAMP delay value", "RAMP delay value", "Specify RAMP delay value 0", "value", None),
    ("RAMP initial reference value", "RAMP initial reference value", "Specify RAMP initial reference value 0", "value", None),
    ("RAMP initial decrement value", "RAMP initial decrement value", "Specify RAMP decrement value 0", "value", None),
    ("RAMP initial delay value", "RAMP initial delay value", "Specify RAMP delay value 0", "value", None),
    ("Enable latch output", "Enable latch output", "Comparator latch output", "toggle", "off"),
    ("Enable latch clear", "Enable latch clear", "Clear comparator latch value", "toggle", "off"),
    ("Sample time", "Sample time", "Frequency at which data is read from comparator 0.1", "value", None),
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
    # Comparator module：选择量，按文档取值分支
    _v = _get(values, "Comparator module")
    if _v is None:
        parts.append("Indicates which module to use = CMPSS1_COMPH")
    elif _same(_v, "CMPSS1_COMPH"):
        parts.append("Indicates which module to use = CMPSS1_COMPH")
    elif _same(_v, "CMPSSx_COMPL"):
        parts.append("Indicates which module to use = CMPSSx_COMPL")
    elif _same(_v, "CMPSSx_COMPH"):
        parts.append("Indicates which module to use = CMPSSx_COMPH")
    elif _same(_v, "where x ranges from 1 to 8"):
        parts.append("Indicates which module to use = where x ranges from 1 to 8")
    else:
        parts.append("Indicates which module to use = " + _one(_v))
    # Second input：选择量，按文档取值分支
    _v = _get(values, "Second input")
    if _v is None:
        parts.append("Source of second input pin = External pin")
    elif _same(_v, "External pin"):
        parts.append("Source of second input pin = External pin")
    elif _same(_v, "Internal DAC"):
        parts.append("Source of second input pin = Internal DAC")
    else:
        parts.append("Source of second input pin = " + _one(_v))
    # DAC source select：选择量，按文档取值分支
    _v = _get(values, "DAC source select")
    if _v is None:
        parts.append("Source of internal DAC = DAC module")
    elif _same(_v, "DAC module"):
        parts.append("Source of internal DAC = DAC module")
    elif _same(_v, "RAMP module"):
        parts.append("Source of internal DAC = RAMP module")
    else:
        parts.append("Source of internal DAC = " + _one(_v))
    # Specify DAC/RAMP parameter(s) via：选择量，按文档取值分支
    _v = _get(values, "Specify DAC/RAMP parameter(s) via")
    if _v is None:
        parts.append("Configure source DAC/RAMP value source = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Configure source DAC/RAMP value source = Dialog")
    elif _same(_v, "Input port"):
        parts.append("Configure source DAC/RAMP value source = Input port")
    else:
        parts.append("Configure source DAC/RAMP value source = " + _one(_v))
    # DAC value (DACH)：要填值或数据，取实例值或占位符
    _v = _get(values, "DAC value (DACH)")
    if _v not in (None, ''):
        parts.append("Specify DAC value 0 = " + _one(_v))
    # DAC initial value：要填值或数据，取实例值或占位符
    _v = _get(values, "DAC initial value")
    if _v not in (None, ''):
        parts.append("Specify DAC initial value 0 = " + _one(_v))
    # RAMP reference value：要填值或数据，取实例值或占位符
    _v = _get(values, "RAMP reference value")
    if _v not in (None, ''):
        parts.append("Specify RAMP reference value 0 = " + _one(_v))
    # RAMP decrement value：要填值或数据，取实例值或占位符
    _v = _get(values, "RAMP decrement value")
    if _v not in (None, ''):
        parts.append("Specify RAMP decrement value 0 = " + _one(_v))
    # RAMP delay value：要填值或数据，取实例值或占位符
    _v = _get(values, "RAMP delay value")
    if _v not in (None, ''):
        parts.append("Specify RAMP delay value 0 = " + _one(_v))
    # RAMP initial reference value：要填值或数据，取实例值或占位符
    _v = _get(values, "RAMP initial reference value")
    if _v not in (None, ''):
        parts.append("Specify RAMP initial reference value 0 = " + _one(_v))
    # RAMP initial decrement value：要填值或数据，取实例值或占位符
    _v = _get(values, "RAMP initial decrement value")
    if _v not in (None, ''):
        parts.append("Specify RAMP decrement value 0 = " + _one(_v))
    # RAMP initial delay value：要填值或数据，取实例值或占位符
    _v = _get(values, "RAMP initial delay value")
    if _v not in (None, ''):
        parts.append("Specify RAMP delay value 0 = " + _one(_v))
    # Enable latch output：开关量，if/else 分支
    _v = _get(values, "Enable latch output")
    if _v is None:
        parts.append("Comparator latch output = off")
    elif _on(_v):
        parts.append("Comparator latch output = on")
    else:
        parts.append("Comparator latch output = off")
    # Enable latch clear：开关量，if/else 分支
    _v = _get(values, "Enable latch clear")
    if _v is None:
        parts.append("Clear comparator latch value = off")
    elif _on(_v):
        parts.append("Clear comparator latch value = on")
    else:
        parts.append("Clear comparator latch value = off")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v not in (None, ''):
        parts.append("Frequency at which data is read from comparator 0.1 = " + _one(_v))

