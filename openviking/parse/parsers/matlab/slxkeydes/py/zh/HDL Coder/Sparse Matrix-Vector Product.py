# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/HDL Coder/RCP and HIL/Sparse_Matrix_Vector_Product.md
"""块描述：Sparse Matrix-Vector Product（HDL Coder，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Sparse Matrix-Vector Product"
TITLE = "Sparse Matrix-Vector Product"
TOOLBOX = "HDL Coder"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "HDL Coder/RCP and HIL/Sparse_Matrix_Vector_Product.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将稀疏矩阵与输入向量相乘"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Sparse Matrix-Vector Product 模块将稀疏矩阵 A 与输入向量 x 相乘。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "输入信号 scalar | vector"),
    ("y", "output", "输出信号 scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Matrix A", "Matrix A", "稀疏矩阵", "value", "1"),
    ("Output minimum", "Output minimum", "用于范围检查的最小输出值", "value", "[]"),
    ("Output maximum", "Output maximum", "用于范围检查的最大输出值", "value", "[]"),
    ("Output data type", "Output data type", "输出数据类型", "value", "'Inherit: Inherit via internal rule'"),
    ("Parameter minimum", "Parameter minimum", "稀疏矩阵的最小值", "value", "[]"),
    ("Parameter maximum", "Parameter maximum", "稀疏矩阵的最大值", "value", "[]"),
    ("Parameter data type", "Parameter data type", "指定稀疏矩阵的数据类型", "value", "'Inherit: Inherit via back propagation'"),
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
    # Matrix A：要填值或数据，取实例值或占位符
    _v = _get(values, "Matrix A")
    if _v in (None, ''):
        parts.append("稀疏矩阵 = 1")
    else:
        parts.append("稀疏矩阵 = " + _one(_v))
    # Output minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output minimum")
    if _v in (None, ''):
        parts.append("用于范围检查的最小输出值 = []")
    else:
        parts.append("用于范围检查的最小输出值 = " + _one(_v))
    # Output maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output maximum")
    if _v in (None, ''):
        parts.append("用于范围检查的最大输出值 = []")
    else:
        parts.append("用于范围检查的最大输出值 = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = 'Inherit: Inherit via internal rule'")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # Parameter minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Parameter minimum")
    if _v in (None, ''):
        parts.append("稀疏矩阵的最小值 = []")
    else:
        parts.append("稀疏矩阵的最小值 = " + _one(_v))
    # Parameter maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Parameter maximum")
    if _v in (None, ''):
        parts.append("稀疏矩阵的最大值 = []")
    else:
        parts.append("稀疏矩阵的最大值 = " + _one(_v))
    # Parameter data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Parameter data type")
    if _v in (None, ''):
        parts.append("指定稀疏矩阵的数据类型 = 'Inherit: Inherit via back propagation'")
    else:
        parts.append("指定稀疏矩阵的数据类型 = " + _one(_v))

