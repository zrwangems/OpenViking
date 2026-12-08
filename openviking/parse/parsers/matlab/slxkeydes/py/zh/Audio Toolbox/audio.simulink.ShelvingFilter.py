# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Audio Toolbox/Filters/Shelving_Filter.md
"""块描述：audio.simulink.ShelvingFilter（Audio Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "audio.simulink.ShelvingFilter"
TITLE = "Shelving Filter"
TOOLBOX = "Audio Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Audio Toolbox/Filters/Shelving_Filter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "二阶 IIR 搁架式滤波器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Shelving Filter 模块对输入信号应用搁架式滤波器。搁架式滤波器会提升或衰减输入信号在给定截止频率以上或以下的频谱。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("x", "input", "输入信号 column vector | matrix"),
    ("G", "input", "峰值增益 (dB) real scalar"),
    ("S", "input", "斜率 positive scalar"),
    ("F", "input", "截止频率 nonnegative scalar"),
    ("Port_1", "output", "输出信号 column vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Specify gain from input port", "Specify gain from input port", "使用附加输入端口指定增益", "toggle", "off"),
    ("Gain (dB)", "Gain (dB)", "峰值增益", "value", "(dB) 0"),
    ("Specify slope from input port", "Specify slope from input port", "使用附加输入端口指定斜率", "toggle", "off"),
    ("Slope", "Slope", "滤波器斜率", "value", "1.5"),
    ("Specify cutoff frequency from input port", "Specify cutoff frequency from input port", "使用附加输入端口指定截止频率", "toggle", "off"),
    ("Cutoff frequency (Hz)", "Cutoff frequency (Hz)", "滤波器截止频率", "value", "200"),
    ("Type", "Type", "滤波器类型", "choice", "lowpass"),
    ("Inherit sample rate from input", "Inherit sample rate from input", "指定输入采样率的来源", "toggle", "off"),
    ("Input sample rate (Hz)", "Input sample rate (Hz)", "输入的采样率", "value", "44100"),
    ("Visualize filter response", "Visualize filter response", "打开绘图以可视化滤波器响应 button", "action", None),
    ("Variable name", "Variable name", "导出滤波器的变量名", "choice", "myFilt"),
    ("Overwrite variable if it already exists", "Overwrite variable if it already exists", "如果变量已存在则覆盖", "toggle", "on"),
    ("Export filter to workspace", "Export filter to workspace", "将滤波器导出到工作区 button", "action", None),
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
    # Specify gain from input port：开关量，if/else 分支
    _v = _get(values, "Specify gain from input port")
    if _v is None:
        parts.append("使用附加输入端口指定增益 = 关")
    elif _on(_v):
        parts.append("使用附加输入端口指定增益 = 开")
    else:
        parts.append("使用附加输入端口指定增益 = 关")
    # Gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Gain (dB)")
    if _v in (None, ''):
        parts.append("峰值增益 = (dB) 0")
    else:
        parts.append("峰值增益 = " + _one(_v))
    # Specify slope from input port：开关量，if/else 分支
    _v = _get(values, "Specify slope from input port")
    if _v is None:
        parts.append("使用附加输入端口指定斜率 = 关")
    elif _on(_v):
        parts.append("使用附加输入端口指定斜率 = 开")
    else:
        parts.append("使用附加输入端口指定斜率 = 关")
    # Slope：要填值或数据，取实例值或占位符
    _v = _get(values, "Slope")
    if _v in (None, ''):
        parts.append("滤波器斜率 = 1.5")
    else:
        parts.append("滤波器斜率 = " + _one(_v))
    # Specify cutoff frequency from input port：开关量，if/else 分支
    _v = _get(values, "Specify cutoff frequency from input port")
    if _v is None:
        parts.append("使用附加输入端口指定截止频率 = 关")
    elif _on(_v):
        parts.append("使用附加输入端口指定截止频率 = 开")
    else:
        parts.append("使用附加输入端口指定截止频率 = 关")
    # Cutoff frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Cutoff frequency (Hz)")
    if _v in (None, ''):
        parts.append("滤波器截止频率 = 200")
    else:
        parts.append("滤波器截止频率 = " + _one(_v))
    # Type：选择量，按文档取值分支
    _v = _get(values, "Type")
    if _v is None:
        parts.append("滤波器类型 = lowpass")
    elif _same(_v, "lowpass"):
        parts.append("滤波器类型 = lowpass")
    elif _same(_v, "highpass"):
        parts.append("滤波器类型 = highpass")
    else:
        parts.append("滤波器类型 = " + _one(_v))
    # Inherit sample rate from input：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate from input")
    if _v is None:
        parts.append("指定输入采样率的来源 = 关")
    elif _on(_v):
        parts.append("指定输入采样率的来源 = 开")
    else:
        parts.append("指定输入采样率的来源 = 关")
    # Input sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input sample rate (Hz)")
    if _v in (None, ''):
        parts.append("输入的采样率 = 44100")
    else:
        parts.append("输入的采样率 = " + _one(_v))
    # Visualize filter response：按钮型，只有帮助说明
    parts.append("打开绘图以可视化滤波器响应")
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

