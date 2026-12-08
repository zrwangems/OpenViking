# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Model Verification/Check_Static_Range.md
"""块描述：Checks_SRange（Simulink，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Checks_SRange"
TITLE = "Check Static Range"
TOOLBOX = "Simulink"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Model Verification/Check_Static_Range.md",
    "HDL Coder/Model Verification/Check_Static_Range.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "检查信号是否落在固定幅度范围内"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Check Static Range 模块检查输入信号的每个元素在每个时间步是否都落在相同的幅度范围内。Upper bound 和 Lower bound 参数定义该范围的上界和下界。模块随后在比较后执行断言。如果信号落在边界内，则断言为 true (1)，模块不执行任何操作。否则，模块会停止仿真，并默认返回错误消息。 输入信号和边界可以是标量、向量或矩阵。这三者必须具有相同的数据类型。模块会根据信号以不同方式将输入的值与边界进行比较。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "对照范围进行检查的输入信号 scalar | vector | matrix"),
    ("Port_1", "output", "断言输出信号 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Upper bound", "Upper bound", "要与输入信号比较的上界", "value", None),
    ("Inclusive upper bound", "Inclusive upper bound", "在范围中包括上界", "toggle", "on"),
    ("Lower bound", "Lower bound", "要与输入信号比较的下界", "value", None),
    ("Inclusive lower bound", "Inclusive lower bound", "在范围中包括下界", "toggle", "on"),
    ("Enable assertion", "Enable assertion", "启用或禁用检查", "toggle", "on"),
    ("Simulation callback when assertion fails (optional)", "Simulation callback when assertion fails (optional)", "断言失败时要计算的表达式", "value", "\"\""),
    ("Stop simulation when assertion fails", "Stop simulation when assertion fails", "检查失败时是否停止仿真", "toggle", "on"),
    ("Output assertion signal", "Output assertion signal", "创建输出信号", "toggle", "off"),
    ("Select icon type", "Select icon type", "选择图标类型", "choice", "graphic"),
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
    # Upper bound：要填值或数据，取实例值或占位符
    _v = _get(values, "Upper bound")
    if _v not in (None, ''):
        parts.append("要与输入信号比较的上界 = " + _one(_v))
    # Inclusive upper bound：开关量，if/else 分支
    _v = _get(values, "Inclusive upper bound")
    if _v is None:
        parts.append("在范围中包括上界 = 开")
    elif _on(_v):
        parts.append("在范围中包括上界 = 开")
    else:
        parts.append("在范围中包括上界 = 关")
    # Lower bound：要填值或数据，取实例值或占位符
    _v = _get(values, "Lower bound")
    if _v not in (None, ''):
        parts.append("要与输入信号比较的下界 = " + _one(_v))
    # Inclusive lower bound：开关量，if/else 分支
    _v = _get(values, "Inclusive lower bound")
    if _v is None:
        parts.append("在范围中包括下界 = 开")
    elif _on(_v):
        parts.append("在范围中包括下界 = 开")
    else:
        parts.append("在范围中包括下界 = 关")
    # Enable assertion：开关量，if/else 分支
    _v = _get(values, "Enable assertion")
    if _v is None:
        parts.append("启用或禁用检查 = 开")
    elif _on(_v):
        parts.append("启用或禁用检查 = 开")
    else:
        parts.append("启用或禁用检查 = 关")
    # Simulation callback when assertion fails (optional)：要填值或数据，取实例值或占位符
    _v = _get(values, "Simulation callback when assertion fails (optional)")
    if _v in (None, ''):
        parts.append("断言失败时要计算的表达式 = \"\"")
    else:
        parts.append("断言失败时要计算的表达式 = " + _one(_v))
    # Stop simulation when assertion fails：开关量，if/else 分支
    _v = _get(values, "Stop simulation when assertion fails")
    if _v is None:
        parts.append("检查失败时是否停止仿真 = 开")
    elif _on(_v):
        parts.append("检查失败时是否停止仿真 = 开")
    else:
        parts.append("检查失败时是否停止仿真 = 关")
    # Output assertion signal：开关量，if/else 分支
    _v = _get(values, "Output assertion signal")
    if _v is None:
        parts.append("创建输出信号 = 关")
    elif _on(_v):
        parts.append("创建输出信号 = 开")
    else:
        parts.append("创建输出信号 = 关")
    # Select icon type：选择量，按文档取值分支
    _v = _get(values, "Select icon type")
    if _v is None:
        parts.append("选择图标类型 = graphic")
    elif _same(_v, "graphic"):
        parts.append("选择图标类型 = graphic")
    elif _same(_v, "text"):
        parts.append("选择图标类型 = text")
    else:
        parts.append("选择图标类型 = " + _one(_v))

