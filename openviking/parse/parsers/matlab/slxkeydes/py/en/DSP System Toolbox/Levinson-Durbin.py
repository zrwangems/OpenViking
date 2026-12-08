# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/DSP System Toolbox/Math Functions/Matrices and Linear Algebra/Linear System Solvers/Levinson_Durbin.md
"""块描述：Levinson-Durbin（DSP System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Levinson-Durbin"
TITLE = "Levinson-Durbin"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "DSP System Toolbox/Math Functions/Matrices and Linear Algebra/Linear System Solvers/Levinson_Durbin.md",
    "DSP System Toolbox/Estimation/Linear Prediction/Levinson_Durbin.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Solve linear system of equations using Levinson-Durbin recursion"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Levinson-Durbin block solves the *n*th-order system of linear equations Ra = b in the cases where: R is a Hermitian, positive-definite, Toeplitz。 matrix. b is identical to the first column of R。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "Input vector | matrix"),
    ("A", "output", "Model coefficients vector | matrix"),
    ("K", "output", "Reflection coefficients vector | matrix"),
    ("P", "output", "Output prediction error power vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Output(s)", "Output(s)", "Output(s)", "choice", "K"),
    ("Output prediction error power (P)", "Output prediction error power (P)", "Output prediction error power", "toggle", "off"),
    ("If the value of lag 0 is zero, A=[1 zeros], K=[zeros], P=0", "If the value of lag 0 is zero, A=[1 zeros], K=[zeros], P=0", "If the value of lag 0 is zero, A=[1 zeros], K=[zeros], P=0", "toggle", "on"),
    ("Rounding mode", "Rounding mode", "Rounding mode", "value", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "Saturate on integer overflow", "toggle", "off"),
    ("Product output", "Product output", "Product output", "choice", "Inherit: Same as input"),
    ("Accumulator", "Accumulator", "Accumulator", "choice", "Inherit: Same as input"),
    ("Polynomial coefficients (A)", "Polynomial coefficients (A)", "Polynomial coefficients data type", "choice", "fixdt(1,16,0)"),
    ("Reflection coefficients (K)", "Reflection coefficients (K)", "Reflection coefficients data type", "choice", "fixdt(1,16,0)"),
    ("Prediction error power (P)", "Prediction error power (P)", "Prediction error power data type", "choice", "Inherit: Same as input"),
    ("Minimum", "Minimum", "Minimum values of polynomial coefficients, reflection coefficients, or prediction error power", "value", "[]"),
    ("Maximum", "Maximum", "Maximum values of polynomial coefficients, reflection coefficients, or prediction error power", "value", "[]"),
    ("Lock data type settings against changes by the fixed-point tools", "Lock data type settings against changes by the fixed-point tools", "Prevent fixed-point tools from overriding data types", "toggle", "off"),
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
    # Output(s)：选择量，按文档取值分支
    _v = _get(values, "Output(s)")
    if _v is None:
        parts.append("Output(s) = K")
    elif _same(_v, "K"):
        parts.append("Output(s) = K")
    elif _same(_v, "A and K"):
        parts.append("Output(s) = A and K")
    elif _same(_v, "A"):
        parts.append("Output(s) = A")
    else:
        parts.append("Output(s) = " + _one(_v))
    # Output prediction error power (P)：开关量，if/else 分支
    _v = _get(values, "Output prediction error power (P)")
    if _v is None:
        parts.append("Output prediction error power = off")
    elif _on(_v):
        parts.append("Output prediction error power = on")
    else:
        parts.append("Output prediction error power = off")
    # If the value of lag 0 is zero, A=[1 zeros], K=[zeros], P=0：开关量，if/else 分支
    _v = _get(values, "If the value of lag 0 is zero, A=[1 zeros], K=[zeros], P=0")
    if _v is None:
        parts.append("If the value of lag 0 is zero, A=[1 zeros], K=[zeros], P=0 = on")
    elif _on(_v):
        parts.append("If the value of lag 0 is zero, A=[1 zeros], K=[zeros], P=0 = on")
    else:
        parts.append("If the value of lag 0 is zero, A=[1 zeros], K=[zeros], P=0 = off")
    # Rounding mode：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("Rounding mode = Floor")
    else:
        parts.append("Rounding mode = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("Saturate on integer overflow = off")
    elif _on(_v):
        parts.append("Saturate on integer overflow = on")
    else:
        parts.append("Saturate on integer overflow = off")
    # Product output：选择量，按文档取值分支
    _v = _get(values, "Product output")
    if _v is None:
        parts.append("Product output = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Product output = Inherit: Same as input")
    elif _same(_v, "numeric type"):
        parts.append("Product output = numeric type")
    else:
        parts.append("Product output = " + _one(_v))
    # Accumulator：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("Accumulator = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Accumulator = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("Accumulator = Inherit: Same as product output")
    elif _same(_v, "numeric type"):
        parts.append("Accumulator = numeric type")
    else:
        parts.append("Accumulator = " + _one(_v))
    # Polynomial coefficients (A)：选择量，按文档取值分支
    _v = _get(values, "Polynomial coefficients (A)")
    if _v is None:
        parts.append("Polynomial coefficients data type = fixdt(1,16,0)")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Polynomial coefficients data type = fixdt(1,16,0)")
    elif _same(_v, "numeric type"):
        parts.append("Polynomial coefficients data type = numeric type")
    else:
        parts.append("Polynomial coefficients data type = " + _one(_v))
    # Reflection coefficients (K)：选择量，按文档取值分支
    _v = _get(values, "Reflection coefficients (K)")
    if _v is None:
        parts.append("Reflection coefficients data type = fixdt(1,16,0)")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("Reflection coefficients data type = fixdt(1,16,0)")
    elif _same(_v, "numeric type"):
        parts.append("Reflection coefficients data type = numeric type")
    else:
        parts.append("Reflection coefficients data type = " + _one(_v))
    # Prediction error power (P)：选择量，按文档取值分支
    _v = _get(values, "Prediction error power (P)")
    if _v is None:
        parts.append("Prediction error power data type = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("Prediction error power data type = Inherit: Same as input")
    elif _same(_v, "numeric type"):
        parts.append("Prediction error power data type = numeric type")
    else:
        parts.append("Prediction error power data type = " + _one(_v))
    # Minimum：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum")
    if _v in (None, ''):
        parts.append("Minimum values of polynomial coefficients, reflection coefficients, or prediction error power = []")
    else:
        parts.append("Minimum values of polynomial coefficients, reflection coefficients, or prediction error power = " + _one(_v))
    # Maximum：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum")
    if _v in (None, ''):
        parts.append("Maximum values of polynomial coefficients, reflection coefficients, or prediction error power = []")
    else:
        parts.append("Maximum values of polynomial coefficients, reflection coefficients, or prediction error power = " + _one(_v))
    # Lock data type settings against changes by the fixed-point tools：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("Prevent fixed-point tools from overriding data types = off")
    elif _on(_v):
        parts.append("Prevent fixed-point tools from overriding data types = on")
    else:
        parts.append("Prevent fixed-point tools from overriding data types = off")

