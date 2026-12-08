# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Audio Toolbox/Filters/Shelving_EQ_Design.md
"""块描述：audio.simulink.ShelvingEqualizerDesign（Audio Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "audio.simulink.ShelvingEqualizerDesign"
TITLE = "Shelving EQ Design"
TOOLBOX = "Audio Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Audio Toolbox/Filters/Shelving_EQ_Design.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "设计可调搁架式均衡器系数"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Shelving Equalizer Design 模块设计具有指定增益、斜率和截止频率的搁架式均衡器。您可以选择设计低搁架或高搁架均衡器。该模块输出二阶节 (SOS) 滤波器的系数，您可以将这些系数与 Second-Order Section Filter 模块配合使用来对音频信号进行滤波。您可以在仿真期间调节滤波器参数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("G", "input", "峰值增益 (dB) real scalar"),
    ("S", "input", "斜率系数 positive scalar"),
    ("Fc", "input", "归一化截止频率 scalar in range [0,1]"),
    ("T", "input", "滤波器类型 0 (low-shelf) | 1 (high-shelf)"),
    ("Num", "output", "分子滤波器系数 three-element row vector"),
    ("Den", "output", "分母滤波器系数 three-element row vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Smooth tuned filter parameters", "Smooth tuned filter parameters", "调节时平滑滤波器参数", "toggle", "off"),
    ("Smoothing factor", "Smoothing factor", "调节后参数的平滑因子", "value", "0.6"),
    ("Specify peak gain from input port", "Specify peak gain from input port", "使用附加输入端口指定增益", "toggle", "off"),
    ("Peak gain (dB)", "Peak gain (dB)", "峰值增益", "value", "(dB) 0"),
    ("Specify slope coefficient from input port", "Specify slope coefficient from input port", "使用附加输入端口指定斜率系数", "toggle", "off"),
    ("Slope coefficient", "Slope coefficient", "斜率系数", "value", "1.5"),
    ("Specify normalized cutoff frequency from input port", "Specify normalized cutoff frequency from input port", "使用附加输入端口指定归一化截止频率", "toggle", "off"),
    ("Normalized cutoff frequency", "Normalized cutoff frequency", "归一化截止频率", "value", "0.1"),
    ("Specify filter type from input port", "Specify filter type from input port", "使用附加输入端口指定滤波器类型", "toggle", "off"),
    ("Filter type", "Filter type", "搁架式均衡器类型", "choice", "low"),
    ("Output data type", "Output data type", "输出系数的数据类型", "choice", "double"),
    ("Sample time", "Sample time", "模块的采样时间", "value", "-1"),
    ("Simulate using", "Simulate using", "指定要运行的仿真类型", "choice", "Interpreted execution"),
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
    # Smooth tuned filter parameters：开关量，if/else 分支
    _v = _get(values, "Smooth tuned filter parameters")
    if _v is None:
        parts.append("调节时平滑滤波器参数 = 关")
    elif _on(_v):
        parts.append("调节时平滑滤波器参数 = 开")
    else:
        parts.append("调节时平滑滤波器参数 = 关")
    # Smoothing factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Smoothing factor")
    if _v in (None, ''):
        parts.append("调节后参数的平滑因子 = 0.6")
    else:
        parts.append("调节后参数的平滑因子 = " + _one(_v))
    # Specify peak gain from input port：开关量，if/else 分支
    _v = _get(values, "Specify peak gain from input port")
    if _v is None:
        parts.append("使用附加输入端口指定增益 = 关")
    elif _on(_v):
        parts.append("使用附加输入端口指定增益 = 开")
    else:
        parts.append("使用附加输入端口指定增益 = 关")
    # Peak gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Peak gain (dB)")
    if _v in (None, ''):
        parts.append("峰值增益 = (dB) 0")
    else:
        parts.append("峰值增益 = " + _one(_v))
    # Specify slope coefficient from input port：开关量，if/else 分支
    _v = _get(values, "Specify slope coefficient from input port")
    if _v is None:
        parts.append("使用附加输入端口指定斜率系数 = 关")
    elif _on(_v):
        parts.append("使用附加输入端口指定斜率系数 = 开")
    else:
        parts.append("使用附加输入端口指定斜率系数 = 关")
    # Slope coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Slope coefficient")
    if _v in (None, ''):
        parts.append("斜率系数 = 1.5")
    else:
        parts.append("斜率系数 = " + _one(_v))
    # Specify normalized cutoff frequency from input port：开关量，if/else 分支
    _v = _get(values, "Specify normalized cutoff frequency from input port")
    if _v is None:
        parts.append("使用附加输入端口指定归一化截止频率 = 关")
    elif _on(_v):
        parts.append("使用附加输入端口指定归一化截止频率 = 开")
    else:
        parts.append("使用附加输入端口指定归一化截止频率 = 关")
    # Normalized cutoff frequency：要填值或数据，取实例值或占位符
    _v = _get(values, "Normalized cutoff frequency")
    if _v in (None, ''):
        parts.append("归一化截止频率 = 0.1")
    else:
        parts.append("归一化截止频率 = " + _one(_v))
    # Specify filter type from input port：开关量，if/else 分支
    _v = _get(values, "Specify filter type from input port")
    if _v is None:
        parts.append("使用附加输入端口指定滤波器类型 = 关")
    elif _on(_v):
        parts.append("使用附加输入端口指定滤波器类型 = 开")
    else:
        parts.append("使用附加输入端口指定滤波器类型 = 关")
    # Filter type：选择量，按文档取值分支
    _v = _get(values, "Filter type")
    if _v is None:
        parts.append("搁架式均衡器类型 = low")
    elif _same(_v, "low"):
        parts.append("搁架式均衡器类型 = low")
    elif _same(_v, "high"):
        parts.append("搁架式均衡器类型 = high")
    else:
        parts.append("搁架式均衡器类型 = " + _one(_v))
    # Output data type：选择量，按文档取值分支
    _v = _get(values, "Output data type")
    if _v is None:
        parts.append("输出系数的数据类型 = double")
    elif _same(_v, "double"):
        parts.append("输出系数的数据类型 = double")
    elif _same(_v, "single"):
        parts.append("输出系数的数据类型 = single")
    else:
        parts.append("输出系数的数据类型 = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v in (None, ''):
        parts.append("模块的采样时间 = -1")
    else:
        parts.append("模块的采样时间 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("指定要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("指定要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("指定要运行的仿真类型 = Code generation")
    else:
        parts.append("指定要运行的仿真类型 = " + _one(_v))

