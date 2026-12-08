# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink/Lookup Tables/n_D_Lookup_Table.md
"""块描述：Lookup_n-D（Simulink，英文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Lookup_n-D"
TITLE = "n-D Lookup Table"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink/Lookup Tables/n_D_Lookup_Table.md",
    "Simulink/Lookup Tables/b_1_D_Lookup_Table.md",
    "Simulink/Lookup Tables/b_2_D_Lookup_Table.md",
    "Simulink/Quick Insert/Lookup Tables/b_3_D_Lookup_Table.md",
    "Simulink/Quick Insert/Lookup Tables/Lookup_with_Akima_spline_Interpolation.md",
    "Simulink/Quick Insert/Lookup Tables/Lookup_with_Linear_Lagrange_Interpolation.md",
    "Simulink/Quick Insert/Lookup Tables/Lookup_with_Linear_Point_slope_Interpolation.md",
    "HDL Coder/Lookup Tables/n_D_Lookup_Table.md",
    "HDL Coder/Lookup Tables/b_1_D_Lookup_Table.md",
    "HDL Coder/Lookup Tables/b_2_D_Lookup_Table.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Approximate n-dimensional function"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The 1-D, 2-D, and n-D Lookup Table blocks evaluate a sampled representation of a function in N variables y=F(x1,x2,x3,...,xN) where the function F can be empirical."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("u1", "input", "First-dimension (row) inputs scalar | vector | matrix"),
    ("uN", "input", "n-th dimension input values scalar | vector | matrix"),
    ("T", "input", "Define the table of output values matrix of values with dimensions that match the Number of table dimensions and the breakpoint lengths for each dimension of the table"),
    ("bp1", "input", "Explicit breakpoint values 1-by-n or n-by-1 vector of monotonically increasing values"),
    ("bp2", "input", "Explicit breakpoint values 1-by-n or n-by-1 vector of monotonically increasing values"),
    ("bp3", "input", "Explicit breakpoint values 1-by-n or n-by-1 vector of monotonically increasing values"),
    ("Port_1", "output", "Output computed by looking up or estimating table values scalar | vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("Direct Feedthrough", "Multidimensional Signals")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Number of table dimensions", "Number of table dimensions", "Number of lookup table dimensions", "choice", "3"),
    ("Data specification", "Data specification", "Method of table and breakpoint specification", "choice", "Table and breakpoints"),
    ("Name", "Name", "Name of the lookup table object", "value", "[]"),
    ("Breakpoints specification", "Breakpoints specification", "Method of breakpoint specification", "choice", "Explicit values"),
    ("Support tunable size", "Support tunable size", "Option to enable tunable table size", "toggle", "off"),
    ("Source", "Source", "Source of table and breakpoint data", "choice", "Dialog"),
    ("Tunable size", "Tunable size", "Maximum number of elements for each array", "value", "-1"),
    ("Table data", "Table data", "Define the table of output values", "value", "reshape(repmat([4 5 6;16 19 20;10 18 23],1,2),[3,3,2])"),
    ("Breakpoints", "Breakpoints", "Explicit breakpoint values or first point and spacing of breakpoints", "value", "[10,22,31]"),
    ("First point", "First point", "First point in evenly spaced breakpoint data", "value", "1"),
    ("Spacing", "Spacing", "Spacing between evenly spaced breakpoints", "value", "1"),
    ("Edit table and breakpoints", "Edit table and breakpoints", "Open Lookup Table Editor dialog box button", "action", None),
    ("Interpolation method", "Interpolation method", "Method of interpolation between breakpoint values", "choice", "Linear point-slope"),
    ("Extrapolation method", "Extrapolation method", "Method of handling input values that fall outside the range of a breakpoint vector", "choice", "Linear"),
    ("Index search method", "Index search method", "Method of calculating table indices", "choice", "Binary search"),
    ("Apply more accurate and efficient rounding when possible", "Apply more accurate and efficient rounding when possible", "More accurate fixed-point table lookup using efficient round to nearest", "toggle", "off"),
    ("Begin index search using previous index result", "Begin index search using previous index result", "Start using the index from the previous time step", "toggle", "off"),
    ("Assume input is within range", "Assume input is within range", "Option to check for out-of-range input values", "toggle", "off"),
    ("Diagnostic for out-of-range input", "Diagnostic for out-of-range input", "Block action when input is out of range", "choice", "None"),
    ("Apply full precision fixed-point algorithm when possible", "Apply full precision fixed-point algorithm when possible", "More accurate fixed-point table lookup", "toggle", "off"),
    ("Use last table value for inputs at or above last breakpoint", "Use last table value for inputs at or above last breakpoint", "Method for computing output for inputs at or above last breakpoint", "toggle", "off"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Interval between samples", "value", "-1"),
    ("Use one input port for all input data", "Use one input port for all input data", "Use only one input port", "toggle", "off"),
    ("Table data Minimum", "Table data Minimum", "Minimum value of the table data", "value", "[]"),
    ("Table data Maximum", "Table data Maximum", "Maximum value of the table data", "value", "[]"),
    ("Breakpoints Minimum", "Breakpoints Minimum", "Minimum value breakpoint data can have", "value", "[]"),
    ("Breakpoints Maximum", "Breakpoints Maximum", "Maximum value breakpoint data can have", "value", "[]"),
    ("Fraction", "Fraction", "Fraction data type", "choice", "Inherit: Inherit via internal rule"),
    ("Intermediate results", "Intermediate results", "Intermediate results data type", "value", "Inherit: Same as output"),
    ("Output", "Output", "Output data type", "value", "Inherit: Same as input"),
    ("Output Minimum", "Output Minimum", "Minimum value for range checking", "value", "[]"),
    ("Output Maximum", "Output Maximum", "Maximum value for range checking", "value", "[]"),
    ("Internal rule priority", "Internal rule priority", "Internal rule for intermediate calculations", "choice", "Speed"),
    ("Require all inputs to have the same data type", "Require all inputs to have the same data type", "Require all inputs to have the same data type", "toggle", "on"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "Prevent fixed-point tools from overriding data types", "toggle", "off"),
    ("Integer rounding mode", "Integer rounding mode", "Rounding mode for fixed-point operations", "value", "Simplest"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Method of overflow action", "toggle", "off"),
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
    # Number of table dimensions：选择量，按文档取值分支
    _v = _get(values, "Number of table dimensions")
    if _v is None:
        parts.append("Number of lookup table dimensions = 3")
    elif _same(_v, "3"):
        parts.append("Number of lookup table dimensions = 3")
    elif _same(_v, "1"):
        parts.append("Number of lookup table dimensions = 1")
    elif _same(_v, "2"):
        parts.append("Number of lookup table dimensions = 2")
    elif _same(_v, "4"):
        parts.append("Number of lookup table dimensions = 4")
    elif _same(_v, "30"):
        parts.append("Number of lookup table dimensions = 30")
    else:
        parts.append("Number of lookup table dimensions = " + _one(_v))
    # Data specification：选择量，按文档取值分支
    _v = _get(values, "Data specification")
    if _v is None:
        parts.append("Method of table and breakpoint specification = Table and breakpoints")
    elif _same(_v, "Table and breakpoints"):
        parts.append("Method of table and breakpoint specification = Table and breakpoints")
    elif _same(_v, "Lookup table object"):
        parts.append("Method of table and breakpoint specification = Lookup table object")
    else:
        parts.append("Method of table and breakpoint specification = " + _one(_v))
    # Name：要填值或数据，取实例值或占位符
    _v = _get(values, "Name")
    if _v in (None, ''):
        parts.append("Name of the lookup table object = []")
    else:
        parts.append("Name of the lookup table object = " + _one(_v))
    # Breakpoints specification：选择量，按文档取值分支
    _v = _get(values, "Breakpoints specification")
    if _v is None:
        parts.append("Method of breakpoint specification = Explicit values")
    elif _same(_v, "Explicit values"):
        parts.append("Method of breakpoint specification = Explicit values")
    elif _same(_v, "Even spacing"):
        parts.append("Method of breakpoint specification = Even spacing")
    else:
        parts.append("Method of breakpoint specification = " + _one(_v))
    # Support tunable size：开关量，if/else 分支
    _v = _get(values, "Support tunable size")
    if _v is None:
        parts.append("Option to enable tunable table size = off")
    elif _on(_v):
        parts.append("Option to enable tunable table size = on")
    else:
        parts.append("Option to enable tunable table size = off")
    # Source：选择量，按文档取值分支
    _v = _get(values, "Source")
    if _v is None:
        parts.append("Source of table and breakpoint data = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("Source of table and breakpoint data = Dialog")
    elif _same(_v, "Input port"):
        parts.append("Source of table and breakpoint data = Input port")
    else:
        parts.append("Source of table and breakpoint data = " + _one(_v))
    # Tunable size：要填值或数据，取实例值或占位符
    _v = _get(values, "Tunable size")
    if _v in (None, ''):
        parts.append("Maximum number of elements for each array = -1")
    else:
        parts.append("Maximum number of elements for each array = " + _one(_v))
    # Table data：要填值或数据，取实例值或占位符
    _v = _get(values, "Table data")
    if _v in (None, ''):
        parts.append("Define the table of output values = reshape(repmat([4 5 6;16 19 20;10 18 23],1,2),[3,3,2])")
    else:
        parts.append("Define the table of output values = " + _one(_v))
    # Breakpoints：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints")
    if _v in (None, ''):
        parts.append("Explicit breakpoint values or first point and spacing of breakpoints = [10,22,31]")
    else:
        parts.append("Explicit breakpoint values or first point and spacing of breakpoints = " + _one(_v))
    # First point：要填值或数据，取实例值或占位符
    _v = _get(values, "First point")
    if _v in (None, ''):
        parts.append("First point in evenly spaced breakpoint data = 1")
    else:
        parts.append("First point in evenly spaced breakpoint data = " + _one(_v))
    # Spacing：要填值或数据，取实例值或占位符
    _v = _get(values, "Spacing")
    if _v in (None, ''):
        parts.append("Spacing between evenly spaced breakpoints = 1")
    else:
        parts.append("Spacing between evenly spaced breakpoints = " + _one(_v))
    # Edit table and breakpoints：按钮型，只有帮助说明
    parts.append("Open Lookup Table Editor dialog box")
    # Interpolation method：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("Method of interpolation between breakpoint values = Linear point-slope")
    elif _same(_v, "Linear point-slope"):
        parts.append("Method of interpolation between breakpoint values = Linear point-slope")
    elif _same(_v, "Flat"):
        parts.append("Method of interpolation between breakpoint values = Flat")
    elif _same(_v, "Nearest"):
        parts.append("Method of interpolation between breakpoint values = Nearest")
    elif _same(_v, "Linear Lagrange"):
        parts.append("Method of interpolation between breakpoint values = Linear Lagrange")
    elif _same(_v, "Cubic spline"):
        parts.append("Method of interpolation between breakpoint values = Cubic spline")
    elif _same(_v, "Akima spline"):
        parts.append("Method of interpolation between breakpoint values = Akima spline")
    else:
        parts.append("Method of interpolation between breakpoint values = " + _one(_v))
    # Extrapolation method：选择量，按文档取值分支
    _v = _get(values, "Extrapolation method")
    if _v is None:
        parts.append("Method of handling input values that fall outside the range of a breakpoint vector = Linear")
    elif _same(_v, "Linear"):
        parts.append("Method of handling input values that fall outside the range of a breakpoint vector = Linear")
    elif _same(_v, "Clip"):
        parts.append("Method of handling input values that fall outside the range of a breakpoint vector = Clip")
    elif _same(_v, "Cubic spline"):
        parts.append("Method of handling input values that fall outside the range of a breakpoint vector = Cubic spline")
    elif _same(_v, "Akima spline"):
        parts.append("Method of handling input values that fall outside the range of a breakpoint vector = Akima spline")
    else:
        parts.append("Method of handling input values that fall outside the range of a breakpoint vector = " + _one(_v))
    # Index search method：选择量，按文档取值分支
    _v = _get(values, "Index search method")
    if _v is None:
        parts.append("Method of calculating table indices = Binary search")
    elif _same(_v, "Binary search"):
        parts.append("Method of calculating table indices = Binary search")
    elif _same(_v, "Linear search"):
        parts.append("Method of calculating table indices = Linear search")
    elif _same(_v, "Evenly spaced points"):
        parts.append("Method of calculating table indices = Evenly spaced points")
    else:
        parts.append("Method of calculating table indices = " + _one(_v))
    # Apply more accurate and efficient rounding when possible：开关量，if/else 分支
    _v = _get(values, "Apply more accurate and efficient rounding when possible")
    if _v is None:
        parts.append("More accurate fixed-point table lookup using efficient round to nearest = off")
    elif _on(_v):
        parts.append("More accurate fixed-point table lookup using efficient round to nearest = on")
    else:
        parts.append("More accurate fixed-point table lookup using efficient round to nearest = off")
    # Begin index search using previous index result：开关量，if/else 分支
    _v = _get(values, "Begin index search using previous index result")
    if _v is None:
        parts.append("Start using the index from the previous time step = off")
    elif _on(_v):
        parts.append("Start using the index from the previous time step = on")
    else:
        parts.append("Start using the index from the previous time step = off")
    # Assume input is within range：开关量，if/else 分支
    _v = _get(values, "Assume input is within range")
    if _v is None:
        parts.append("Option to check for out-of-range input values = off")
    elif _on(_v):
        parts.append("Option to check for out-of-range input values = on")
    else:
        parts.append("Option to check for out-of-range input values = off")
    # Diagnostic for out-of-range input：选择量，按文档取值分支
    _v = _get(values, "Diagnostic for out-of-range input")
    if _v is None:
        parts.append("Block action when input is out of range = None")
    elif _same(_v, "None"):
        parts.append("Block action when input is out of range = None")
    elif _same(_v, "Warning"):
        parts.append("Block action when input is out of range = Warning")
    elif _same(_v, "Error"):
        parts.append("Block action when input is out of range = Error")
    else:
        parts.append("Block action when input is out of range = " + _one(_v))
    # Apply full precision fixed-point algorithm when possible：开关量，if/else 分支
    _v = _get(values, "Apply full precision fixed-point algorithm when possible")
    if _v is None:
        parts.append("More accurate fixed-point table lookup = off")
    elif _on(_v):
        parts.append("More accurate fixed-point table lookup = on")
    else:
        parts.append("More accurate fixed-point table lookup = off")
    # Use last table value for inputs at or above last breakpoint：开关量，if/else 分支
    _v = _get(values, "Use last table value for inputs at or above last breakpoint")
    if _v is None:
        parts.append("Method for computing output for inputs at or above last breakpoint = off")
    elif _on(_v):
        parts.append("Method for computing output for inputs at or above last breakpoint = on")
    else:
        parts.append("Method for computing output for inputs at or above last breakpoint = off")
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Interval between samples = -1")
    else:
        parts.append("Interval between samples = " + _one(_v))
    # Use one input port for all input data：开关量，if/else 分支
    _v = _get(values, "Use one input port for all input data")
    if _v is None:
        parts.append("Use only one input port = off")
    elif _on(_v):
        parts.append("Use only one input port = on")
    else:
        parts.append("Use only one input port = off")
    # Table data Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Table data Minimum")
    if _v in (None, ''):
        parts.append("Minimum value of the table data = []")
    else:
        parts.append("Minimum value of the table data = " + _one(_v))
    # Table data Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Table data Maximum")
    if _v in (None, ''):
        parts.append("Maximum value of the table data = []")
    else:
        parts.append("Maximum value of the table data = " + _one(_v))
    # Breakpoints Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints Minimum")
    if _v in (None, ''):
        parts.append("Minimum value breakpoint data can have = []")
    else:
        parts.append("Minimum value breakpoint data can have = " + _one(_v))
    # Breakpoints Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Breakpoints Maximum")
    if _v in (None, ''):
        parts.append("Maximum value breakpoint data can have = []")
    else:
        parts.append("Maximum value breakpoint data can have = " + _one(_v))
    # Fraction：选择量，按文档取值分支
    _v = _get(values, "Fraction")
    if _v is None:
        parts.append("Fraction data type = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("Fraction data type = Inherit: Inherit via internal rule")
    elif _same(_v, "double"):
        parts.append("Fraction data type = double")
    elif _same(_v, "single"):
        parts.append("Fraction data type = single")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Fraction data type = fixdt(1,16,0)")
    else:
        parts.append("Fraction data type = " + _one(_v))
    # Intermediate results：要填值或数据，取实例值或占位符
    _v = _get(values, "Intermediate results")
    if _v in (None, ''):
        parts.append("Intermediate results data type = Inherit: Same as output")
    else:
        parts.append("Intermediate results data type = " + _one(_v))
    # Output：要填值或数据，取实例值或占位符
    _v = _get(values, "Output")
    if _v in (None, ''):
        parts.append("Output data type = Inherit: Same as input")
    else:
        parts.append("Output data type = " + _one(_v))
    # Output Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Minimum")
    if _v in (None, ''):
        parts.append("Minimum value for range checking = []")
    else:
        parts.append("Minimum value for range checking = " + _one(_v))
    # Output Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Maximum")
    if _v in (None, ''):
        parts.append("Maximum value for range checking = []")
    else:
        parts.append("Maximum value for range checking = " + _one(_v))
    # Internal rule priority：选择量，按文档取值分支
    _v = _get(values, "Internal rule priority")
    if _v is None:
        parts.append("Internal rule for intermediate calculations = Speed")
    elif _same(_v, "Speed"):
        parts.append("Internal rule for intermediate calculations = Speed")
    elif _same(_v, "Precision"):
        parts.append("Internal rule for intermediate calculations = Precision")
    else:
        parts.append("Internal rule for intermediate calculations = " + _one(_v))
    # Require all inputs to have the same data type：开关量，if/else 分支
    _v = _get(values, "Require all inputs to have the same data type")
    if _v is None:
        parts.append("Require all inputs to have the same data type = on")
    elif _on(_v):
        parts.append("Require all inputs to have the same data type = on")
    else:
        parts.append("Require all inputs to have the same data type = off")
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    # Integer rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Integer rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode for fixed-point operations = Simplest")
    else:
        parts.append("Rounding mode for fixed-point operations = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Method of overflow action = off")
    elif _on(_v):
        parts.append("Method of overflow action = on")
    else:
        parts.append("Method of overflow action = off")

