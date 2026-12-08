# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Electrical/Control/SM Control/SM_PSS1A.md
"""块描述：SM PSS1A（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SM PSS1A"
TITLE = "SM PSS1A"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/SM Control/SM_PSS1A.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "离散时间或连续时间单输入 PSS1A 电力系统稳定器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "SM PSS1A 模块实现单输入 PSS1A 电力系统稳定器 (PSS)，该稳定器按照 IEEE 421.5-2016[[1]](smpss1a.html#mw_442d403d-677d-49db-905d-f4804286e869) 保持同步电机 (SM) 的转子角稳定性。通常，您使用 PSS 通过励磁控制来增强电力系统振荡的阻尼。 您可以使用 Sample time (-1 for inherited) 参数在该模块的连续实现和离散实现之间切换。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("V_SI", "input", "转速、频率或功率 scalar"),
    ("V_ST", "output", "稳定转速、频率或功率 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Power system stabilizer (PSS) gain, K_S (pu)", "Power system stabilizer (PSS) gain, K_S (pu)", "电力系统稳定器增益", "value", "3.15"),
    ("PSS denominator constant for second-order block, A_1", "PSS denominator constant for second-order block, A_1", "滤波器常数 1", "value", "0"),
    ("PSS denominator constant for second-order block, A_2", "PSS denominator constant for second-order block, A_2", "滤波器常数 2", "value", "0"),
    ("PSS numerator (lead) compensating time constant, T_1 (s)", "PSS numerator (lead) compensating time constant, T_1 (s)", "超前时间常数 1", "value", "0.76"),
    ("PSS denominator (lag) compensating time constant, T_2 (s)", "PSS denominator (lag) compensating time constant, T_2 (s)", "滞后时间常数 2", "value", "0.01"),
    ("PSS numerator (lead) compensating time constant, T_3 (s)", "PSS numerator (lead) compensating time constant, T_3 (s)", "超前时间常数 3", "value", "0.76"),
    ("PSS denominator (lag) compensating time constant, T_4 (s)", "PSS denominator (lag) compensating time constant, T_4 (s)", "滞后时间常数 4", "value", "0.01"),
    ("PSS washout time constant, T_5 (s)", "PSS washout time constant, T_5 (s)", "Washout 时间常数", "value", "10"),
    ("PSS transducer time constant, T_6 (s)", "PSS transducer time constant, T_6 (s)", "变送器时间常数", "value", "0"),
    ("Maximum PSS output, V_STmax (pu)", "Maximum PSS output, V_STmax (pu)", "最大稳定", "value", "0.09"),
    ("Minimum PSS output, V_STmin (pu)", "Minimum PSS output, V_STmin (pu)", "最小稳定", "value", "-0.09"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "模块采样时间", "value", "-1"),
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
    # Power system stabilizer (PSS) gain, K_S (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Power system stabilizer (PSS) gain, K_S (pu)")
    if _v in (None, ''):
        parts.append("电力系统稳定器增益 = 3.15")
    else:
        parts.append("电力系统稳定器增益 = " + _one(_v))
    # PSS denominator constant for second-order block, A_1：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS denominator constant for second-order block, A_1")
    if _v in (None, ''):
        parts.append("滤波器常数 1 = 0")
    else:
        parts.append("滤波器常数 1 = " + _one(_v))
    # PSS denominator constant for second-order block, A_2：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS denominator constant for second-order block, A_2")
    if _v in (None, ''):
        parts.append("滤波器常数 2 = 0")
    else:
        parts.append("滤波器常数 2 = " + _one(_v))
    # PSS numerator (lead) compensating time constant, T_1 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS numerator (lead) compensating time constant, T_1 (s)")
    if _v in (None, ''):
        parts.append("超前时间常数 1 = 0.76")
    else:
        parts.append("超前时间常数 1 = " + _one(_v))
    # PSS denominator (lag) compensating time constant, T_2 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS denominator (lag) compensating time constant, T_2 (s)")
    if _v in (None, ''):
        parts.append("滞后时间常数 2 = 0.01")
    else:
        parts.append("滞后时间常数 2 = " + _one(_v))
    # PSS numerator (lead) compensating time constant, T_3 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS numerator (lead) compensating time constant, T_3 (s)")
    if _v in (None, ''):
        parts.append("超前时间常数 3 = 0.76")
    else:
        parts.append("超前时间常数 3 = " + _one(_v))
    # PSS denominator (lag) compensating time constant, T_4 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS denominator (lag) compensating time constant, T_4 (s)")
    if _v in (None, ''):
        parts.append("滞后时间常数 4 = 0.01")
    else:
        parts.append("滞后时间常数 4 = " + _one(_v))
    # PSS washout time constant, T_5 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS washout time constant, T_5 (s)")
    if _v in (None, ''):
        parts.append("Washout 时间常数 = 10")
    else:
        parts.append("Washout 时间常数 = " + _one(_v))
    # PSS transducer time constant, T_6 (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "PSS transducer time constant, T_6 (s)")
    if _v in (None, ''):
        parts.append("变送器时间常数 = 0")
    else:
        parts.append("变送器时间常数 = " + _one(_v))
    # Maximum PSS output, V_STmax (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum PSS output, V_STmax (pu)")
    if _v in (None, ''):
        parts.append("最大稳定 = 0.09")
    else:
        parts.append("最大稳定 = " + _one(_v))
    # Minimum PSS output, V_STmin (pu)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum PSS output, V_STmin (pu)")
    if _v in (None, ''):
        parts.append("最小稳定 = -0.09")
    else:
        parts.append("最小稳定 = " + _one(_v))
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("模块采样时间 = -1")
    else:
        parts.append("模块采样时间 = " + _one(_v))

