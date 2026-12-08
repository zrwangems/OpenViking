# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Sources/Playback.md
"""块描述：Playback（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Playback"
TITLE = "Playback"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Sources/Playback.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "从工作区、文件或 Simulation Data Inspector 加载数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "使用 Playback 模块加载用于仿真的输入数据。Playback 模块支持加载具有固定或可变维度的实数或复数信号、离散和连续信号以及消息。使用 Playback 模块，可以从以下来源加载数据： Simulation Data Inspector 支持的任何数据格式的工作区变量、Record 模块和 Simulation Data Inspector 支持的相同格式的文件，例如 MAT、MLDATX (自 R2023a 起) 和 Microsoft® Excel® 文件…"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "output", "从工作区、文件或 Simulation Data Inspector 加载的数据 scalar | vector | matrix | array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "可变大小信号", "过零检测")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of Ports", "Number of Ports", "输出端口数", "value", "0"),
    ("Data Type", "Data Type", "每个端口的输出数据类型", "value", "Inherit: auto"),
    ("Complexity", "Complexity", "每个端口的复数性", "choice", "\"auto\""),
    ("Units", "Units", "每个端口的物理单位", "choice", "inherit"),
    ("Sample time", "Sample time", "输出采样周期和可选的时间偏移", "value", "-1"),
    ("Dimensions", "Dimensions", "每个端口的维度", "value", "\" \""),
    ("Dimension Mode", "Dimension Mode", "每个端口的维度模式", "choice", "\"auto\""),
    ("Before first point", "Before first point", "用于确定在已加载数据的第一个数据点之前模块输出的外插方法", "choice", "Linear"),
    ("After last point", "After last point", "用于确定在已加载数据的最后一个数据点之后模块输出的外插方法", "choice", "Linear"),
    ("Enable zero-crossing detection", "Enable zero-crossing detection", "过零检测", "choice", "'off'"),
    ("Signals", "Signals", "有关添加到 Playback 模块的信号的信息 Simulink.playback.Signal object", "value", None),
    ("Table Placement", "Table Placement", "表格可视化的位置", "choice", "Bottom"),
    ("Time Values", "Time Values", "基于时间的列组织选项 Union", "choice", "Time"),
    ("Use Signal Interpolation", "Use Signal Interpolation", "用于对缺失数据值进行插值的选项", "toggle", "off"),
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
    # Number of Ports：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of Ports")
    if _v in (None, ''):
        parts.append("输出端口数 = 0")
    else:
        parts.append("输出端口数 = " + _one(_v))
    # Data Type：要填值或数据，取实例值或占位符
    _v = _get(values, "Data Type")
    if _v in (None, ''):
        parts.append("每个端口的输出数据类型 = Inherit: auto")
    else:
        parts.append("每个端口的输出数据类型 = " + _one(_v))
    # Complexity：选择量，按文档取值分支
    _v = _get(values, "Complexity")
    if _v is None:
        parts.append("每个端口的复数性 = \"auto\"")
    elif _same(_v, "\"auto\""):
        parts.append("每个端口的复数性 = \"auto\"")
    elif _same(_v, "\"real\""):
        parts.append("每个端口的复数性 = \"real\"")
    elif _same(_v, "\"complex\""):
        parts.append("每个端口的复数性 = \"complex\"")
    else:
        parts.append("每个端口的复数性 = " + _one(_v))
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("每个端口的物理单位 = inherit")
    elif _same(_v, "inherit"):
        parts.append("每个端口的物理单位 = inherit")
    elif _same(_v, "supported physical unit"):
        parts.append("每个端口的物理单位 = supported physical unit")
    else:
        parts.append("每个端口的物理单位 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("输出采样周期和可选的时间偏移 = -1")
    else:
        parts.append("输出采样周期和可选的时间偏移 = " + _one(_v))
    # Dimensions：要填值或数据，取实例值或占位符
    _v = _get(values, "Dimensions")
    if _v in (None, ''):
        parts.append("每个端口的维度 = \" \"")
    else:
        parts.append("每个端口的维度 = " + _one(_v))
    # Dimension Mode：选择量，按文档取值分支
    _v = _get(values, "Dimension Mode")
    if _v is None:
        parts.append("每个端口的维度模式 = \"auto\"")
    elif _same(_v, "\"auto\""):
        parts.append("每个端口的维度模式 = \"auto\"")
    elif _same(_v, "\"Fixed\""):
        parts.append("每个端口的维度模式 = \"Fixed\"")
    elif _same(_v, "\"Variable\""):
        parts.append("每个端口的维度模式 = \"Variable\"")
    else:
        parts.append("每个端口的维度模式 = " + _one(_v))
    # Before first point：选择量，按文档取值分支
    _v = _get(values, "Before first point")
    if _v is None:
        parts.append("用于确定在已加载数据的第一个数据点之前模块输出的外插方法 = Linear")
    elif _same(_v, "Linear"):
        parts.append("用于确定在已加载数据的第一个数据点之前模块输出的外插方法 = Linear")
    elif _same(_v, "Hold First Value"):
        parts.append("用于确定在已加载数据的第一个数据点之前模块输出的外插方法 = Hold First Value")
    elif _same(_v, "Ground Value"):
        parts.append("用于确定在已加载数据的第一个数据点之前模块输出的外插方法 = Ground Value")
    else:
        parts.append("用于确定在已加载数据的第一个数据点之前模块输出的外插方法 = " + _one(_v))
    # After last point：选择量，按文档取值分支
    _v = _get(values, "After last point")
    if _v is None:
        parts.append("用于确定在已加载数据的最后一个数据点之后模块输出的外插方法 = Linear")
    elif _same(_v, "Linear"):
        parts.append("用于确定在已加载数据的最后一个数据点之后模块输出的外插方法 = Linear")
    elif _same(_v, "Hold Last Value"):
        parts.append("用于确定在已加载数据的最后一个数据点之后模块输出的外插方法 = Hold Last Value")
    elif _same(_v, "Ground Value"):
        parts.append("用于确定在已加载数据的最后一个数据点之后模块输出的外插方法 = Ground Value")
    else:
        parts.append("用于确定在已加载数据的最后一个数据点之后模块输出的外插方法 = " + _one(_v))
    # Enable zero-crossing detection：选择量，按文档取值分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("过零检测 = 'off'")
    elif _same(_v, "'off'"):
        parts.append("过零检测 = 'off'")
    elif _same(_v, "'on'"):
        parts.append("过零检测 = 'on'")
    else:
        parts.append("过零检测 = " + _one(_v))
    # Signals：要填值或数据，取实例值或占位符
    _v = _get(values, "Signals")
    if _v not in (None, ''):
        parts.append("有关添加到 Playback 模块的信号的信息 Simulink.playback.Signal object = " + _one(_v))
    # Table Placement：选择量，按文档取值分支
    _v = _get(values, "Table Placement")
    if _v is None:
        parts.append("表格可视化的位置 = Bottom")
    elif _same(_v, "Bottom"):
        parts.append("表格可视化的位置 = Bottom")
    elif _same(_v, "Top"):
        parts.append("表格可视化的位置 = Top")
    elif _same(_v, "Left"):
        parts.append("表格可视化的位置 = Left")
    elif _same(_v, "Right"):
        parts.append("表格可视化的位置 = Right")
    elif _same(_v, "Center"):
        parts.append("表格可视化的位置 = Center")
    else:
        parts.append("表格可视化的位置 = " + _one(_v))
    # Time Values：选择量，按文档取值分支
    _v = _get(values, "Time Values")
    if _v is None:
        parts.append("基于时间的列组织选项 Union = Time")
    elif _same(_v, "Time"):
        parts.append("基于时间的列组织选项 Union = Time")
    elif _same(_v, "Shared Time"):
        parts.append("基于时间的列组织选项 Union = Shared Time")
    elif _same(_v, "Individual Time"):
        parts.append("基于时间的列组织选项 Union = Individual Time")
    else:
        parts.append("基于时间的列组织选项 Union = " + _one(_v))
    # Use Signal Interpolation：开关量，if/else 分支
    _v = _get(values, "Use Signal Interpolation")
    if _v is None:
        parts.append("用于对缺失数据值进行插值的选项 = 关")
    elif _on(_v):
        parts.append("用于对缺失数据值进行插值的选项 = 开")
    else:
        parts.append("用于对缺失数据值进行插值的选项 = 关")

