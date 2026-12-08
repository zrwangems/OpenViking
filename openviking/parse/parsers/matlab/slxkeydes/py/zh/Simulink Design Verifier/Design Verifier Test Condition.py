# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink Design Verifier/Objectives and Constraints/Test_Condition.md
"""块描述：Design Verifier Test Condition（Simulink Design Verifier，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Design Verifier Test Condition"
TITLE = "Test Condition"
TOOLBOX = "Simulink Design Verifier"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink Design Verifier/Objectives and Constraints/Test_Condition.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "限制测试用例中的信号值"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Test Condition 模块定义了在测试生成模式下运行的模型中的信号的测试条件。（见）。使用值参数指定信号值的约束。该模块将指定的值参数应用于其输入信号并尝试生成测试用例。 您可以使用该模块来： 启用或禁用该条件、指定模块是否应在 Simulink® 编辑器中显示其值参数、指定该模块是否应显示其输出端口。 当您使用 Simulink 和 Simulink Coder™ 生成代码时，Test Condition 模块将被忽略。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号指定为标量或元胞数组 标量 | 元胞数组"),
    ("Port_1", "output", "输出信号以标量或元胞数组返回 标量 | 元胞数组"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Enable", "启用", "是否启用模块", "toggle", "on"),
    ("Type", "类型", "该模块是否表现为测试条件或 Proof Assumption 模块 Test", "choice", "Condition"),
    ("Values", "值", "测试条件", "value", None),
    ("Display values", "显示值", "显示 values 参数的内容", "toggle", "on"),
    ("Pass through style (show Outport)", "直通模式(显示输出端口)", "模块是否在 Simulink 编辑器中显示输出端口", "toggle", "on"),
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
    # 启用：开关量，if/else 分支
    _v = _get(values, "Enable")
    if _v is None:
        parts.append("是否启用模块 = 开")
    elif _on(_v):
        parts.append("是否启用模块 = 开")
    else:
        parts.append("是否启用模块 = 关")
    # 类型：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("该模块是否表现为测试条件或 Proof Assumption 模块 Test = Condition")
    elif _same(_v, "Condition"):
        parts.append("该模块是否表现为测试条件或 Proof Assumption 模块 Test = Condition")
    elif _same(_v, "Assumption"):
        parts.append("该模块是否表现为测试条件或 Proof Assumption 模块 Test = Assumption")
    else:
        parts.append("该模块是否表现为测试条件或 Proof Assumption 模块 Test = " + _one(_v))
    # 值：要填值或数据，取实例值或占位符
    _v = _get(values, "Values")
    if _v not in (None, ''):
        parts.append("测试条件 = " + _one(_v))
    # 显示值：开关量，if/else 分支
    _v = _get(values, "Display values")
    if _v is None:
        parts.append("显示 values 参数的内容 = 开")
    elif _on(_v):
        parts.append("显示 values 参数的内容 = 开")
    else:
        parts.append("显示 values 参数的内容 = 关")
    # 直通模式(显示输出端口)：开关量，if/else 分支
    _v = _get(values, "Pass through style (show Outport)")
    if _v is None:
        parts.append("模块是否在 Simulink 编辑器中显示输出端口 = 开")
    elif _on(_v):
        parts.append("模块是否在 Simulink 编辑器中显示输出端口 = 开")
    else:
        parts.append("模块是否在 Simulink 编辑器中显示输出端口 = 关")

