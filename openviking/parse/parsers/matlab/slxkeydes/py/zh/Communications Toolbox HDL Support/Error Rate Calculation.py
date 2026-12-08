# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox HDL Support/Comm Sinks/Error_Rate_Calculation.md
"""块描述：Error Rate Calculation（Communications Toolbox HDL Support，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Error Rate Calculation"
TITLE = "Error Rate Calculation"
TOOLBOX = "Communications Toolbox HDL Support"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox HDL Support/Comm Sinks/Error_Rate_Calculation.md",
    "Communications Toolbox/Comm Sinks/Error_Rate_Calculation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算输入数据的误比特率或误符号率"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Error Rate Calculation 模块将来自发送端的输入数据与来自接收端的输入数据进行比较。该模块通过将不相等数据元素对的总数除以来自一个源的输入数据元素总数，以运行统计的方式计算误码率。 由于该模块不考虑输入数据元素之间差值的大小，因此可以使用该模块计算误符号率或误比特率。如果输入为比特，则该模块计算误比特率。如果输入为符号，则该模块计算误符号率。 此图显示了启用所有端口时的模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Tx", "input", "发送数据 scalar | column vector"),
    ("Rx", "input", "接收数据 scalar | column vector"),
    ("Sel", "input", "样本索引 positive integer | column vector of positive integers"),
    ("Rst", "input", "重置错误计数 scalar"),
    ("Out", "output", "发送数据与接收数据之间的差值 column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Receive delay", "Receive delay", "接收信号延迟", "value", "0"),
    ("Computation delay", "Computation delay", "计算延迟", "value", "0"),
    ("Computation mode", "Computation mode", "要考虑的样本", "choice", "Entire frame"),
    ("Selected samples from frame", "Selected samples from frame", "样本索引", "value", "[]"),
    ("Output data", "Output data", "输出数据位置", "choice", "Workspace"),
    ("Variable name", "Variable name", "输出数据变量名称", "value", "ErrorVec"),
    ("Reset port", "Reset port", "用于添加 Rst 输入端口的选项", "toggle", "off"),
    ("Stop simulation", "Stop simulation", "用于在达到指定的错误数或比较次数后停止仿真的选项", "toggle", "off"),
    ("Target number of errors", "Target number of errors", "用于在达到指定的错误数后停止仿真的选项", "value", "100"),
    ("Maximum number of symbols", "Maximum number of symbols", "用于在比较了指定的符号数后停止仿真的选项", "value", "1e6"),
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
    # Receive delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Receive delay")
    if _v in (None, ''):
        parts.append("接收信号延迟 = 0")
    else:
        parts.append("接收信号延迟 = " + _one(_v))
    # Computation delay：要填值或数据，取实例值或占位符
    _v = _get(values, "Computation delay")
    if _v in (None, ''):
        parts.append("计算延迟 = 0")
    else:
        parts.append("计算延迟 = " + _one(_v))
    # Computation mode：选择量，按文档取值分支
    _v = _get(values, "Computation mode")
    if _v is None:
        parts.append("要考虑的样本 = Entire frame")
    elif _same(_v, "Entire frame"):
        parts.append("要考虑的样本 = Entire frame")
    elif _same(_v, "Select samples from mask"):
        parts.append("要考虑的样本 = Select samples from mask")
    elif _same(_v, "Select samples from port"):
        parts.append("要考虑的样本 = Select samples from port")
    else:
        parts.append("要考虑的样本 = " + _one(_v))
    # Selected samples from frame：要填值或数据，取实例值或占位符
    _v = _get(values, "Selected samples from frame")
    if _v in (None, ''):
        parts.append("样本索引 = []")
    else:
        parts.append("样本索引 = " + _one(_v))
    # Output data：选择量，按文档取值分支
    _v = _get(values, "Output data")
    if _v is None:
        parts.append("输出数据位置 = Workspace")
    elif _same(_v, "Workspace"):
        parts.append("输出数据位置 = Workspace")
    elif _same(_v, "Port"):
        parts.append("输出数据位置 = Port")
    else:
        parts.append("输出数据位置 = " + _one(_v))
    # Variable name：要填值或数据，取实例值或占位符
    _v = _get(values, "Variable name")
    if _v in (None, ''):
        parts.append("输出数据变量名称 = ErrorVec")
    else:
        parts.append("输出数据变量名称 = " + _one(_v))
    # Reset port：开关量，if/else 分支
    _v = _get(values, "Reset port")
    if _v is None:
        parts.append("用于添加 Rst 输入端口的选项 = 关")
    elif _on(_v):
        parts.append("用于添加 Rst 输入端口的选项 = 开")
    else:
        parts.append("用于添加 Rst 输入端口的选项 = 关")
    # Stop simulation：开关量，if/else 分支
    _v = _get(values, "Stop simulation")
    if _v is None:
        parts.append("用于在达到指定的错误数或比较次数后停止仿真的选项 = 关")
    elif _on(_v):
        parts.append("用于在达到指定的错误数或比较次数后停止仿真的选项 = 开")
    else:
        parts.append("用于在达到指定的错误数或比较次数后停止仿真的选项 = 关")
    # Target number of errors：要填值或数据，取实例值或占位符
    _v = _get(values, "Target number of errors")
    if _v in (None, ''):
        parts.append("用于在达到指定的错误数后停止仿真的选项 = 100")
    else:
        parts.append("用于在达到指定的错误数后停止仿真的选项 = " + _one(_v))
    # Maximum number of symbols：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of symbols")
    if _v in (None, ''):
        parts.append("用于在比较了指定的符号数后停止仿真的选项 = 1e6")
    else:
        parts.append("用于在比较了指定的符号数后停止仿真的选项 = " + _one(_v))

