# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Commonly Used Blocks/K_Switch.md
"""块描述：Switch（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Switch"
TITLE = "Switch"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Commonly Used Blocks/K_Switch.md",
    "Simulink/Signal Routing/K_Switch.md",
    "HDL Coder/Commonly Used Blocks/K_Switch.md",
    "HDL Coder/Signal Routing/K_Switch.md",
    "Simscape/Foundation Library/Electrical/Electrical Elements/K_Switch.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "基于第二个输入的值在第一个输入和第三个输入之间切换输出"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Switch 模块根据第二个输入的值，传递第一个输入或第三个输入。第一个和第三个输入称为*数据输入*。第二个输入称为*控制输入*。可以使用首个输入传递条件和阈值参数指定模块传递第一个输入的条件。 要立即将已知的输出数据类型反向传播到第一个和第三个输入端口，请将输出数据类型参数设置为继承:通过内部规则继承并选中要求所有数据端口输入具有相同的数据类型复选框。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "第一个数据输入信号 标量 | 向量"),
    ("Port_2", "input", "控制输入信号 标量 | 向量"),
    ("Port_3", "input", "第二个数据输入信号 标量 | 向量"),
    ("Port_1", "output", "输出信号 标量 | 向量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "多维信号", "可变大小信号", "过零检测")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Criteria for passing first input", "首个输入传递条件", "传递第一个数据输入的条件 u2 >", "choice", "Threshold"),
    ("Threshold", "阈值", "条件中使用的阈值", "value", "0"),
    ("Enable zero-crossing detection", "启用过零检测", "启用过零检测", "toggle", "on"),
    ("Require all data port inputs to have the same data type", "要求所有数据端口输入具有相同的数据类型", "要求数据端口具有相同的数据类型", "toggle", "off"),
    ("Output minimum", "输出最小值", "范围检查的最小输出值", "value", "[]"),
    ("Output maximum", "输出最大值", "范围检查的最大输出值", "value", "[]"),
    ("Output data type", "输出数据类型", "输出数据类型", "value", "Inherit: Inherit via internal rule"),
    ("Lock data type settings against changes by the fixed-point tools", "锁定数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型", "toggle", "off"),
    ("Integer rounding mode", "整数舍入模式", "指定定点运算的舍入模式", "value", "Floor"),
    ("Saturate on integer overflow", "对整数溢出进行饱和处理", "溢出操作的方法", "toggle", "off"),
    ("Allow different data input sizes", "允许不同数据输入大小", "允许不同数据输入大小", "toggle", "off"),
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
    # 首个输入传递条件：选择量，按文档取值分支
    _v = _get(values, "Criteria for passing first input")
    if _v is None:
        parts.append("传递第一个数据输入的条件 u2 > = 阈值")
    elif _same(_v, "Threshold"):
        parts.append("传递第一个数据输入的条件 u2 > = 阈值")
    elif _same(_v, "u2 >= Threshold"):
        parts.append("传递第一个数据输入的条件 u2 > = u2 >= 阈值")
    elif _same(_v, "u2 ~= 0"):
        parts.append("传递第一个数据输入的条件 u2 > = u2~=0")
    else:
        parts.append("传递第一个数据输入的条件 u2 > = " + _one(_v))
    # 阈值：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold")
    if _v in (None, ''):
        parts.append("条件中使用的阈值 = 0")
    else:
        parts.append("条件中使用的阈值 = " + _one(_v))
    # 启用过零检测：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("启用过零检测 = 开")
    elif _on(_v):
        parts.append("启用过零检测 = 开")
    else:
        parts.append("启用过零检测 = 关")
    # 要求所有数据端口输入具有相同的数据类型：开关量，if/else 分支
    _v = _get(values, "Require all data port inputs to have the same data type")
    if _v is None:
        parts.append("要求数据端口具有相同的数据类型 = 关")
    elif _on(_v):
        parts.append("要求数据端口具有相同的数据类型 = 开")
    else:
        parts.append("要求数据端口具有相同的数据类型 = 关")
    # 输出最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output minimum")
    if _v in (None, ''):
        parts.append("范围检查的最小输出值 = []")
    else:
        parts.append("范围检查的最小输出值 = " + _one(_v))
    # 输出最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output maximum")
    if _v in (None, ''):
        parts.append("范围检查的最大输出值 = []")
    else:
        parts.append("范围检查的最大输出值 = " + _one(_v))
    # 输出数据类型：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = 继承: 从内部规则继承")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # 锁定数据类型设置以防止被定点工具更改：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型 = 关")
    # 整数舍入模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("指定定点运算的舍入模式 = 向下")
    else:
        parts.append("指定定点运算的舍入模式 = " + _one(_v))
    # 对整数溢出进行饱和处理：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("溢出操作的方法 = 关")
    elif _on(_v):
        parts.append("溢出操作的方法 = 开")
    else:
        parts.append("溢出操作的方法 = 关")
    # 允许不同数据输入大小：开关量，if/else 分支
    _v = _get(values, "Allow different data input sizes")
    if _v is None:
        parts.append("允许不同数据输入大小 = 关")
    elif _on(_v):
        parts.append("允许不同数据输入大小 = 开")
    else:
        parts.append("允许不同数据输入大小 = 关")

