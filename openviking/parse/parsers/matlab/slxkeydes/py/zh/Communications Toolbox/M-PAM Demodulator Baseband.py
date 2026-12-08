# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox/Modulation/Digital Baseband Modulation/PAM_QAM/M_PAM_Demodulator_Baseband.md
"""块描述：M-PAM Demodulator Baseband（Communications Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "M-PAM Demodulator Baseband"
TITLE = "M-PAM Demodulator Baseband"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox/Modulation/Digital Baseband Modulation/PAM_QAM/M_PAM_Demodulator_Baseband.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "解调 M-PAM 调制数据"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "M-PAM Demodulator Baseband 模块解调使用 M 进制脉冲幅度调制进行调制的信号。 注意 所有功率值均假定标称阻抗为 1 欧姆。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "M-PAM 调制信号 scalar | column vector"),
    ("Out", "output", "解调信号 scalar | vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("M-ary number", "M-ary number", "调制阶数", "value", "4"),
    ("Output type", "Output type", "输出类型", "value", None),
    ("Constellation ordering", "Constellation ordering", "符号的映射顺序", "choice", "Binary"),
    ("Normalization method", "Normalization method", "星座的缩放方法", "choice", "Min. distance between symbols"),
    ("Minimum distance", "Minimum distance", "两个最近星座点之间的距离", "value", "2"),
    ("Average power, referenced to 1 ohm (watts)", "Average power, referenced to 1 ohm (watts)", "平均功率", "value", "1"),
    ("Peak power, referenced to 1 ohm (watts)", "Peak power, referenced to 1 ohm (watts)", "最大功率", "value", "1"),
    ("Output data type", "Output data type", "输出数据类型", "value", "Inherit via internal rule"),
    ("Denormalization factor", "Denormalization factor", "反归一化因子数据类型", "choice", "Inherit: Same word length as input"),
    ("Product output", "Product output", "乘积输出数据类型", "choice", "Inherit: Inherit via internal rule"),
    ("Rounding mode", "Rounding mode", "定点运算的舍入模式", "choice", "Wrap"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "对整数溢出进行饱和的选项", "toggle", "off"),
    ("Sum", "Sum", "求和数据类型", "choice", "Inherit: Inherit via internal rule"),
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
    # M-ary number：要填值或数据，取实例值或占位符
    _v = _get(values, "M-ary number")
    if _v in (None, ''):
        parts.append("调制阶数 = 4")
    else:
        parts.append("调制阶数 = " + _one(_v))
    # Output type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output type")
    if _v not in (None, ''):
        parts.append("输出类型 = " + _one(_v))
    # Constellation ordering：选择量，按文档取值分支
    _v = _get(values, "Constellation ordering")
    if _v is None:
        parts.append("符号的映射顺序 = Binary")
    elif _same(_v, "Binary"):
        parts.append("符号的映射顺序 = Binary")
    elif _same(_v, "Gray"):
        parts.append("符号的映射顺序 = Gray")
    else:
        parts.append("符号的映射顺序 = " + _one(_v))
    # Normalization method：选择量，按文档取值分支
    _v = _get(values, "Normalization method")
    if _v is None:
        parts.append("星座的缩放方法 = Min. distance between symbols")
    elif _same(_v, "Min. distance between symbols"):
        parts.append("星座的缩放方法 = Min. distance between symbols")
    elif _same(_v, "Average Power"):
        parts.append("星座的缩放方法 = Average Power")
    elif _same(_v, "Peak Power"):
        parts.append("星座的缩放方法 = Peak Power")
    else:
        parts.append("星座的缩放方法 = " + _one(_v))
    # Minimum distance：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum distance")
    if _v in (None, ''):
        parts.append("两个最近星座点之间的距离 = 2")
    else:
        parts.append("两个最近星座点之间的距离 = " + _one(_v))
    # Average power, referenced to 1 ohm (watts)：要填值或数据，取实例值或占位符
    _v = _get(values, "Average power, referenced to 1 ohm (watts)")
    if _v in (None, ''):
        parts.append("平均功率 = 1")
    else:
        parts.append("平均功率 = " + _one(_v))
    # Peak power, referenced to 1 ohm (watts)：要填值或数据，取实例值或占位符
    _v = _get(values, "Peak power, referenced to 1 ohm (watts)")
    if _v in (None, ''):
        parts.append("最大功率 = 1")
    else:
        parts.append("最大功率 = " + _one(_v))
    # Output data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Output data type")
    if _v in (None, ''):
        parts.append("输出数据类型 = Inherit via internal rule")
    else:
        parts.append("输出数据类型 = " + _one(_v))
    # Denormalization factor：选择量，按文档取值分支
    _v = _get(values, "Denormalization factor")
    if _v is None:
        parts.append("反归一化因子数据类型 = Inherit: Same word length as input")
    elif _same(_v, "Inherit: Same word length as input"):
        parts.append("反归一化因子数据类型 = Inherit: Same word length as input")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("反归一化因子数据类型 = fixdt(1,16)")
    else:
        parts.append("反归一化因子数据类型 = " + _one(_v))
    # Product output：选择量，按文档取值分支
    _v = _get(values, "Product output")
    if _v is None:
        parts.append("乘积输出数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("乘积输出数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("乘积输出数据类型 = fixdt(1,16)")
    else:
        parts.append("乘积输出数据类型 = " + _one(_v))
    # Rounding mode：选择量，按文档取值分支
    _v = _get(values, "Rounding mode")
    if _v is None:
        parts.append("定点运算的舍入模式 = Wrap")
    elif _same(_v, "Wrap"):
        parts.append("定点运算的舍入模式 = Wrap")
    elif _same(_v, "Saturate"):
        parts.append("定点运算的舍入模式 = Saturate")
    else:
        parts.append("定点运算的舍入模式 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("对整数溢出进行饱和的选项 = 关")
    elif _on(_v):
        parts.append("对整数溢出进行饱和的选项 = 开")
    else:
        parts.append("对整数溢出进行饱和的选项 = 关")
    # Sum：选择量，按文档取值分支
    _v = _get(values, "Sum")
    if _v is None:
        parts.append("求和数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("求和数据类型 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("求和数据类型 = Inherit: Same as product output")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("求和数据类型 = fixdt(1,16)")
    else:
        parts.append("求和数据类型 = " + _one(_v))

