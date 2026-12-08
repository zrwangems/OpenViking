# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Audio Toolbox/Filters/Multiband_Parametric_EQ.md
"""块描述：audio.simulink.MultibandParametricEQ（Audio Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "audio.simulink.MultibandParametricEQ"
TITLE = "Multiband Parametric EQ"
TOOLBOX = "Audio Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Audio Toolbox/Filters/Multiband_Parametric_EQ.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "多频带参数均衡器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Multiband Parametric EQ 模块使用指定的中心频率、增益和品质因数，对输入的每个通道独立执行多频带参数均衡。您可以将此模块配置为最多 10 个频带。您可以添加低架滤波器和高架滤波器，以及高通（低切）和低通（高切）滤波器。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "均衡器的音频输入 matrix | vector"),
    ("Port_1", "output", "均衡器的音频输出 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("EQ order", "EQ order", "各个均衡器频带的阶数", "value", "2"),
    ("Number of bands", "Number of bands", "均衡器频带数", "value", "3"),
    ("Specify frequencies from input port", "Specify frequencies from input port", "从输入端口指定频率", "toggle", "off"),
    ("Frequencies (Hz)", "Frequencies (Hz)", "均衡器频带的中心频率", "value", "[100,181,325]"),
    ("Specify peak gains from input port", "Specify peak gains from input port", "从输入端口指定峰值增益", "toggle", "off"),
    ("Peak Gains (dB)", "Peak Gains (dB)", "峰值或凹陷滤波器增益", "value", "[0,0,0]"),
    ("Specify quality factors from input port", "Specify quality factors from input port", "从输入端口指定品质因数", "toggle", "off"),
    ("Quality factors", "Quality factors", "均衡器频带的品质因数", "value", "[1.6,1.6,1.6]"),
    ("Inherit sample rate from input", "Inherit sample rate from input", "从输入端口指定采样率", "toggle", "off"),
    ("Input sample rate (Hz)", "Input sample rate (Hz)", "输入采样率", "value", "44100"),
    ("Visualize filter response", "Visualize filter response", "可视化均衡器的幅值响应 button", "action", None),
    ("Variable name", "Variable name", "导出滤波器的变量名", "choice", "myFilt"),
    ("Overwrite variable if it already exists", "Overwrite variable if it already exists", "如果变量已存在则覆盖", "toggle", "on"),
    ("Export filter to workspace", "Export filter to workspace", "将滤波器导出到工作区 button", "action", None),
    ("Add low-shelf filter", "Add low-shelf filter", "向均衡器添加低架滤波器", "toggle", "off"),
    ("Specify low-shelf cutoff from input port", "Specify low-shelf cutoff from input port", "从输入端口指定低架截止频率", "toggle", "off"),
    ("Low-shelf cutoff frequency (Hz)", "Low-shelf cutoff frequency (Hz)", "低架截止频率", "value", "200"),
    ("Specify low-shelf slope from input port", "Specify low-shelf slope from input port", "指定低架斜率", "toggle", "off"),
    ("Low-shelf filter slope", "Low-shelf filter slope", "低架斜率", "value", "1.5"),
    ("Specify low-shelf gain from input port", "Specify low-shelf gain from input port", "从输入端口指定低架增益", "toggle", "off"),
    ("Low-shelf filter gain (dB)", "Low-shelf filter gain (dB)", "低架增益", "value", "0"),
    ("Add high-shelf filter", "Add high-shelf filter", "向均衡器添加高架滤波器", "toggle", "off"),
    ("Specify high-shelf cutoff from input port", "Specify high-shelf cutoff from input port", "从输入端口指定高架截止频率", "toggle", "off"),
    ("High-shelf cutoff frequency (Hz)", "High-shelf cutoff frequency (Hz)", "高架截止频率", "value", "15e3"),
    ("Specify high-shelf slope from input port", "Specify high-shelf slope from input port", "从输入端口指定高架斜率", "toggle", "off"),
    ("High-shelf filter slope", "High-shelf filter slope", "高架斜率", "value", "1.5"),
    ("Specify high-shelf gain from input port", "Specify high-shelf gain from input port", "从输入端口指定高架增益", "toggle", "off"),
    ("High-shelf filter gain (dB)", "High-shelf filter gain (dB)", "高架增益", "value", "0"),
    ("Add lowpass filter", "Add lowpass filter", "向均衡器添加低通滤波器", "toggle", "off"),
    ("Specify lowpass cutoff from input port", "Specify lowpass cutoff from input port", "从输入端口指定低通截止频率", "toggle", "off"),
    ("Lowpass cutoff frequency (Hz)", "Lowpass cutoff frequency (Hz)", "低通截止频率", "value", "18e3"),
    ("Specify lowpass slope from input port", "Specify lowpass slope from input port", "从输入端口指定低通斜率", "toggle", "off"),
    ("Lowpass filter slope", "Lowpass filter slope", "低通斜率", "value", "12"),
    ("Add highpass filter", "Add highpass filter", "向均衡器添加高通滤波器", "toggle", "off"),
    ("Specify highpass cutoff from input port", "Specify highpass cutoff from input port", "从输入端口指定高通截止频率", "toggle", "off"),
    ("Highpass cutoff frequency (Hz)", "Highpass cutoff frequency (Hz)", "高通截止频率", "value", "20"),
    ("Specify highpass slope from input port", "Specify highpass slope from input port", "从输入端口指定高通斜率", "toggle", "off"),
    ("Highpass filter slope", "Highpass filter slope", "高通斜率", "value", "30"),
    ("Oversample", "Oversample", "过采样切换", "toggle", "off"),
    ("Simulate using", "Simulate using", "指定要运行的仿真类型", "choice", "Code generation"),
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
    # EQ order：要填值或数据，取实例值或占位符
    _v = _get(values, "EQ order")
    if _v in (None, ''):
        parts.append("各个均衡器频带的阶数 = 2")
    else:
        parts.append("各个均衡器频带的阶数 = " + _one(_v))
    # Number of bands：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bands")
    if _v in (None, ''):
        parts.append("均衡器频带数 = 3")
    else:
        parts.append("均衡器频带数 = " + _one(_v))
    # Specify frequencies from input port：开关量，if/else 分支
    _v = _get(values, "Specify frequencies from input port")
    if _v is None:
        parts.append("从输入端口指定频率 = 关")
    elif _on(_v):
        parts.append("从输入端口指定频率 = 开")
    else:
        parts.append("从输入端口指定频率 = 关")
    # Frequencies (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequencies (Hz)")
    if _v in (None, ''):
        parts.append("均衡器频带的中心频率 = [100,181,325]")
    else:
        parts.append("均衡器频带的中心频率 = " + _one(_v))
    # Specify peak gains from input port：开关量，if/else 分支
    _v = _get(values, "Specify peak gains from input port")
    if _v is None:
        parts.append("从输入端口指定峰值增益 = 关")
    elif _on(_v):
        parts.append("从输入端口指定峰值增益 = 开")
    else:
        parts.append("从输入端口指定峰值增益 = 关")
    # Peak Gains (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Peak Gains (dB)")
    if _v in (None, ''):
        parts.append("峰值或凹陷滤波器增益 = [0,0,0]")
    else:
        parts.append("峰值或凹陷滤波器增益 = " + _one(_v))
    # Specify quality factors from input port：开关量，if/else 分支
    _v = _get(values, "Specify quality factors from input port")
    if _v is None:
        parts.append("从输入端口指定品质因数 = 关")
    elif _on(_v):
        parts.append("从输入端口指定品质因数 = 开")
    else:
        parts.append("从输入端口指定品质因数 = 关")
    # Quality factors：要填值或数据，取实例值或占位符
    _v = _get(values, "Quality factors")
    if _v in (None, ''):
        parts.append("均衡器频带的品质因数 = [1.6,1.6,1.6]")
    else:
        parts.append("均衡器频带的品质因数 = " + _one(_v))
    # Inherit sample rate from input：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate from input")
    if _v is None:
        parts.append("从输入端口指定采样率 = 关")
    elif _on(_v):
        parts.append("从输入端口指定采样率 = 开")
    else:
        parts.append("从输入端口指定采样率 = 关")
    # Input sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input sample rate (Hz)")
    if _v in (None, ''):
        parts.append("输入采样率 = 44100")
    else:
        parts.append("输入采样率 = " + _one(_v))
    # Visualize filter response：按钮型，只有帮助说明
    parts.append("可视化均衡器的幅值响应")
    # Variable name：选择量，按文档取值分支
    _v = _get(values, "Variable name")
    if _v is None:
        parts.append("导出滤波器的变量名 = myFilt")
    elif _same(_v, "myFilt"):
        parts.append("导出滤波器的变量名 = myFilt")
    elif _same(_v, "valid variable name"):
        parts.append("导出滤波器的变量名 = valid variable name")
    else:
        parts.append("导出滤波器的变量名 = " + _one(_v))
    # Overwrite variable if it already exists：开关量，if/else 分支
    _v = _get(values, "Overwrite variable if it already exists")
    if _v is None:
        parts.append("如果变量已存在则覆盖 = 开")
    elif _on(_v):
        parts.append("如果变量已存在则覆盖 = 开")
    else:
        parts.append("如果变量已存在则覆盖 = 关")
    # Export filter to workspace：按钮型，只有帮助说明
    parts.append("将滤波器导出到工作区")
    # Add low-shelf filter：开关量，if/else 分支
    _v = _get(values, "Add low-shelf filter")
    if _v is None:
        parts.append("向均衡器添加低架滤波器 = 关")
    elif _on(_v):
        parts.append("向均衡器添加低架滤波器 = 开")
    else:
        parts.append("向均衡器添加低架滤波器 = 关")
    # Specify low-shelf cutoff from input port：开关量，if/else 分支
    _v = _get(values, "Specify low-shelf cutoff from input port")
    if _v is None:
        parts.append("从输入端口指定低架截止频率 = 关")
    elif _on(_v):
        parts.append("从输入端口指定低架截止频率 = 开")
    else:
        parts.append("从输入端口指定低架截止频率 = 关")
    # Low-shelf cutoff frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Low-shelf cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("低架截止频率 = 200")
    else:
        parts.append("低架截止频率 = " + _one(_v))
    # Specify low-shelf slope from input port：开关量，if/else 分支
    _v = _get(values, "Specify low-shelf slope from input port")
    if _v is None:
        parts.append("指定低架斜率 = 关")
    elif _on(_v):
        parts.append("指定低架斜率 = 开")
    else:
        parts.append("指定低架斜率 = 关")
    # Low-shelf filter slope：要填值或数据，取实例值或占位符
    _v = _get(values, "Low-shelf filter slope")
    if _v in (None, ''):
        parts.append("低架斜率 = 1.5")
    else:
        parts.append("低架斜率 = " + _one(_v))
    # Specify low-shelf gain from input port：开关量，if/else 分支
    _v = _get(values, "Specify low-shelf gain from input port")
    if _v is None:
        parts.append("从输入端口指定低架增益 = 关")
    elif _on(_v):
        parts.append("从输入端口指定低架增益 = 开")
    else:
        parts.append("从输入端口指定低架增益 = 关")
    # Low-shelf filter gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Low-shelf filter gain (dB)")
    if _v in (None, ''):
        parts.append("低架增益 = 0")
    else:
        parts.append("低架增益 = " + _one(_v))
    # Add high-shelf filter：开关量，if/else 分支
    _v = _get(values, "Add high-shelf filter")
    if _v is None:
        parts.append("向均衡器添加高架滤波器 = 关")
    elif _on(_v):
        parts.append("向均衡器添加高架滤波器 = 开")
    else:
        parts.append("向均衡器添加高架滤波器 = 关")
    # Specify high-shelf cutoff from input port：开关量，if/else 分支
    _v = _get(values, "Specify high-shelf cutoff from input port")
    if _v is None:
        parts.append("从输入端口指定高架截止频率 = 关")
    elif _on(_v):
        parts.append("从输入端口指定高架截止频率 = 开")
    else:
        parts.append("从输入端口指定高架截止频率 = 关")
    # High-shelf cutoff frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "High-shelf cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("高架截止频率 = 15e3")
    else:
        parts.append("高架截止频率 = " + _one(_v))
    # Specify high-shelf slope from input port：开关量，if/else 分支
    _v = _get(values, "Specify high-shelf slope from input port")
    if _v is None:
        parts.append("从输入端口指定高架斜率 = 关")
    elif _on(_v):
        parts.append("从输入端口指定高架斜率 = 开")
    else:
        parts.append("从输入端口指定高架斜率 = 关")
    # High-shelf filter slope：要填值或数据，取实例值或占位符
    _v = _get(values, "High-shelf filter slope")
    if _v in (None, ''):
        parts.append("高架斜率 = 1.5")
    else:
        parts.append("高架斜率 = " + _one(_v))
    # Specify high-shelf gain from input port：开关量，if/else 分支
    _v = _get(values, "Specify high-shelf gain from input port")
    if _v is None:
        parts.append("从输入端口指定高架增益 = 关")
    elif _on(_v):
        parts.append("从输入端口指定高架增益 = 开")
    else:
        parts.append("从输入端口指定高架增益 = 关")
    # High-shelf filter gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "High-shelf filter gain (dB)")
    if _v in (None, ''):
        parts.append("高架增益 = 0")
    else:
        parts.append("高架增益 = " + _one(_v))
    # Add lowpass filter：开关量，if/else 分支
    _v = _get(values, "Add lowpass filter")
    if _v is None:
        parts.append("向均衡器添加低通滤波器 = 关")
    elif _on(_v):
        parts.append("向均衡器添加低通滤波器 = 开")
    else:
        parts.append("向均衡器添加低通滤波器 = 关")
    # Specify lowpass cutoff from input port：开关量，if/else 分支
    _v = _get(values, "Specify lowpass cutoff from input port")
    if _v is None:
        parts.append("从输入端口指定低通截止频率 = 关")
    elif _on(_v):
        parts.append("从输入端口指定低通截止频率 = 开")
    else:
        parts.append("从输入端口指定低通截止频率 = 关")
    # Lowpass cutoff frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lowpass cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("低通截止频率 = 18e3")
    else:
        parts.append("低通截止频率 = " + _one(_v))
    # Specify lowpass slope from input port：开关量，if/else 分支
    _v = _get(values, "Specify lowpass slope from input port")
    if _v is None:
        parts.append("从输入端口指定低通斜率 = 关")
    elif _on(_v):
        parts.append("从输入端口指定低通斜率 = 开")
    else:
        parts.append("从输入端口指定低通斜率 = 关")
    # Lowpass filter slope：要填值或数据，取实例值或占位符
    _v = _get(values, "Lowpass filter slope")
    if _v in (None, ''):
        parts.append("低通斜率 = 12")
    else:
        parts.append("低通斜率 = " + _one(_v))
    # Add highpass filter：开关量，if/else 分支
    _v = _get(values, "Add highpass filter")
    if _v is None:
        parts.append("向均衡器添加高通滤波器 = 关")
    elif _on(_v):
        parts.append("向均衡器添加高通滤波器 = 开")
    else:
        parts.append("向均衡器添加高通滤波器 = 关")
    # Specify highpass cutoff from input port：开关量，if/else 分支
    _v = _get(values, "Specify highpass cutoff from input port")
    if _v is None:
        parts.append("从输入端口指定高通截止频率 = 关")
    elif _on(_v):
        parts.append("从输入端口指定高通截止频率 = 开")
    else:
        parts.append("从输入端口指定高通截止频率 = 关")
    # Highpass cutoff frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Highpass cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("高通截止频率 = 20")
    else:
        parts.append("高通截止频率 = " + _one(_v))
    # Specify highpass slope from input port：开关量，if/else 分支
    _v = _get(values, "Specify highpass slope from input port")
    if _v is None:
        parts.append("从输入端口指定高通斜率 = 关")
    elif _on(_v):
        parts.append("从输入端口指定高通斜率 = 开")
    else:
        parts.append("从输入端口指定高通斜率 = 关")
    # Highpass filter slope：要填值或数据，取实例值或占位符
    _v = _get(values, "Highpass filter slope")
    if _v in (None, ''):
        parts.append("高通斜率 = 30")
    else:
        parts.append("高通斜率 = " + _one(_v))
    # Oversample：开关量，if/else 分支
    _v = _get(values, "Oversample")
    if _v is None:
        parts.append("过采样切换 = 关")
    elif _on(_v):
        parts.append("过采样切换 = 开")
    else:
        parts.append("过采样切换 = 关")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("指定要运行的仿真类型 = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("指定要运行的仿真类型 = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("指定要运行的仿真类型 = Interpreted execution")
    else:
        parts.append("指定要运行的仿真类型 = " + _one(_v))

