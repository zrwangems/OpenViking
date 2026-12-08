# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simulink/Sources/Signal_Editor.md
"""块描述：SignalEditor（Simulink，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "SignalEditor"
TITLE = "Signal Editor"
TOOLBOX = "Simulink"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simulink/Sources/Signal_Editor.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "显示、创建、编辑和切换可互换场景。"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "可以使用 Signal Editor 模块显示、创建和编辑包含信号的可互换场景。信号可以是： MATLAB® timeseries 对象。timeseries 对象不能有空的 Data 属性、timetable 对象。timetable 对象不能表示多个变量、MATLAB timeseries 或 timetable 对象的结构体、二维矩阵。 该模块为每个信号创建一个端口。 要创建和编辑场景以及场景中包含的信号，请点击打开信号编辑器 ()。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Signal1", "", "场景中的信号 标量 | 向量 | 矩阵 | 数组"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号", "过零检测")

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("To create and edit scenarios, open Signal Editor user interface", "要创建和编辑场景，请打开信号编辑器用户界面", "打开信号编辑器工具的选项 按钮", "action", None),
    ("File name", "文件名", "数据集文件", "value", "untitled.mat"),
    ("Active scenario", "激活场景", "激活场景", "value", "Scenario"),
    ("Use properties from", "使用来自以下源的属性", "信号属性源", "choice", "Dialog parameters"),
    ("Active signal", "活动信号", "要配置的信号", "value", "Signal 1"),
    ("Apply signal properties to all scenarios", "将信号属性应用于所有场景", "用于将指定的信号属性应用于活动信号的选项", "toggle", "on"),
    ("Apply signal properties to all signals", "将信号属性应用于所有信号", "用于将信号属性应用于所有信号的选项", "toggle", "off"),
    ("Output a bus signal", "输出总线信号", "将信号配置为总线", "toggle", "off"),
    ("Select bus object", "选择总线对象", "总线对象", "choice", "Bus: BusObject"),
    ("Mode", "模式", "总线对象模式", "choice", "Bus object"),
    ("Unit", "单位", "物理单位", "choice", "inherit"),
    ("Sample time", "采样时间", "采样时间间隔", "choice", "0"),
    ("Interpolate data", "数据插值", "数据线性插值", "toggle", "on"),
    ("Enable zero-crossing detection", "启用过零检测", "检测过零点", "toggle", "off"),
    ("Form output after final data value by", "最终数据值之后的输出", "数据可用的最后一个时间点后的模块输出", "choice", "Setting to zero"),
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
    # 要创建和编辑场景，请打开信号编辑器用户界面：按钮型，只有帮助说明
    parts.append("打开信号编辑器工具的选项")
    # 文件名：要填值或数据，取实例值或占位符
    _v = _get(values, "File name")
    if _v in (None, ''):
        parts.append("数据集文件 = untitled.mat")
    else:
        parts.append("数据集文件 = " + _one(_v))
    # 激活场景：要填值或数据，取实例值或占位符
    _v = _get(values, "Active scenario")
    if _v in (None, ''):
        parts.append("激活场景 = Scenario")
    else:
        parts.append("激活场景 = " + _one(_v))
    # 使用来自以下源的属性：选择量，按文档取值分支
    _v = _get(values, "Use properties from")
    if _v is None:
        parts.append("信号属性源 = 对话框参数")
    elif _same(_v, "Dialog parameters"):
        parts.append("信号属性源 = 对话框参数")
    elif _same(_v, "Signal data in MAT file"):
        parts.append("信号属性源 = MAT 文件中的信号数据")
    else:
        parts.append("信号属性源 = " + _one(_v))
    # 活动信号：要填值或数据，取实例值或占位符
    _v = _get(values, "Active signal")
    if _v in (None, ''):
        parts.append("要配置的信号 = Signal 1")
    else:
        parts.append("要配置的信号 = " + _one(_v))
    # 将信号属性应用于所有场景：开关量，if/else 分支
    _v = _get(values, "Apply signal properties to all scenarios")
    if _v is None:
        parts.append("用于将指定的信号属性应用于活动信号的选项 = 开")
    elif _on(_v):
        parts.append("用于将指定的信号属性应用于活动信号的选项 = 开")
    else:
        parts.append("用于将指定的信号属性应用于活动信号的选项 = 关")
    # 将信号属性应用于所有信号：开关量，if/else 分支
    _v = _get(values, "Apply signal properties to all signals")
    if _v is None:
        parts.append("用于将信号属性应用于所有信号的选项 = 关")
    elif _on(_v):
        parts.append("用于将信号属性应用于所有信号的选项 = 开")
    else:
        parts.append("用于将信号属性应用于所有信号的选项 = 关")
    # 输出总线信号：开关量，if/else 分支
    _v = _get(values, "Output a bus signal")
    if _v is None:
        parts.append("将信号配置为总线 = 关")
    elif _on(_v):
        parts.append("将信号配置为总线 = 开")
    else:
        parts.append("将信号配置为总线 = 关")
    # 选择总线对象：选择量，按文档取值分支
    _v = _get(values, "Select bus object")
    if _v is None:
        parts.append("总线对象 = Bus: BusObject")
    elif _same(_v, "Bus: BusObject"):
        parts.append("总线对象 = Bus: BusObject")
    elif _same(_v, "bus object name"):
        parts.append("总线对象 = 总线对象名称")
    else:
        parts.append("总线对象 = " + _one(_v))
    # 模式：选择量，按文档取值分支
    _v = _get(values, "Mode")
    if _v is None:
        parts.append("总线对象模式 = 总线对象")
    elif _same(_v, "Bus object"):
        parts.append("总线对象模式 = 总线对象")
    elif _same(_v, "bus object data type"):
        parts.append("总线对象模式 = 总线对象数据类型")
    else:
        parts.append("总线对象模式 = " + _one(_v))
    # 单位：选择量，按文档取值分支
    _v = _get(values, "Unit")
    if _v is None:
        parts.append("物理单位 = inherit")
    elif _same(_v, "inherit"):
        parts.append("物理单位 = inherit")
    elif _same(_v, "supported physical unit"):
        parts.append("物理单位 = 支持的物理单位")
    else:
        parts.append("物理单位 = " + _one(_v))
    # 采样时间：选择量，按文档取值分支
    _v = _get(values, "Sample time")
    if _v is None:
        parts.append("采样时间间隔 = 0")
    elif _same(_v, "0"):
        parts.append("采样时间间隔 = 0")
    elif _same(_v, "-1"):
        parts.append("采样时间间隔 = -1")
    elif _same(_v, "sample time in seconds"):
        parts.append("采样时间间隔 = 采样时间（秒）")
    else:
        parts.append("采样时间间隔 = " + _one(_v))
    # 数据插值：开关量，if/else 分支
    _v = _get(values, "Interpolate data")
    if _v is None:
        parts.append("数据线性插值 = 开")
    elif _on(_v):
        parts.append("数据线性插值 = 开")
    else:
        parts.append("数据线性插值 = 关")
    # 启用过零检测：开关量，if/else 分支
    _v = _get(values, "Enable zero-crossing detection")
    if _v is None:
        parts.append("检测过零点 = 关")
    elif _on(_v):
        parts.append("检测过零点 = 开")
    else:
        parts.append("检测过零点 = 关")
    # 最终数据值之后的输出：选择量，按文档取值分支
    _v = _get(values, "Form output after final data value by")
    if _v is None:
        parts.append("数据可用的最后一个时间点后的模块输出 = 设置为零")
    elif _same(_v, "Setting to zero"):
        parts.append("数据可用的最后一个时间点后的模块输出 = 设置为零")
    elif _same(_v, "Extrapolation"):
        parts.append("数据可用的最后一个时间点后的模块输出 = 外插")
    elif _same(_v, "Holding final value"):
        parts.append("数据可用的最后一个时间点后的模块输出 = 保持最终值")
    else:
        parts.append("数据可用的最后一个时间点后的模块输出 = " + _one(_v))

