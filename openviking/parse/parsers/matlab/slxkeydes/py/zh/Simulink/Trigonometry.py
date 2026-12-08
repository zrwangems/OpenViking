# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Math Operations/Trigonometric_Function.md
"""块描述：Trigonometry（Simulink，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Trigonometry"
TITLE = "Trigonometric Function"
TOOLBOX = "Simulink"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Math Operations/Trigonometric_Function.md",
    "Simulink/Quick Insert/Math Operations/Acos.md",
    "Simulink/Quick Insert/Math Operations/Acosh.md",
    "Simulink/Quick Insert/Math Operations/Asin.md",
    "Simulink/Quick Insert/Math Operations/Asinh.md",
    "Simulink/Quick Insert/Math Operations/Atan.md",
    "Simulink/Quick Insert/Math Operations/Atan2.md",
    "Simulink/Quick Insert/Math Operations/Atan2_Cordic.md",
    "Simulink/Quick Insert/Math Operations/Atanh.md",
    "Simulink/Quick Insert/Math Operations/Cos.md",
    "Simulink/Quick Insert/Math Operations/Cos_Cordic.md",
    "Simulink/Quick Insert/Math Operations/Cos_jSin.md",
    "Simulink/Quick Insert/Math Operations/Cosh.md",
    "Simulink/Quick Insert/Math Operations/Sin.md",
    "Simulink/Quick Insert/Math Operations/SinCos.md",
    "Simulink/Quick Insert/Math Operations/SinCos_Cordic.md",
    "Simulink/Quick Insert/Math Operations/Sin_Cordic.md",
    "Simulink/Quick Insert/Math Operations/Sinh.md",
    "Simulink/Quick Insert/Math Operations/Tan.md",
    "Simulink/Quick Insert/Math Operations/Tanh.md",
    "HDL Coder/HDL Floating Point Operations/ACosh.md",
    "HDL Coder/HDL Floating Point Operations/ASinh.md",
    "HDL Coder/HDL Floating Point Operations/ATanh.md",
    "HDL Coder/HDL Floating Point Operations/Acos.md",
    "HDL Coder/HDL Floating Point Operations/Asin.md",
    "HDL Coder/HDL Floating Point Operations/Atan.md",
    "HDL Coder/HDL Floating Point Operations/Cosh.md",
    "HDL Coder/HDL Floating Point Operations/Sinh.md",
    "HDL Coder/HDL Floating Point Operations/Tan.md",
    "HDL Coder/HDL Floating Point Operations/Tanh.md",
    "HDL Coder/Math Operations/Trigonometric_Function.md",
    "HDL Coder/HDL Floating Point Operations/Atan2.md",
    "HDL Coder/HDL Floating Point Operations/Cos.md",
    "HDL Coder/HDL Floating Point Operations/Sin.md",
    "HDL Coder/HDL Floating Point Operations/Sincos.md",
    "HDL Coder/HDL Floating Point Operations/cos_jsin.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "指定应用于输入信号的三角函数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Trigonometric Function 模块执行常见的三角函数，并以 rad 或 rev 为单位输出结果。 可以从函数下拉列表中选择以下函数之一。 CORDIC 是 COordinate Rotation DIgital Computer（坐标旋转数字计算方法）的缩写。基于吉文斯旋转的 CORDIC 算法是最节省硬件资源的可用算法之一，因为它只需进行迭代移位相加运算。有关详细信息，请参阅详细信息。模块输入有进一步的要求。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 标量 | 向量 | 矩阵"),
    ("Port_2", "input", "atan2 的函数参量的 x 轴坐标，即实部 标量 | 向量 | 矩阵"),
    ("Port_1", "output", "指定输入信号的三角函数 标量 | 向量 | 矩阵"),
    ("sin", "output", "输入信号的正弦 标量 | 向量 | 矩阵"),
    ("cos", "output", "输入信号的余弦 标量 | 向量 | 矩阵"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通", "多维信号", "可变大小信号")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Function", "函数", "三角函数", "value", "sin"),
    ("Approximation method", "逼近方法", "CORDIC、查找或无", "choice", "None"),
    ("Interpolation method", "插值方法", "断点值之间插值的方法", "choice", "Linear point-slope"),
    ("Number of iterations", "迭代次数", "CORDIC 算法的迭代次数", "value", "CORDIC algorithm 11"),
    ("Angle unit", "角度单位", "角度单位", "choice", "radian"),
    ("Number of data points", "数据点数", "查找表的数据点数", "value", "16"),
    ("Output signal type", "输出信号类型", "输出信号的复/实性", "choice", "auto"),
    ("Remove protection against out-of-range input", "删除防止超范围输入的代码", "删除防止超范围输入的代码", "toggle", "off"),
    ("Sample time (-1 for inherited)", "采样时间(-1 表示继承)", "采样之间的时间间隔", "value", "-1"),
    ("Table data type", "表数据类型", "表的数据类型", "choice", "Inherit: Inherit via input"),
    ("Mode", "模式", "要指定的数据的类别", "value", "Inherit"),
    ("Signedness", "符号性", "指定有符号或无符号", "choice", "Signed"),
    ("Scaling", "定标", "定标定点数据的方法 二进制小数点", "value", None),
    ("Data type override", "数据类型覆盖", "为此信号指定数据类型覆盖模式", "choice", "Inherit"),
    ("Word length", "字长", "存储量化整数的字的位大小", "value", "16"),
    ("Fraction length", "小数长度", "指定定点数据类型的小数长度", "value", "0"),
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
    # 函数：要填值或数据，取实例值或占位符
    _v = _get(values, "Function")
    if _v in (None, ''):
        parts.append("三角函数 = sin")
    else:
        parts.append("三角函数 = " + _one(_v))
    # 逼近方法：选择量，按文档取值分支
    _v = _get(values, "Approximation method")
    if _v is None:
        parts.append("CORDIC、查找或无 = 无")
    elif _same(_v, "None"):
        parts.append("CORDIC、查找或无 = 无")
    elif _same(_v, "CORDIC"):
        parts.append("CORDIC、查找或无 = CORDIC")
    elif _same(_v, "Lookup"):
        parts.append("CORDIC、查找或无 = 查找")
    else:
        parts.append("CORDIC、查找或无 = " + _one(_v))
    # 插值方法：选择量，按文档取值分支
    _v = _get(values, "Interpolation method")
    if _v is None:
        parts.append("断点值之间插值的方法 = 线性点-斜率")
    elif _same(_v, "Linear point-slope"):
        parts.append("断点值之间插值的方法 = 线性点-斜率")
    elif _same(_v, "Flat"):
        parts.append("断点值之间插值的方法 = 均一")
    else:
        parts.append("断点值之间插值的方法 = " + _one(_v))
    # 迭代次数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of iterations")
    if _v in (None, ''):
        parts.append("CORDIC 算法的迭代次数 = 11")
    else:
        parts.append("CORDIC 算法的迭代次数 = " + _one(_v))
    # 角度单位：选择量，按文档取值分支
    _v = _get(values, "Angle unit")
    if _v is None:
        parts.append("角度单位 = radian")
    elif _same(_v, "radian"):
        parts.append("角度单位 = radian")
    elif _same(_v, "revolution"):
        parts.append("角度单位 = revolution")
    else:
        parts.append("角度单位 = " + _one(_v))
    # 数据点数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of data points")
    if _v in (None, ''):
        parts.append("查找表的数据点数 = 16")
    else:
        parts.append("查找表的数据点数 = " + _one(_v))
    # 输出信号类型：选择量，按文档取值分支
    _v = _get(values, "Output signal type")
    if _v is None:
        parts.append("输出信号的复/实性 = 自动")
    elif _same(_v, "auto"):
        parts.append("输出信号的复/实性 = 自动")
    elif _same(_v, "real"):
        parts.append("输出信号的复/实性 = 实数")
    elif _same(_v, "complex"):
        parts.append("输出信号的复/实性 = 复")
    else:
        parts.append("输出信号的复/实性 = " + _one(_v))
    # 删除防止超范围输入的代码：开关量，if/else 分支
    _v = _get(values, "Remove protection against out-of-range input")
    if _v is None:
        parts.append("删除防止超范围输入的代码 = 关")
    elif _on(_v):
        parts.append("删除防止超范围输入的代码 = 开")
    else:
        parts.append("删除防止超范围输入的代码 = 关")
    # 采样时间(-1 表示继承)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("采样之间的时间间隔 = -1")
    else:
        parts.append("采样之间的时间间隔 = " + _one(_v))
    # 表数据类型：选择量，按文档取值分支
    _v = _get(values, "Table data type")
    if _v is None:
        parts.append("表的数据类型 = 继承: 从输入继承")
    elif _same(_v, "Inherit: Inherit via input"):
        parts.append("表的数据类型 = 继承: 从输入继承")
    elif _same(_v, "double"):
        parts.append("表的数据类型 = double")
    elif _same(_v, "single"):
        parts.append("表的数据类型 = single")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("表的数据类型 = fixdt(1,16,0)")
    else:
        parts.append("表的数据类型 = " + _one(_v))
    # 模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Mode")
    if _v in (None, ''):
        parts.append("要指定的数据的类别 = 继承")
    else:
        parts.append("要指定的数据的类别 = " + _one(_v))
    # 符号性：选择量，按文档取值分支
    _v = _get(values, "Signedness")
    if _v is None:
        parts.append("指定有符号或无符号 = Signed")
    elif _same(_v, "Signed"):
        parts.append("指定有符号或无符号 = Signed")
    elif _same(_v, "Unsigned"):
        parts.append("指定有符号或无符号 = Unsigned")
    else:
        parts.append("指定有符号或无符号 = " + _one(_v))
    # 定标：要填值或数据，取实例值或占位符
    _v = _get(values, "Scaling")
    if _v not in (None, ''):
        parts.append("定标定点数据的方法 二进制小数点 = " + _one(_v))
    # 数据类型覆盖：选择量，按文档取值分支
    _v = _get(values, "Data type override")
    if _v is None:
        parts.append("为此信号指定数据类型覆盖模式 = Inherit")
    elif _same(_v, "Inherit"):
        parts.append("为此信号指定数据类型覆盖模式 = Inherit")
    elif _same(_v, "Off"):
        parts.append("为此信号指定数据类型覆盖模式 = Off")
    else:
        parts.append("为此信号指定数据类型覆盖模式 = " + _one(_v))
    # 字长：要填值或数据，取实例值或占位符
    _v = _get(values, "Word length")
    if _v in (None, ''):
        parts.append("存储量化整数的字的位大小 = 16")
    else:
        parts.append("存储量化整数的字的位大小 = " + _one(_v))
    # 小数长度：要填值或数据，取实例值或占位符
    _v = _get(values, "Fraction length")
    if _v in (None, ''):
        parts.append("指定定点数据类型的小数长度 = 0")
    else:
        parts.append("指定定点数据类型的小数长度 = " + _one(_v))

