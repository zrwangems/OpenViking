# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vision HDL Toolbox/Analysis & Enhancement/Corner_Detector.md
"""块描述：visionhdl.CornerDetector（Vision HDL Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "visionhdl.CornerDetector"
TITLE = "Corner Detector"
TOOLBOX = "Vision HDL Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vision HDL Toolbox/Analysis & Enhancement/Corner_Detector.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用 FAST 或 Harris 算法查找角点"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Corner Detector 模块通过使用 features-from-accelerated-segment test (FAST) 算法或相交边缘 (Harris) 算法来检测角点。对于每个像素，如果该像素是角点，则模块返回角点度量。如果该像素不是角点，则模块返回像素值零。 FAST 算法会测试角点潜在中心周围的圆形区域。如果一段连续像素比中心加上阈值更亮，或比中心减去阈值更暗，则该测试会检测到角点。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("pixel", "input", "输入像素流 scalar"),
    ("ctrl", "input", "与像素流关联的控制信号 pixelcontrol bus"),
    ("minC", "input", "指示 FAST 算法角点的阈值 nonnegative integer"),
    ("thresh", "input", "指示 Harris 算法角点的阈值 nonnegative integer"),
    ("corner", "output", "指示像素是否为角点的度量 scalar"),
    ("ctrl", "output", "与像素流关联的控制信号 pixelcontrol bus"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Method", "Method", "检测方法", "choice", "FAST 5 of 8"),
    ("Source of minimum contrast value", "Source of minimum contrast value", "用于指示 FAST 算法角点的阈值来源", "choice", "Property"),
    ("MinContrast value", "MinContrast value", "指示", "value", "FAST algorithm 20"),
    ("Source of threshold value", "Source of threshold value", "用于指示 Harris 算法角点的阈值来源", "choice", "Property"),
    ("Threshold value", "Threshold value", "指示", "value", "Harris algorithm 2000"),
    ("Line buffer size", "Line buffer size", "行缓冲区大小", "value", "2048"),
    ("Padding method", "Padding method", "填充方法", "choice", "Symmetric"),
    ("Rounding mode", "Rounding mode", "内部定点计算的舍入方法", "choice", "Floor"),
    ("Saturate on integer overflow", "Saturate on integer overflow", "内部定点计算的溢出操作", "toggle", "off"),
    ("Output", "Output", "角点输出端口的数据类型", "value", "Inherit same as first input"),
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
    # Method：选择量，按文档取值分支
    _v = _get(values, "Method")
    if _v is None:
        parts.append("检测方法 = FAST 5 of 8")
    elif _same(_v, "FAST 5 of 8"):
        parts.append("检测方法 = FAST 5 of 8")
    elif _same(_v, "FAST 7 of 12"):
        parts.append("检测方法 = FAST 7 of 12")
    elif _same(_v, "FAST 9 of 16"):
        parts.append("检测方法 = FAST 9 of 16")
    elif _same(_v, "Harris"):
        parts.append("检测方法 = Harris")
    else:
        parts.append("检测方法 = " + _one(_v))
    # Source of minimum contrast value：选择量，按文档取值分支
    _v = _get(values, "Source of minimum contrast value")
    if _v is None:
        parts.append("用于指示 FAST 算法角点的阈值来源 = Property")
    elif _same(_v, "Property"):
        parts.append("用于指示 FAST 算法角点的阈值来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("用于指示 FAST 算法角点的阈值来源 = Input port")
    else:
        parts.append("用于指示 FAST 算法角点的阈值来源 = " + _one(_v))
    # MinContrast value：要填值或数据，取实例值或占位符
    _v = _get(values, "MinContrast value")
    if _v in (None, ''):
        parts.append("指示 = FAST 算法角点的阈值 20")
    else:
        parts.append("指示 = " + _one(_v))
    # Source of threshold value：选择量，按文档取值分支
    _v = _get(values, "Source of threshold value")
    if _v is None:
        parts.append("用于指示 Harris 算法角点的阈值来源 = Property")
    elif _same(_v, "Property"):
        parts.append("用于指示 Harris 算法角点的阈值来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("用于指示 Harris 算法角点的阈值来源 = Input port")
    else:
        parts.append("用于指示 Harris 算法角点的阈值来源 = " + _one(_v))
    # Threshold value：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold value")
    if _v in (None, ''):
        parts.append("指示 = Harris 算法角点的阈值 2000")
    else:
        parts.append("指示 = " + _one(_v))
    # Line buffer size：要填值或数据，取实例值或占位符
    _v = _get(values, "Line buffer size")
    if _v in (None, ''):
        parts.append("行缓冲区大小 = 2048")
    else:
        parts.append("行缓冲区大小 = " + _one(_v))
    # Padding method：选择量，按文档取值分支
    _v = _get(values, "Padding method")
    if _v is None:
        parts.append("填充方法 = Symmetric")
    elif _same(_v, "Symmetric"):
        parts.append("填充方法 = Symmetric")
    elif _same(_v, "Replicate"):
        parts.append("填充方法 = Replicate")
    elif _same(_v, "Reflection"):
        parts.append("填充方法 = Reflection")
    elif _same(_v, "None"):
        parts.append("填充方法 = None")
    else:
        parts.append("填充方法 = " + _one(_v))
    # Rounding mode：选择量，按文档取值分支
    _v = _get(values, "Rounding mode")
    if _v is None:
        parts.append("内部定点计算的舍入方法 = Floor")
    elif _same(_v, "Floor"):
        parts.append("内部定点计算的舍入方法 = Floor")
    elif _same(_v, "Ceiling"):
        parts.append("内部定点计算的舍入方法 = Ceiling")
    elif _same(_v, "Convergent"):
        parts.append("内部定点计算的舍入方法 = Convergent")
    elif _same(_v, "Nearest"):
        parts.append("内部定点计算的舍入方法 = Nearest")
    elif _same(_v, "Round"):
        parts.append("内部定点计算的舍入方法 = Round")
    elif _same(_v, "Zero"):
        parts.append("内部定点计算的舍入方法 = Zero")
    else:
        parts.append("内部定点计算的舍入方法 = " + _one(_v))
    # Saturate on integer overflow：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("内部定点计算的溢出操作 = 关")
    elif _on(_v):
        parts.append("内部定点计算的溢出操作 = 开")
    else:
        parts.append("内部定点计算的溢出操作 = 关")
    # Output：要填值或数据，取实例值或占位符
    _v = _get(values, "Output")
    if _v in (None, ''):
        parts.append("角点输出端口的数据类型 = Inherit same as first input")
    else:
        parts.append("角点输出端口的数据类型 = " + _one(_v))

