# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Math Functions/Matrices and Linear Algebra/Matrix Operations/Overwrite_Values.md
"""块描述：Overwrite Values（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Overwrite Values"
TITLE = "Overwrite Values"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Math Functions/Matrices and Linear Algebra/Matrix Operations/Overwrite_Values.md",
    "DSP System Toolbox/Signal Management/Indexing/Overwrite_Values.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "覆盖输入的子矩阵或次对角线"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Overwrite Values 模块覆盖输入矩阵的连续子矩阵或次对角线。您可以通过在模块参数中键入覆盖值，或通过附加输入端口提供覆盖值；这对于提供每个时间步都会变化的覆盖值很有用。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("A", "input", "输入数据 scalar | vector | matrix"),
    ("V", "input", "覆盖值 scalar | vector | matrix"),
    ("B", "output", "修改后的数据 scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Overwrite", "Overwrite", "覆盖子矩阵或对角线", "choice", "Submatrix"),
    ("Source of overwriting value(s)", "Source of overwriting value(s)", "覆盖值来源", "choice", "Specify via dialog"),
    ("Overwrite with", "Overwrite with", "用值覆盖", "value", "0"),
    ("Row span", "Row span", "输入行的跨度", "choice", "Range of rows"),
    ("Row/Starting row", "Row/Starting row", "行或起始行", "choice", "First"),
    ("Row index/Starting row index", "Row index/Starting row index", "行索引或起始行索引", "value", "1"),
    ("Row offset/Starting row offset", "Row offset/Starting row offset", "行偏移或起始行偏移", "value", "1"),
    ("Ending row", "Ending row", "Ending row", "choice", "Last"),
    ("Ending row index", "Ending row index", "子矩阵最后一行的索引", "value", "1"),
    ("Ending row offset", "Ending row offset", "Ending row offset", "value", "1"),
    ("Column span", "Column span", "输入列的跨度", "choice", "Range of columns"),
    ("Column/Starting column", "Column/Starting column", "列或起始列", "choice", "First"),
    ("Column index/Starting column index", "Column index/Starting column index", "列索引或起始列索引", "value", "1"),
    ("Column offset/Starting column offset", "Column offset/Starting column offset", "列偏移或起始列偏移", "value", "1"),
    ("Ending column", "Ending column", "Ending column", "choice", "Last"),
    ("Ending column index", "Ending column index", "Ending column index", "value", "1"),
    ("Ending column offset", "Ending column offset", "Ending column offset", "value", "1"),
    ("Diagonal span", "Diagonal span", "对角线元素的跨度", "choice", "Range of elements"),
    ("Element/Starting element", "Element/Starting element", "Element or starting element", "choice", "Index"),
    ("Element index/Starting element index", "Element index/Starting element index", "Element or starting element index", "value", "2"),
    ("Ending element", "Ending element", "Ending element", "choice", "Index"),
    ("Ending element index", "Ending element index", "Ending element index", "value", "4"),
    ("Element offset/Starting element offset", "Element offset/Starting element offset", "Element offset or starting element offset", "value", "2"),
    ("Ending element offset", "Ending element offset", "Ending element offset", "value", "4"),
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
    # Overwrite：选择量，按文档取值分支
    _v = _get(values, "Overwrite")
    if _v is None:
        parts.append("覆盖子矩阵或对角线 = Submatrix")
    elif _same(_v, "Submatrix"):
        parts.append("覆盖子矩阵或对角线 = Submatrix")
    elif _same(_v, "Diagonal"):
        parts.append("覆盖子矩阵或对角线 = Diagonal")
    else:
        parts.append("覆盖子矩阵或对角线 = " + _one(_v))
    # Source of overwriting value(s)：选择量，按文档取值分支
    _v = _get(values, "Source of overwriting value(s)")
    if _v is None:
        parts.append("覆盖值来源 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("覆盖值来源 = Specify via dialog")
    elif _same(_v, "Second input port"):
        parts.append("覆盖值来源 = Second input port")
    else:
        parts.append("覆盖值来源 = " + _one(_v))
    # Overwrite with：要填值或数据，取实例值或占位符
    _v = _get(values, "Overwrite with")
    if _v in (None, ''):
        parts.append("用值覆盖 = 0")
    else:
        parts.append("用值覆盖 = " + _one(_v))
    # Row span：选择量，按文档取值分支
    _v = _get(values, "Row span")
    if _v is None:
        parts.append("输入行的跨度 = Range of rows")
    elif _same(_v, "Range of rows"):
        parts.append("输入行的跨度 = Range of rows")
    elif _same(_v, "All rows"):
        parts.append("输入行的跨度 = All rows")
    elif _same(_v, "One row"):
        parts.append("输入行的跨度 = One row")
    else:
        parts.append("输入行的跨度 = " + _one(_v))
    # Row/Starting row：选择量，按文档取值分支
    _v = _get(values, "Row/Starting row")
    if _v is None:
        parts.append("行或起始行 = First")
    elif _same(_v, "First"):
        parts.append("行或起始行 = First")
    elif _same(_v, "Index"):
        parts.append("行或起始行 = Index")
    elif _same(_v, "Offset from last"):
        parts.append("行或起始行 = Offset from last")
    elif _same(_v, "Last"):
        parts.append("行或起始行 = Last")
    elif _same(_v, "Offset from middle"):
        parts.append("行或起始行 = Offset from middle")
    elif _same(_v, "Middle"):
        parts.append("行或起始行 = Middle")
    else:
        parts.append("行或起始行 = " + _one(_v))
    # Row index/Starting row index：要填值或数据，取实例值或占位符
    _v = _get(values, "Row index/Starting row index")
    if _v in (None, ''):
        parts.append("行索引或起始行索引 = 1")
    else:
        parts.append("行索引或起始行索引 = " + _one(_v))
    # Row offset/Starting row offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Row offset/Starting row offset")
    if _v in (None, ''):
        parts.append("行偏移或起始行偏移 = 1")
    else:
        parts.append("行偏移或起始行偏移 = " + _one(_v))
    # Ending row：选择量，按文档取值分支
    _v = _get(values, "Ending row")
    if _v is None:
        parts.append("Ending row = Last")
    elif _same(_v, "Last"):
        parts.append("Ending row = Last")
    elif _same(_v, "Index"):
        parts.append("Ending row = Index")
    elif _same(_v, "Offset from last"):
        parts.append("Ending row = Offset from last")
    elif _same(_v, "Offset from middle"):
        parts.append("Ending row = Offset from middle")
    elif _same(_v, "Middle"):
        parts.append("Ending row = Middle")
    else:
        parts.append("Ending row = " + _one(_v))
    # Ending row index：要填值或数据，取实例值或占位符
    _v = _get(values, "Ending row index")
    if _v in (None, ''):
        parts.append("子矩阵最后一行的索引 = 1")
    else:
        parts.append("子矩阵最后一行的索引 = " + _one(_v))
    # Ending row offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Ending row offset")
    if _v in (None, ''):
        parts.append("Ending row offset = 1")
    else:
        parts.append("Ending row offset = " + _one(_v))
    # Column span：选择量，按文档取值分支
    _v = _get(values, "Column span")
    if _v is None:
        parts.append("输入列的跨度 = Range of columns")
    elif _same(_v, "Range of columns"):
        parts.append("输入列的跨度 = Range of columns")
    elif _same(_v, "All columns"):
        parts.append("输入列的跨度 = All columns")
    elif _same(_v, "One column"):
        parts.append("输入列的跨度 = One column")
    else:
        parts.append("输入列的跨度 = " + _one(_v))
    # Column/Starting column：选择量，按文档取值分支
    _v = _get(values, "Column/Starting column")
    if _v is None:
        parts.append("列或起始列 = First")
    elif _same(_v, "First"):
        parts.append("列或起始列 = First")
    elif _same(_v, "Index"):
        parts.append("列或起始列 = Index")
    elif _same(_v, "Offset from last"):
        parts.append("列或起始列 = Offset from last")
    elif _same(_v, "Last"):
        parts.append("列或起始列 = Last")
    elif _same(_v, "Offset from middle"):
        parts.append("列或起始列 = Offset from middle")
    elif _same(_v, "Middle"):
        parts.append("列或起始列 = Middle")
    else:
        parts.append("列或起始列 = " + _one(_v))
    # Column index/Starting column index：要填值或数据，取实例值或占位符
    _v = _get(values, "Column index/Starting column index")
    if _v in (None, ''):
        parts.append("列索引或起始列索引 = 1")
    else:
        parts.append("列索引或起始列索引 = " + _one(_v))
    # Column offset/Starting column offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Column offset/Starting column offset")
    if _v in (None, ''):
        parts.append("列偏移或起始列偏移 = 1")
    else:
        parts.append("列偏移或起始列偏移 = " + _one(_v))
    # Ending column：选择量，按文档取值分支
    _v = _get(values, "Ending column")
    if _v is None:
        parts.append("Ending column = Last")
    elif _same(_v, "Last"):
        parts.append("Ending column = Last")
    elif _same(_v, "Index"):
        parts.append("Ending column = Index")
    elif _same(_v, "Offset from last"):
        parts.append("Ending column = Offset from last")
    elif _same(_v, "Offset from middle"):
        parts.append("Ending column = Offset from middle")
    elif _same(_v, "Middle"):
        parts.append("Ending column = Middle")
    else:
        parts.append("Ending column = " + _one(_v))
    # Ending column index：要填值或数据，取实例值或占位符
    _v = _get(values, "Ending column index")
    if _v in (None, ''):
        parts.append("Ending column index = 1")
    else:
        parts.append("Ending column index = " + _one(_v))
    # Ending column offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Ending column offset")
    if _v in (None, ''):
        parts.append("Ending column offset = 1")
    else:
        parts.append("Ending column offset = " + _one(_v))
    # Diagonal span：选择量，按文档取值分支
    _v = _get(values, "Diagonal span")
    if _v is None:
        parts.append("对角线元素的跨度 = Range of elements")
    elif _same(_v, "Range of elements"):
        parts.append("对角线元素的跨度 = Range of elements")
    elif _same(_v, "All elements"):
        parts.append("对角线元素的跨度 = All elements")
    elif _same(_v, "One element"):
        parts.append("对角线元素的跨度 = One element")
    else:
        parts.append("对角线元素的跨度 = " + _one(_v))
    # Element/Starting element：选择量，按文档取值分支
    _v = _get(values, "Element/Starting element")
    if _v is None:
        parts.append("Element or starting element = Index")
    elif _same(_v, "Index"):
        parts.append("Element or starting element = Index")
    elif _same(_v, "First"):
        parts.append("Element or starting element = First")
    elif _same(_v, "Offset from last"):
        parts.append("Element or starting element = Offset from last")
    elif _same(_v, "Last"):
        parts.append("Element or starting element = Last")
    elif _same(_v, "Offset from middle"):
        parts.append("Element or starting element = Offset from middle")
    elif _same(_v, "Middle"):
        parts.append("Element or starting element = Middle")
    else:
        parts.append("Element or starting element = " + _one(_v))
    # Element index/Starting element index：要填值或数据，取实例值或占位符
    _v = _get(values, "Element index/Starting element index")
    if _v in (None, ''):
        parts.append("Element or starting element index = 2")
    else:
        parts.append("Element or starting element index = " + _one(_v))
    # Ending element：选择量，按文档取值分支
    _v = _get(values, "Ending element")
    if _v is None:
        parts.append("Ending element = Index")
    elif _same(_v, "Index"):
        parts.append("Ending element = Index")
    elif _same(_v, "Offset from last"):
        parts.append("Ending element = Offset from last")
    elif _same(_v, "Last"):
        parts.append("Ending element = Last")
    elif _same(_v, "Offset from middle"):
        parts.append("Ending element = Offset from middle")
    elif _same(_v, "Middle"):
        parts.append("Ending element = Middle")
    else:
        parts.append("Ending element = " + _one(_v))
    # Ending element index：要填值或数据，取实例值或占位符
    _v = _get(values, "Ending element index")
    if _v in (None, ''):
        parts.append("Ending element index = 4")
    else:
        parts.append("Ending element index = " + _one(_v))
    # Element offset/Starting element offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Element offset/Starting element offset")
    if _v in (None, ''):
        parts.append("Element offset or starting element offset = 2")
    else:
        parts.append("Element offset or starting element offset = " + _one(_v))
    # Ending element offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Ending element offset")
    if _v in (None, ''):
        parts.append("Ending element offset = 4")
    else:
        parts.append("Ending element offset = " + _one(_v))

