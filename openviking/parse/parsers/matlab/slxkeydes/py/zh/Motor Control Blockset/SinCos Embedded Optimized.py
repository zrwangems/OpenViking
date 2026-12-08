# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Controls/Math Transforms/SinCos_Embedded_Optimized.md
"""块描述：SinCos Embedded Optimized（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SinCos Embedded Optimized"
TITLE = "SinCos Embedded Optimized"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Controls/Math Transforms/SinCos_Embedded_Optimized.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "实现正弦和余弦函数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "SinCos Embedded Optimized 模块使用指定的位置或相位输入信号实现正弦和余弦函数。 该模块支持 CORDIC、TI IQMATH 和基于查找表的近似方法来计算正弦和余弦信号。下表列出了支持的数据类型、θe 输入单位以及每种近似方法的用例。 该模块允许您为硬件板自动选择优化的近似方法；该硬件板是在包含此模块的 Simulink® 模型的“配置参数”对话框的 Hardware Implementation 选项卡中选择的。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("θ e", "input", "参考电压位置 scalar"),
    ("sin", "output", "正弦电压波形 scalar"),
    ("cos", "output", "余弦电压波形 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Optimize for selected embedded target hardware", "Optimize for selected embedded target hardware", "针对所选硬件优化模块", "toggle", "off"),
    ("Approximation method", "Approximation method", "用于计算正弦和余弦信号的近似方法", "choice", "Lookup"),
    ("Theta units", "Theta units", "θ e 的单位", "choice", "Per-unit"),
    ("Number of data points for lookup table", "Number of data points for lookup table", "查找表数组大小", "value", "1024"),
    ("Table data type", "Table data type", "查找表数组的数据类型", "choice", "Inherit: Inherit via input"),
    ("Number of iterations", "Number of iterations", "CORDIC 算法的迭代次数", "value", "CORDIC algorithm 11"),
    ("Theta data type", "Theta data type", "查找表数组的数据类型", "choice", "fixdt([],16,0)"),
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
    # Optimize for selected embedded target hardware：开关量，if/else 分支
    _v = _get(values, "Optimize for selected embedded target hardware")
    if _v is None:
        parts.append("针对所选硬件优化模块 = 关")
    elif _on(_v):
        parts.append("针对所选硬件优化模块 = 开")
    else:
        parts.append("针对所选硬件优化模块 = 关")
    # Approximation method：选择量，按文档取值分支
    _v = _get(values, "Approximation method")
    if _v is None:
        parts.append("用于计算正弦和余弦信号的近似方法 = Lookup")
    elif _same(_v, "Lookup"):
        parts.append("用于计算正弦和余弦信号的近似方法 = Lookup")
    elif _same(_v, "None"):
        parts.append("用于计算正弦和余弦信号的近似方法 = None")
    elif _same(_v, "CORDIC"):
        parts.append("用于计算正弦和余弦信号的近似方法 = CORDIC")
    elif _same(_v, "TI IQMATH"):
        parts.append("用于计算正弦和余弦信号的近似方法 = TI IQMATH")
    else:
        parts.append("用于计算正弦和余弦信号的近似方法 = " + _one(_v))
    # Theta units：选择量，按文档取值分支
    _v = _get(values, "Theta units")
    if _v is None:
        parts.append("θ e 的单位 = Per-unit")
    elif _same(_v, "Per-unit"):
        parts.append("θ e 的单位 = Per-unit")
    elif _same(_v, "Radians"):
        parts.append("θ e 的单位 = Radians")
    elif _same(_v, "Degrees"):
        parts.append("θ e 的单位 = Degrees")
    else:
        parts.append("θ e 的单位 = " + _one(_v))
    # Number of data points for lookup table：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of data points for lookup table")
    if _v in (None, ''):
        parts.append("查找表数组大小 = 1024")
    else:
        parts.append("查找表数组大小 = " + _one(_v))
    # Table data type：选择量，按文档取值分支
    _v = _get(values, "Table data type")
    if _v is None:
        parts.append("查找表数组的数据类型 = Inherit: Inherit via input")
    elif _same(_v, "Inherit: Inherit via input"):
        parts.append("查找表数组的数据类型 = Inherit: Inherit via input")
    elif _same(_v, "double"):
        parts.append("查找表数组的数据类型 = double")
    elif _same(_v, "single"):
        parts.append("查找表数组的数据类型 = single")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("查找表数组的数据类型 = fixdt(1,16,0)")
    else:
        parts.append("查找表数组的数据类型 = " + _one(_v))
    # Number of iterations：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of iterations")
    if _v in (None, ''):
        parts.append("CORDIC 算法的迭代次数 = 11")
    else:
        parts.append("CORDIC 算法的迭代次数 = " + _one(_v))
    # Theta data type：选择量，按文档取值分支
    _v = _get(values, "Theta data type")
    if _v is None:
        parts.append("查找表数组的数据类型 = fixdt([],16,0)")
    elif _same(_v, "fixdt([],16,0)"):
        parts.append("查找表数组的数据类型 = fixdt([],16,0)")
    elif _same(_v, "double"):
        parts.append("查找表数组的数据类型 = double")
    elif _same(_v, "single"):
        parts.append("查找表数组的数据类型 = single")
    else:
        parts.append("查找表数组的数据类型 = " + _one(_v))

