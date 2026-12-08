# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Estimation/Linear Prediction/Autocorrelation_LPC.md
"""块描述：Autocorrelation LPC（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Autocorrelation LPC"
TITLE = "Autocorrelation LPC"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Estimation/Linear Prediction/Autocorrelation_LPC.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "确定 N 阶前向线性预测器的系数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Autocorrelation LPC 模块通过以最小二乘意义最小化预测误差，确定每个长度为 M 的输入通道 u 中时间序列的 N 步前向线性预测器 的系数。线性预测器是一种 FIR 滤波器，它根据当前和过去的输入预测序列中的下一个值。此技术可应用于滤波器设计、语音编码、频谱分析和系统辨识。 Autocorrelation LPC 模块可以将每个通道的预测误差输出为多项式系数、反射系数或二者。该模块还可以输出每个通道的预测误差功率。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input 1", "input", "输入数组 unoriented vector | column vector | matrix"),
    ("A", "output", "多项式系数 column vector | matrix"),
    ("K", "output", "反射系数 column vector | matrix"),
    ("P", "output", "预测误差功率 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Output(s)", "Output(s)", "预测系数类型", "choice", "A"),
    ("Output prediction error power (P)", "Output prediction error power (P)", "输出预测误差功率", "toggle", "off"),
    ("Inherit prediction order from input dimensions", "Inherit prediction order from input dimensions", "从输入维度继承预测阶数", "toggle", "off"),
    ("Prediction order (N)", "Prediction order (N)", "预测阶数", "value", "1"),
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
        parts.append("预测系数类型 = A")
    elif _same(_v, "A"):
        parts.append("预测系数类型 = A")
    elif _same(_v, "A and K"):
        parts.append("预测系数类型 = A and K")
    elif _same(_v, "K"):
        parts.append("预测系数类型 = K")
    else:
        parts.append("预测系数类型 = " + _one(_v))
    # Output prediction error power (P)：开关量，if/else 分支
    _v = _get(values, "Output prediction error power (P)")
    if _v is None:
        parts.append("输出预测误差功率 = 关")
    elif _on(_v):
        parts.append("输出预测误差功率 = 开")
    else:
        parts.append("输出预测误差功率 = 关")
    # Inherit prediction order from input dimensions：开关量，if/else 分支
    _v = _get(values, "Inherit prediction order from input dimensions")
    if _v is None:
        parts.append("从输入维度继承预测阶数 = 关")
    elif _on(_v):
        parts.append("从输入维度继承预测阶数 = 开")
    else:
        parts.append("从输入维度继承预测阶数 = 关")
    # Prediction order (N)：要填值或数据，取实例值或占位符
    _v = _get(values, "Prediction order (N)")
    if _v in (None, ''):
        parts.append("预测阶数 = 1")
    else:
        parts.append("预测阶数 = " + _one(_v))

