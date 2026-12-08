# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox HDL Support/Comm Sinks/Constellation_Diagram.md
"""块描述：ConstellationDiagram（Communications Toolbox HDL Support，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ConstellationDiagram"
TITLE = "Constellation Diagram"
TOOLBOX = "Communications Toolbox HDL Support"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox HDL Support/Comm Sinks/Constellation_Diagram.md",
    "Communications Toolbox/Comm Sinks/Constellation_Diagram.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "在 IQ 平面中显示并分析输入信号"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Constellation Diagram 模块在 IQ 平面中显示实值和复值浮点及定点信号。使用此模块对已调制的单载波信号执行定性和定量分析。具体而言，IQ 平面在 xy 图的实轴和虚轴上显示已调制信号的同相分量和正交分量。 在 Constellation Diagram 窗口中，您可以： 在单个星座图上输入并绘制多个信号。要为每个输入信号定义参考星座，请使用 Reference Constellation 参数、在图例中选择信号以切换各个通道的可见性。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In_1,..., In_N", "input", "信号（作为单独端口） column vectors | matrices"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Settings", "Settings", "星座图设置 button", "action", None),
    ("Number of input ports", "Number of input ports", "示波器模块上的输入端口数", "value", "1"),
    ("Samples per symbol", "Samples per symbol", "用于表示每个符号的样本数", "value", "1"),
    ("Offset", "Offset", "绘制点之前要跳过的样本数", "value", "0"),
    ("Symbols to display", "Symbols to display", "要显示的最大符号数", "value", "Input frame length"),
    ("AxesLimits", "AxesLimits", "x 轴和 y 轴范围", "value", "[-1.375 1.375]"),
    ("Reference Constellation", "Reference Constellation", "参考星座配置 button", "action", None),
    ("Show reference constellations", "Show reference constellations", "显示参考星座的选项", "toggle", "on"),
    ("Input", "Input", "选择输入端口", "value", "1"),
    ("Reference constellation", "Reference constellation", "参考星座", "choice", "Custom"),
    ("Custom value", "Custom value", "输入参考星座", "value", "[0.7071+0.7071i -0.7071+0.7071i -0.7071-0.7071i 0.7070-0.7071i]"),
    ("Constellation normalization", "Constellation normalization", "归一化方法", "choice", "Average power"),
    ("Average reference power", "Average reference power", "参考星座的平均功率", "value", "1"),
    ("Reference phase offset (rad)", "Reference phase offset (rad)", "参考星座的相位偏移 scalar", "value", None),
    ("Legend", "Legend", "显示图例的选项 button", "action", None),
    ("Trajectory", "Trajectory", "显示信号轨迹的选项 button", "action", None),
    ("Channel", "Channel", "活动输入通道 name of first channel in first", "choice", "port"),
    ("Measurement Interval", "Measurement Interval", "EVM 和 MER 测量的持续时间", "value", "Current display"),
    ("EVM Normalization", "EVM Normalization", "归一化方法", "choice", "Average constellation power"),
    ("EVM/MER", "EVM/MER", "用于显示信号质量测量窗格的选项 button", "action", None),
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
    # Settings：按钮型，只有帮助说明
    parts.append("星座图设置")
    # Number of input ports：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of input ports")
    if _v in (None, ''):
        parts.append("示波器模块上的输入端口数 = 1")
    else:
        parts.append("示波器模块上的输入端口数 = " + _one(_v))
    # Samples per symbol：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per symbol")
    if _v in (None, ''):
        parts.append("用于表示每个符号的样本数 = 1")
    else:
        parts.append("用于表示每个符号的样本数 = " + _one(_v))
    # Offset：要填值或数据，取实例值或占位符
    _v = _get(values, "Offset")
    if _v in (None, ''):
        parts.append("绘制点之前要跳过的样本数 = 0")
    else:
        parts.append("绘制点之前要跳过的样本数 = " + _one(_v))
    # Symbols to display：要填值或数据，取实例值或占位符
    _v = _get(values, "Symbols to display")
    if _v in (None, ''):
        parts.append("要显示的最大符号数 = Input frame length")
    else:
        parts.append("要显示的最大符号数 = " + _one(_v))
    # AxesLimits：要填值或数据，取实例值或占位符
    _v = _get(values, "AxesLimits")
    if _v in (None, ''):
        parts.append("x 轴和 y 轴范围 = [-1.375 1.375]")
    else:
        parts.append("x 轴和 y 轴范围 = " + _one(_v))
    # Reference Constellation：按钮型，只有帮助说明
    parts.append("参考星座配置")
    # Show reference constellations：开关量，if/else 分支
    _v = _get(values, "Show reference constellations")
    if _v is None:
        parts.append("显示参考星座的选项 = 开")
    elif _on(_v):
        parts.append("显示参考星座的选项 = 开")
    else:
        parts.append("显示参考星座的选项 = 关")
    # Input：要填值或数据，取实例值或占位符
    _v = _get(values, "Input")
    if _v in (None, ''):
        parts.append("选择输入端口 = 1")
    else:
        parts.append("选择输入端口 = " + _one(_v))
    # Reference constellation：选择量，按文档取值分支
    _v = _get(values, "Reference constellation")
    if _v is None:
        parts.append("参考星座 = Custom")
    elif _same(_v, "Custom"):
        parts.append("参考星座 = Custom")
    elif _same(_v, "BPSK"):
        parts.append("参考星座 = BPSK")
    elif _same(_v, "8-PSK"):
        parts.append("参考星座 = 8-PSK")
    elif _same(_v, "16-QAM"):
        parts.append("参考星座 = 16-QAM")
    elif _same(_v, "64-QAM"):
        parts.append("参考星座 = 64-QAM")
    elif _same(_v, "256-QAM"):
        parts.append("参考星座 = 256-QAM")
    else:
        parts.append("参考星座 = " + _one(_v))
    # Custom value：要填值或数据，取实例值或占位符
    _v = _get(values, "Custom value")
    if _v in (None, ''):
        parts.append("输入参考星座 = [0.7071+0.7071i -0.7071+0.7071i -0.7071-0.7071i 0.7070-0.7071i]")
    else:
        parts.append("输入参考星座 = " + _one(_v))
    # Constellation normalization：选择量，按文档取值分支
    _v = _get(values, "Constellation normalization")
    if _v is None:
        parts.append("归一化方法 = Average power")
    elif _same(_v, "Average power"):
        parts.append("归一化方法 = Average power")
    elif _same(_v, "Minimum distance"):
        parts.append("归一化方法 = Minimum distance")
    elif _same(_v, "Peak power"):
        parts.append("归一化方法 = Peak power")
    else:
        parts.append("归一化方法 = " + _one(_v))
    # Average reference power：要填值或数据，取实例值或占位符
    _v = _get(values, "Average reference power")
    if _v in (None, ''):
        parts.append("参考星座的平均功率 = 1")
    else:
        parts.append("参考星座的平均功率 = " + _one(_v))
    # Reference phase offset (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference phase offset (rad)")
    if _v not in (None, ''):
        parts.append("参考星座的相位偏移 scalar = " + _one(_v))
    # Legend：按钮型，只有帮助说明
    parts.append("显示图例的选项")
    # Trajectory：按钮型，只有帮助说明
    parts.append("显示信号轨迹的选项")
    # Channel：选择量，按文档取值分支
    _v = _get(values, "Channel")
    if _v is None:
        parts.append("活动输入通道 name of first channel in first = port")
    elif _same(_v, "port"):
        parts.append("活动输入通道 name of first channel in first = port")
    elif _same(_v, "list of channels"):
        parts.append("活动输入通道 name of first channel in first = list of channels")
    else:
        parts.append("活动输入通道 name of first channel in first = " + _one(_v))
    # Measurement Interval：要填值或数据，取实例值或占位符
    _v = _get(values, "Measurement Interval")
    if _v in (None, ''):
        parts.append("EVM 和 MER 测量的持续时间 = Current display")
    else:
        parts.append("EVM 和 MER 测量的持续时间 = " + _one(_v))
    # EVM Normalization：选择量，按文档取值分支
    _v = _get(values, "EVM Normalization")
    if _v is None:
        parts.append("归一化方法 = Average constellation power")
    elif _same(_v, "Average constellation power"):
        parts.append("归一化方法 = Average constellation power")
    elif _same(_v, "Peak constellation power"):
        parts.append("归一化方法 = Peak constellation power")
    else:
        parts.append("归一化方法 = " + _one(_v))
    # EVM/MER：按钮型，只有帮助说明
    parts.append("用于显示信号质量测量窗格的选项")

