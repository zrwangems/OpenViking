# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Math Operations/Magnitude_Angle_to_Complex.md
"""块描述：MagnitudeAngleToComplex（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "MagnitudeAngleToComplex"
TITLE = "Magnitude-Angle to Complex"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Math Operations/Magnitude_Angle_to_Complex.md",
    "HDL Coder/Math Operations/Magnitude_Angle_to_Complex.md",
    "HDL Coder/HDL Floating Point Operations/Magnitude_Angle_to_Complex.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将幅值和/或相位角信号转换为复信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Magnitude-Angle to Complex 模块可将幅值和相位角输入转换为复数输出。角度输入必须以弧度为单位。 当有两个模块输入时，模块支持输入维度的以下组合： 两个输入具有相同的维度、一个输入为标量，另一个为 n 维数组。 如果模块输入为数组，则输出是复信号数组。幅值输入向量的元素映射到对应的复数输出元素的幅值。同样，角度输入向量的元素映射到对应的复数输出元素的角度。如果一个输入是标量，它将映射到所有复数输出信号的对应分量（幅值或角度）。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("|u|", "input", "幅值 标量 | 向量 | 矩阵"),
    ("∠u", "input", "相位角弧度 标量 | 向量 | 矩阵"),
    ("Port_1", "input", "幅值或相位角弧度 标量 | 向量 | 矩阵"),
    ("Port_1", "output", "复信号 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Input", "输入", "输入类型", "choice", "Magnitude"),
    ("Angle", "角度", "输出的相位角", "value", "0"),
    ("Magnitude", "幅值", "输出的幅值", "value", "0"),
    ("Approximation method", "逼近方法", "CORDIC 或无", "choice", "None"),
    ("Number of iterations", "迭代次数", "CORDIC 算法的迭代次数", "value", "CORDIC algorithm 11"),
    ("Scale output by reciprocal of gain factor", "按增益因子的倒数缩放输出", "缩放复数输出的实部和虚部", "toggle", "on"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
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
    # 输入：选择量，按文档取值分支
    _v = _get(values, "Input")
    if _v is None:
        parts.append("输入类型 = 幅值")
    elif _same(_v, "Magnitude"):
        parts.append("输入类型 = 幅值")
    elif _same(_v, "Angle"):
        parts.append("输入类型 = 角度")
    elif _same(_v, "Magnitude and angle"):
        parts.append("输入类型 = 幅值和角度")
    else:
        parts.append("输入类型 = " + _one(_v))
    # 角度：要填值或数据，取实例值或占位符
    _v = _get(values, "Angle")
    if _v in (None, ''):
        parts.append("输出的相位角 = 0")
    else:
        parts.append("输出的相位角 = " + _one(_v))
    # 幅值：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnitude")
    if _v in (None, ''):
        parts.append("输出的幅值 = 0")
    else:
        parts.append("输出的幅值 = " + _one(_v))
    # 逼近方法：选择量，按文档取值分支
    _v = _get(values, "Approximation method")
    if _v is None:
        parts.append("CORDIC 或无 = 无")
    elif _same(_v, "None"):
        parts.append("CORDIC 或无 = 无")
    elif _same(_v, "CORDIC"):
        parts.append("CORDIC 或无 = CORDIC")
    else:
        parts.append("CORDIC 或无 = " + _one(_v))
    # 迭代次数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of iterations")
    if _v in (None, ''):
        parts.append("CORDIC 算法的迭代次数 = 11")
    else:
        parts.append("CORDIC 算法的迭代次数 = " + _one(_v))
    # 按增益因子的倒数缩放输出：开关量，if/else 分支
    _v = _get(values, "Scale output by reciprocal of gain factor")
    if _v is None:
        parts.append("缩放复数输出的实部和虚部 = 开")
    elif _on(_v):
        parts.append("缩放复数输出的实部和虚部 = 开")
    else:
        parts.append("缩放复数输出的实部和虚部 = 关")
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的时间间隔 = -1")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))

