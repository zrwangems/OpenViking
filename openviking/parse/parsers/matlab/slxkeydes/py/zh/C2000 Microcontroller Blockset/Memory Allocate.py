# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/Memory Operations/Memory_Allocate.md
"""块描述：Memory Allocate（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Memory Allocate"
TITLE = "Memory Allocate"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/Memory Operations/Memory_Allocate.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "为新变量分配内存"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "在 C2xxx 处理器上，Memory Allocate 模块指示 TI 编译器为新变量分配一个内存位置。模块参数指定变量名称、变量在内存中的对齐方式、变量的数据类型以及完整定义所需内存的其他特性。 该模块不验证变量的参数设置是否有效，例如检查变量名称、数据类型或段。您必须检查参数设置是否有效。 不要将 Memory Allocation 模块连接到模型中的其他模块。"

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
    ("Variable name", "Variable name", "变量名称", "value", "myVariable"),
    ("Specify variable alignment", "Specify variable alignment", "变量对齐标志", "toggle", "off"),
    ("Memory alignment boundary", "Memory alignment boundary", "变量的内存对齐", "choice", "4"),
    ("Data type", "Data type", "变量的数据类型", "value", "uint32"),
    ("Specify data type qualifier", "Specify data type qualifier", "数据类型限定符标志", "toggle", "off"),
    ("Data type qualifier", "Data type qualifier", "变量的数据类型限定符", "value", "volatile"),
    ("Data dimension", "Data dimension", "变量数据类型的元素数", "value", "64"),
    ("Initialize memory", "Initialize memory", "内存初始化标志", "toggle", "off"),
    ("Initial value", "Initial value", "变量的初始值", "value", "0"),
    ("Specify memory section", "Specify memory section", "内存段标志", "toggle", "off"),
    ("Memory section", "Memory section", "变量的内存段", "value", "mySEC1"),
    ("Bind memory section", "Bind memory section", "将内存段绑定到起始地址标志", "toggle", "off"),
    ("Section start address", "Section start address", "变量的内存段起始地址", "choice", "hex2dec('8000')"),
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
    # Variable name：要填值或数据，取实例值或占位符
    _v = _get(values, "Variable name")
    if _v in (None, ''):
        parts.append("变量名称 = myVariable")
    else:
        parts.append("变量名称 = " + _one(_v))
    # Specify variable alignment：开关量，if/else 分支
    _v = _get(values, "Specify variable alignment")
    if _v is None:
        parts.append("变量对齐标志 = 关")
    elif _on(_v):
        parts.append("变量对齐标志 = 开")
    else:
        parts.append("变量对齐标志 = 关")
    # Memory alignment boundary：选择量，按文档取值分支
    _v = _get(values, "Memory alignment boundary")
    if _v is None:
        parts.append("变量的内存对齐 = 4")
    elif _same(_v, "4"):
        parts.append("变量的内存对齐 = 4")
    elif _same(_v, "1"):
        parts.append("变量的内存对齐 = 1")
    elif _same(_v, "2"):
        parts.append("变量的内存对齐 = 2")
    elif _same(_v, "8"):
        parts.append("变量的内存对齐 = 8")
    else:
        parts.append("变量的内存对齐 = " + _one(_v))
    # Data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type")
    if _v in (None, ''):
        parts.append("变量的数据类型 = uint32")
    else:
        parts.append("变量的数据类型 = " + _one(_v))
    # Specify data type qualifier：开关量，if/else 分支
    _v = _get(values, "Specify data type qualifier")
    if _v is None:
        parts.append("数据类型限定符标志 = 关")
    elif _on(_v):
        parts.append("数据类型限定符标志 = 开")
    else:
        parts.append("数据类型限定符标志 = 关")
    # Data type qualifier：要填值或数据，取实例值或占位符
    _v = _get(values, "Data type qualifier")
    if _v in (None, ''):
        parts.append("变量的数据类型限定符 = volatile")
    else:
        parts.append("变量的数据类型限定符 = " + _one(_v))
    # Data dimension：要填值或数据，取实例值或占位符
    _v = _get(values, "Data dimension")
    if _v in (None, ''):
        parts.append("变量数据类型的元素数 = 64")
    else:
        parts.append("变量数据类型的元素数 = " + _one(_v))
    # Initialize memory：开关量，if/else 分支
    _v = _get(values, "Initialize memory")
    if _v is None:
        parts.append("内存初始化标志 = 关")
    elif _on(_v):
        parts.append("内存初始化标志 = 开")
    else:
        parts.append("内存初始化标志 = 关")
    # Initial value：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial value")
    if _v in (None, ''):
        parts.append("变量的初始值 = 0")
    else:
        parts.append("变量的初始值 = " + _one(_v))
    # Specify memory section：开关量，if/else 分支
    _v = _get(values, "Specify memory section")
    if _v is None:
        parts.append("内存段标志 = 关")
    elif _on(_v):
        parts.append("内存段标志 = 开")
    else:
        parts.append("内存段标志 = 关")
    # Memory section：要填值或数据，取实例值或占位符
    _v = _get(values, "Memory section")
    if _v in (None, ''):
        parts.append("变量的内存段 = mySEC1")
    else:
        parts.append("变量的内存段 = " + _one(_v))
    # Bind memory section：开关量，if/else 分支
    _v = _get(values, "Bind memory section")
    if _v is None:
        parts.append("将内存段绑定到起始地址标志 = 关")
    elif _on(_v):
        parts.append("将内存段绑定到起始地址标志 = 开")
    else:
        parts.append("将内存段绑定到起始地址标志 = 关")
    # Section start address：选择量，按文档取值分支
    _v = _get(values, "Section start address")
    if _v is None:
        parts.append("变量的内存段起始地址 = hex2dec('8000')")
    elif _same(_v, "hex2dec('8000')"):
        parts.append("变量的内存段起始地址 = hex2dec('8000')")
    elif _same(_v, "memory address in decimal or hexadecimal form"):
        parts.append("变量的内存段起始地址 = memory address in decimal or hexadecimal form")
    else:
        parts.append("变量的内存段起始地址 = " + _one(_v))

