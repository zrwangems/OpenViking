# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Estimation/Linear Prediction/LPC_to_LSF_LSP_Conversion.md
"""块描述：LPC to LSF/LSP Conversion（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "LPC to LSF/LSP Conversion"
TITLE = "LPC to LSF/LSP Conversion"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Estimation/Linear Prediction/LPC_to_LSF_LSP_Conversion.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将线性预测系数转换为线谱对或线谱频率"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "LPC to LSF/LSP Conversion 模块将线性预测系数 (LPC) 转换为线谱对 (LSP) 或线谱频率 (LSF)。将 LPC 转换为 LSF 时，模块输出与 poly2lsf 函数的输出一致。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("A", "input", "线性预测系数 column vector | unoriented vector | matrix"),
    ("LSP", "output", "线谱对 column vector | unoriented vector | matrix"),
    ("LSFn", "output", "归一化到范围 (0 0.5) 内的线谱频率 column vector | unoriented vector | matrix"),
    ("LSFr", "output", "范围 (0 π) 内的线谱频率 column vector | unoriented vector | matrix"),
    ("Status", "output", "输出的有效性状态 scalar | row vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Output", "Output", "转换输出 LSP in range", "choice", "(-1 1)"),
    ("Root finding coarse grid points", "Root finding coarse grid points", "搜索步数", "value", "64"),
    ("Root finding bisection refinement", "Root finding bisection refinement", "二分次数", "value", "4"),
    ("Show output validity status", "Show output validity status", "显示输出有效性状态", "toggle", "off"),
    ("If current output is invalid, overwrite with previous output", "If current output is invalid, overwrite with previous output", "用前一输出覆盖无效输出", "toggle", "off"),
    ("When first output is invalid, overwrite with user-defined values", "When first output is invalid, overwrite with user-defined values", "用用户定义的值覆盖无效的第一个输出", "toggle", "off"),
    ("User-defined LSP/LSF values for overwriting invalid first output", "User-defined LSP/LSF values for overwriting invalid first output", "用户定义的", "value", None),
    ("If first input value is not 1", "If first input value is not 1", "第一个输入值不为 1 时采取的操作", "choice", "Ignore"),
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
    # Output：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("转换输出 LSP in range = (-1 1)")
    elif _same(_v, "(-1 1)"):
        parts.append("转换输出 LSP in range = (-1 1)")
    elif _same(_v, "LSF normalized in range (0 0.5)"):
        parts.append("转换输出 LSP in range = LSF normalized in range (0 0.5)")
    elif _same(_v, "LSF in range (0 pi)"):
        parts.append("转换输出 LSP in range = LSF in range (0 pi)")
    else:
        parts.append("转换输出 LSP in range = " + _one(_v))
    # Root finding coarse grid points：要填值或数据，取实例值或占位符
    _v = _get(values, "Root finding coarse grid points")
    if _v in (None, ''):
        parts.append("搜索步数 = 64")
    else:
        parts.append("搜索步数 = " + _one(_v))
    # Root finding bisection refinement：要填值或数据，取实例值或占位符
    _v = _get(values, "Root finding bisection refinement")
    if _v in (None, ''):
        parts.append("二分次数 = 4")
    else:
        parts.append("二分次数 = " + _one(_v))
    # Show output validity status：开关量，if/else 分支
    _v = _get(values, "Show output validity status")
    if _v is None:
        parts.append("显示输出有效性状态 = 关")
    elif _on(_v):
        parts.append("显示输出有效性状态 = 开")
    else:
        parts.append("显示输出有效性状态 = 关")
    # If current output is invalid, overwrite with previous output：开关量，if/else 分支
    _v = _get(values, "If current output is invalid, overwrite with previous output")
    if _v is None:
        parts.append("用前一输出覆盖无效输出 = 关")
    elif _on(_v):
        parts.append("用前一输出覆盖无效输出 = 开")
    else:
        parts.append("用前一输出覆盖无效输出 = 关")
    # When first output is invalid, overwrite with user-defined values：开关量，if/else 分支
    _v = _get(values, "When first output is invalid, overwrite with user-defined values")
    if _v is None:
        parts.append("用用户定义的值覆盖无效的第一个输出 = 关")
    elif _on(_v):
        parts.append("用用户定义的值覆盖无效的第一个输出 = 开")
    else:
        parts.append("用用户定义的值覆盖无效的第一个输出 = 关")
    # User-defined LSP/LSF values for overwriting invalid first output：要填值或数据，取实例值或占位符
    _v = _get(values, "User-defined LSP/LSF values for overwriting invalid first output")
    if _v not in (None, ''):
        parts.append("用户定义的 = " + _one(_v))
    # If first input value is not 1：选择量，按文档取值分支
    _v = _get(values, "If first input value is not 1")
    if _v is None:
        parts.append("第一个输入值不为 1 时采取的操作 = Ignore")
    elif _same(_v, "Ignore"):
        parts.append("第一个输入值不为 1 时采取的操作 = Ignore")
    elif _same(_v, "Normalize"):
        parts.append("第一个输入值不为 1 时采取的操作 = Normalize")
    elif _same(_v, "Normalize and warn"):
        parts.append("第一个输入值不为 1 时采取的操作 = Normalize and warn")
    elif _same(_v, "Error"):
        parts.append("第一个输入值不为 1 时采取的操作 = Error")
    else:
        parts.append("第一个输入值不为 1 时采取的操作 = " + _one(_v))

