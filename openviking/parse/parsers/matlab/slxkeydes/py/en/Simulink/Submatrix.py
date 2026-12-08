# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Matrix Operations/Submatrix.md
"""块描述：Submatrix（Simulink，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Submatrix"
TITLE = "Submatrix"
TOOLBOX = "Simulink"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Matrix Operations/Submatrix.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Select subset of elements (submatrix) from matrix input"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Submatrix block extracts a contiguous submatrix, y, from the M-by-N input matrix u. For more information about selecting the rows and columns to extract, see Range Specification Options."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input signal vector | matrix"),
    ("Port_1", "output", "Selected submatrix vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Row span", "Row span", "Range of rows", "choice", "All rows"),
    ("Row", "Row", "First row of output", "choice", "First"),
    ("Starting row", "Starting row", "First row of output", "choice", "First"),
    ("Row index", "Row index", "Index of first row", "value", "1"),
    ("Starting row index", "Starting row index", "Index of first row", "value", "1"),
    ("Row offset", "Row offset", "Offset of first row", "value", "1"),
    ("Starting row offset", "Starting row offset", "Offset of first row", "value", "1"),
    ("Ending row", "Ending row", "Last row", "choice", "Last"),
    ("Ending row index", "Ending row index", "Index of last row", "value", "1"),
    ("Ending row offset", "Ending row offset", "Offset of last row", "value", "1"),
    ("Column span", "Column span", "Range of input columns", "choice", "All columns"),
    ("Column", "Column", "First column", "choice", "First"),
    ("Starting column", "Starting column", "First column", "choice", "First"),
    ("Starting column index", "Starting column index", "Index of first column", "value", "1"),
    ("Column index", "Column index", "Index of first column", "value", "1"),
    ("Column offset", "Column offset", "Offset of first column", "value", "1"),
    ("Starting column offset", "Starting column offset", "Offset of first column", "value", "1"),
    ("Ending column", "Ending column", "Last column", "choice", "Last"),
    ("Ending column index", "Ending column index", "Index of last column", "value", "1"),
    ("Ending column offset", "Ending column offset", "Offset of last column", "value", "1"),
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
    # Row span：选择量，按文档取值分支
    _v = _get(values, "Row span")
    if _v is None:
        parts.append("Range of rows = All rows")
    elif _same(_v, "All rows"):
        parts.append("Range of rows = All rows")
    elif _same(_v, "One row"):
        parts.append("Range of rows = One row")
    elif _same(_v, "Range of rows"):
        parts.append("Range of rows = Range of rows")
    else:
        parts.append("Range of rows = " + _one(_v))
    # Row：选择量，按文档取值分支
    _v = _get(values, "Row")
    if _v is None:
        parts.append("First row of output = First")
    elif _same(_v, "First"):
        parts.append("First row of output = First")
    elif _same(_v, "Index"):
        parts.append("First row of output = Index")
    elif _same(_v, "Offset from last"):
        parts.append("First row of output = Offset from last")
    elif _same(_v, "Last"):
        parts.append("First row of output = Last")
    elif _same(_v, "Offset from middle"):
        parts.append("First row of output = Offset from middle")
    elif _same(_v, "Middle"):
        parts.append("First row of output = Middle")
    else:
        parts.append("First row of output = " + _one(_v))
    # Starting row：选择量，按文档取值分支
    _v = _get(values, "Starting row")
    if _v is None:
        parts.append("First row of output = First")
    elif _same(_v, "First"):
        parts.append("First row of output = First")
    elif _same(_v, "Index"):
        parts.append("First row of output = Index")
    elif _same(_v, "Offset from last"):
        parts.append("First row of output = Offset from last")
    elif _same(_v, "Last"):
        parts.append("First row of output = Last")
    elif _same(_v, "Offset from middle"):
        parts.append("First row of output = Offset from middle")
    elif _same(_v, "Middle"):
        parts.append("First row of output = Middle")
    else:
        parts.append("First row of output = " + _one(_v))
    # Row index：要填值或数据，取实例值或占位符
    _v = _get(values, "Row index")
    if _v in (None, ''):
        parts.append("Index of first row = 1")
    else:
        parts.append("Index of first row = " + _one(_v))
    # Starting row index：要填值或数据，取实例值或占位符
    _v = _get(values, "Starting row index")
    if _v in (None, ''):
        parts.append("Index of first row = 1")
    else:
        parts.append("Index of first row = " + _one(_v))
    # Row offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Row offset")
    if _v in (None, ''):
        parts.append("Offset of first row = 1")
    else:
        parts.append("Offset of first row = " + _one(_v))
    # Starting row offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Starting row offset")
    if _v in (None, ''):
        parts.append("Offset of first row = 1")
    else:
        parts.append("Offset of first row = " + _one(_v))
    # Ending row：选择量，按文档取值分支
    _v = _get(values, "Ending row")
    if _v is None:
        parts.append("Last row = Last")
    elif _same(_v, "Last"):
        parts.append("Last row = Last")
    elif _same(_v, "Index"):
        parts.append("Last row = Index")
    elif _same(_v, "Offset from last"):
        parts.append("Last row = Offset from last")
    elif _same(_v, "Offset from middle"):
        parts.append("Last row = Offset from middle")
    elif _same(_v, "Middle"):
        parts.append("Last row = Middle")
    else:
        parts.append("Last row = " + _one(_v))
    # Ending row index：要填值或数据，取实例值或占位符
    _v = _get(values, "Ending row index")
    if _v in (None, ''):
        parts.append("Index of last row = 1")
    else:
        parts.append("Index of last row = " + _one(_v))
    # Ending row offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Ending row offset")
    if _v in (None, ''):
        parts.append("Offset of last row = 1")
    else:
        parts.append("Offset of last row = " + _one(_v))
    # Column span：选择量，按文档取值分支
    _v = _get(values, "Column span")
    if _v is None:
        parts.append("Range of input columns = All columns")
    elif _same(_v, "All columns"):
        parts.append("Range of input columns = All columns")
    elif _same(_v, "One column"):
        parts.append("Range of input columns = One column")
    elif _same(_v, "Range of columns"):
        parts.append("Range of input columns = Range of columns")
    else:
        parts.append("Range of input columns = " + _one(_v))
    # Column：选择量，按文档取值分支
    _v = _get(values, "Column")
    if _v is None:
        parts.append("First column = First")
    elif _same(_v, "First"):
        parts.append("First column = First")
    elif _same(_v, "Index"):
        parts.append("First column = Index")
    elif _same(_v, "Offset from last"):
        parts.append("First column = Offset from last")
    elif _same(_v, "Last"):
        parts.append("First column = Last")
    elif _same(_v, "Offset from middle"):
        parts.append("First column = Offset from middle")
    elif _same(_v, "Middle"):
        parts.append("First column = Middle")
    else:
        parts.append("First column = " + _one(_v))
    # Starting column：选择量，按文档取值分支
    _v = _get(values, "Starting column")
    if _v is None:
        parts.append("First column = First")
    elif _same(_v, "First"):
        parts.append("First column = First")
    elif _same(_v, "Index"):
        parts.append("First column = Index")
    elif _same(_v, "Offset from last"):
        parts.append("First column = Offset from last")
    elif _same(_v, "Last"):
        parts.append("First column = Last")
    elif _same(_v, "Offset from middle"):
        parts.append("First column = Offset from middle")
    elif _same(_v, "Middle"):
        parts.append("First column = Middle")
    else:
        parts.append("First column = " + _one(_v))
    # Starting column index：要填值或数据，取实例值或占位符
    _v = _get(values, "Starting column index")
    if _v in (None, ''):
        parts.append("Index of first column = 1")
    else:
        parts.append("Index of first column = " + _one(_v))
    # Column index：要填值或数据，取实例值或占位符
    _v = _get(values, "Column index")
    if _v in (None, ''):
        parts.append("Index of first column = 1")
    else:
        parts.append("Index of first column = " + _one(_v))
    # Column offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Column offset")
    if _v in (None, ''):
        parts.append("Offset of first column = 1")
    else:
        parts.append("Offset of first column = " + _one(_v))
    # Starting column offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Starting column offset")
    if _v in (None, ''):
        parts.append("Offset of first column = 1")
    else:
        parts.append("Offset of first column = " + _one(_v))
    # Ending column：选择量，按文档取值分支
    _v = _get(values, "Ending column")
    if _v is None:
        parts.append("Last column = Last")
    elif _same(_v, "Last"):
        parts.append("Last column = Last")
    elif _same(_v, "Index"):
        parts.append("Last column = Index")
    elif _same(_v, "Offset from last"):
        parts.append("Last column = Offset from last")
    elif _same(_v, "Offset from middle"):
        parts.append("Last column = Offset from middle")
    elif _same(_v, "Middle"):
        parts.append("Last column = Middle")
    else:
        parts.append("Last column = " + _one(_v))
    # Ending column index：要填值或数据，取实例值或占位符
    _v = _get(values, "Ending column index")
    if _v in (None, ''):
        parts.append("Index of last column = 1")
    else:
        parts.append("Index of last column = " + _one(_v))
    # Ending column offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Ending column offset")
    if _v in (None, ''):
        parts.append("Offset of last column = 1")
    else:
        parts.append("Offset of last column = " + _one(_v))

