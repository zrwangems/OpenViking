# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Feature Extractors/Wavelet_Scattering.md
"""块描述：waveletscattering（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "waveletscattering"
TITLE = "Wavelet Scattering"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Feature Extractors/Wavelet_Scattering.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Simulink 中的小波散射网络建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Wavelet Scattering 模块创建了一个框架，用于在 Simulink® 环境中实现小波时间散射。使用此模块从实数值数据中推导低方差特征，然后在机器学习和深度学习应用中使用这些特征。该模块使用预定义的小波滤波器来计算尺度图，并对尺度图应用平均值滤波器以进行特征提取。有关详细信息，请参阅Wavelet Scattering (Wavelet Toolbox)。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Input", "input", "输入信号 向量 | 矩阵"),
    ("Output", "output", "输出信号 矩阵 | 三维数组"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Signal length (samples)", "信号长度(采样)", "信号长度（以采样为单位）", "value", "1024"),
    ("Overlap length (Samples)", "重叠长度(采样)", "重叠长度（以采样为单位）", "value", "0"),
    ("Specify sample rate", "指定采样率", "指定采样率", "toggle", "off"),
    ("Sample rate (Hz)", "采样率(Hz)", "采样率", "value", "16e3"),
    ("Invariance scale (samples)", "不变性尺度(采样)", "散射变换不变性尺度（以采样为单位）", "value", "512"),
    ("Invariance scale (s)", "不变性尺度(秒)", "散射变换不变性尺度（以秒为单位）", "value", "0.032"),
    ("Quality factors", "质量因子", "散射滤波器组的质量因子", "value", "[ 8, 1 ]"),
    ("Reduce the number of scattering paths", "减少散射路径的数量", "优化散射变换", "toggle", "off"),
    ("Oversampling factor", "过采样因子", "过采样因子", "value", "0"),
    ("Boundary signal extension", "边界信号扩展", "信号扩展方法", "choice", "periodic"),
    ("Include zeroth-order coefficients", "包括零阶系数", "包括零阶系数", "toggle", "off"),
    ("Normalization", "归一化", "系数归一化", "choice", "none"),
    ("Transform", "变换", "系数变换", "choice", "none"),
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
    # 信号长度(采样)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal length (samples)")
    if _v in (None, ''):
        parts.append("信号长度（以采样为单位） = 1024")
    else:
        parts.append("信号长度（以采样为单位） = " + _one(_v))
    # 重叠长度(采样)：要填值或数据，取实例值或占位符
    _v = _get(values, "Overlap length (Samples)")
    if _v in (None, ''):
        parts.append("重叠长度（以采样为单位） = 0")
    else:
        parts.append("重叠长度（以采样为单位） = " + _one(_v))
    # 指定采样率：开关量，if/else 分支
    _v = _get(values, "Specify sample rate")
    if _v is None:
        parts.append("指定采样率 = 关")
    elif _on(_v):
        parts.append("指定采样率 = 开")
    else:
        parts.append("指定采样率 = 关")
    # 采样率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("采样率 = 16e3")
    else:
        parts.append("采样率 = " + _one(_v))
    # 不变性尺度(采样)：要填值或数据，取实例值或占位符
    _v = _get(values, "Invariance scale (samples)")
    if _v in (None, ''):
        parts.append("散射变换不变性尺度（以采样为单位） = 512")
    else:
        parts.append("散射变换不变性尺度（以采样为单位） = " + _one(_v))
    # 不变性尺度(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Invariance scale (s)")
    if _v in (None, ''):
        parts.append("散射变换不变性尺度（以秒为单位） = 0.032")
    else:
        parts.append("散射变换不变性尺度（以秒为单位） = " + _one(_v))
    # 质量因子：要填值或数据，取实例值或占位符
    _v = _get(values, "Quality factors")
    if _v in (None, ''):
        parts.append("散射滤波器组的质量因子 = [ 8, 1 ]")
    else:
        parts.append("散射滤波器组的质量因子 = " + _one(_v))
    # 减少散射路径的数量：开关量，if/else 分支
    _v = _get(values, "Reduce the number of scattering paths")
    if _v is None:
        parts.append("优化散射变换 = 关")
    elif _on(_v):
        parts.append("优化散射变换 = 开")
    else:
        parts.append("优化散射变换 = 关")
    # 过采样因子：要填值或数据，取实例值或占位符
    _v = _get(values, "Oversampling factor")
    if _v in (None, ''):
        parts.append("过采样因子 = 0")
    else:
        parts.append("过采样因子 = " + _one(_v))
    # 边界信号扩展：选择量，按文档取值分支
    _v = _get(values, "Boundary signal extension")
    if _v is None:
        parts.append("信号扩展方法 = 周期性")
    elif _same(_v, "periodic"):
        parts.append("信号扩展方法 = 周期性")
    elif _same(_v, "reflection"):
        parts.append("信号扩展方法 = 翻转")
    else:
        parts.append("信号扩展方法 = " + _one(_v))
    # 包括零阶系数：开关量，if/else 分支
    _v = _get(values, "Include zeroth-order coefficients")
    if _v is None:
        parts.append("包括零阶系数 = 关")
    elif _on(_v):
        parts.append("包括零阶系数 = 开")
    else:
        parts.append("包括零阶系数 = 关")
    # 归一化：选择量，按文档取值分支
    _v = _get(values, "Normalization")
    if _v is None:
        parts.append("系数归一化 = 无")
    elif _same(_v, "none"):
        parts.append("系数归一化 = 无")
    elif _same(_v, "parent"):
        parts.append("系数归一化 = 父级")
    else:
        parts.append("系数归一化 = " + _one(_v))
    # 变换：选择量，按文档取值分支
    _v = _get(values, "Transform")
    if _v is None:
        parts.append("系数变换 = 无")
    elif _same(_v, "none"):
        parts.append("系数变换 = 无")
    elif _same(_v, "log"):
        parts.append("系数变换 = 对数")
    else:
        parts.append("系数变换 = " + _one(_v))

