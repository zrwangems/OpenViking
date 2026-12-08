# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Sensor Fusion and Tracking Toolbox/Multi-Object Tracking Algorithms/Probability_Hypothesis_Density_Tracker.md
"""块描述：fusion.simulink.trackerPHD（Sensor Fusion and Tracking Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.simulink.trackerPHD"
TITLE = "Probability Hypothesis Density Tracker"
TOOLBOX = "Sensor Fusion and Tracking Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Sensor Fusion and Tracking Toolbox/Multi-Object Tracking Algorithms/Probability_Hypothesis_Density_Tracker.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "多传感器、多目标 PHD 跟踪器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Probability Hypothesis Density (PHD) Tracker 模块可在多传感器环境中创建并管理静止和移动对象的航迹。该跟踪器使用多目标概率假设密度滤波器来估计点目标和扩展目标的状态。PHD 由概率密度函数的加权求和表示，并提取 PHD 中的峰值来表示可能的目标。有关详细信息，请参阅 Algorithms。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Detections", "input", "检测列表 Simulink ® bus containing MATLAB ® structure"),
    ("Prediction Time", "input", "航迹更新时间 real scalar"),
    ("Sensor Configurations", "input", "跟踪传感器的配置 Simulink bus containing MATLAB structure"),
    ("State Parameters", "input", "航迹状态参数 Simulink bus containing MATLAB structure"),
    ("Confirmed Tracks", "output", "已确认航迹 Simulink bus containing MATLAB structure"),
    ("Tentative Tracks", "output", "暂定航迹 Simulink bus containing MATLAB structure"),
    ("All Tracks", "output", "确认航迹和暂定航迹 Simulink bus containing MATLAB structure"),
    ("Info", "output", "用于分析航迹更新的附加信息 Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Tracker identifier", "Tracker identifier", "唯一跟踪器标识符", "value", "0"),
    ("Detection partition function", "Detection partition function", "用于将检测划分到检测单元的函数", "choice", "partitionDetections"),
    ("Assignment threshold", "Assignment threshold", "选择用于分量初始化的检测的阈值", "value", "25"),
    ("Maximum number of sensors", "Maximum number of sensors", "最大传感器数", "value", "20"),
    ("Maximum number of tracks", "Maximum number of tracks", "最大航迹数", "value", "1000"),
    ("Maximum number of components", "Maximum number of components", "最大分量数", "value", "1000"),
    ("Sensor configurations", "Sensor configurations", "跟踪传感器的配置", "value", "struct('SensorIndex',1,'IsValidTime',true)"),
    ("Update sensor configurations with time", "Update sensor configurations with time", "随时间更新传感器配置", "toggle", "off"),
    ("Track state parameters", "Track state parameters", "航迹状态参考系的参数", "value", None),
    ("Update track state parameters with time", "Update track state parameters with time", "随时间更新航迹状态参数", "toggle", "off"),
    ("Simulate using", "Simulate using", "要运行的仿真类型 Interpreted", "choice", "Execution"),
    ("Birth rate of new targets", "Birth rate of new targets", "密度中新目标的出生率", "value", "1e-3"),
    ("Death rate of components", "Death rate of components", "密度中分量的死亡率", "value", "1e-6"),
    ("Threshold for initializing tentative tracks", "Threshold for initializing tentative tracks", "初始化暂定航迹的阈值", "value", "0.5"),
    ("Threshold for track confirmation", "Threshold for track confirmation", "航迹确认阈值", "value", "0.8"),
    ("Threshold for track deletion", "Threshold for track deletion", "分量删除阈值", "value", "1e-3"),
    ("Threshold for components merging", "Threshold for components merging", "分量合并阈值", "value", "25"),
    ("Thresholds for label management", "Thresholds for label management", "标签管理阈值", "value", "[1.1 1 0.8]"),
    ("Prediction time source", "Prediction time source", "预测时间来源", "choice", "Auto"),
    ("Enable tentative tracks output", "Enable tentative tracks output", "启用暂定航迹输出端口", "toggle", "off"),
    ("Enable all tracks output", "Enable all tracks output", "启用所有航迹输出端口", "toggle", "off"),
    ("Enable information output", "Enable information output", "启用分析信息的输出端口", "toggle", "off"),
    ("Source of output bus name", "Source of output bus name", "输出航迹总线名称的来源", "choice", "Auto"),
    ("Source of output info bus name", "Source of output info bus name", "输出信息总线名称的来源", "choice", "Auto"),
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
    # Tracker identifier：要填值或数据，取实例值或占位符
    _v = _get(values, "Tracker identifier")
    if _v in (None, ''):
        parts.append("唯一跟踪器标识符 = 0")
    else:
        parts.append("唯一跟踪器标识符 = " + _one(_v))
    # Detection partition function：选择量，按文档取值分支
    _v = _get(values, "Detection partition function")
    if _v is None:
        parts.append("用于将检测划分到检测单元的函数 = partitionDetections")
    elif _same(_v, "partitionDetections"):
        parts.append("用于将检测划分到检测单元的函数 = partitionDetections")
    elif _same(_v, "function name"):
        parts.append("用于将检测划分到检测单元的函数 = function name")
    else:
        parts.append("用于将检测划分到检测单元的函数 = " + _one(_v))
    # Assignment threshold：要填值或数据，取实例值或占位符
    _v = _get(values, "Assignment threshold")
    if _v in (None, ''):
        parts.append("选择用于分量初始化的检测的阈值 = 25")
    else:
        parts.append("选择用于分量初始化的检测的阈值 = " + _one(_v))
    # Maximum number of sensors：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of sensors")
    if _v in (None, ''):
        parts.append("最大传感器数 = 20")
    else:
        parts.append("最大传感器数 = " + _one(_v))
    # Maximum number of tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of tracks")
    if _v in (None, ''):
        parts.append("最大航迹数 = 1000")
    else:
        parts.append("最大航迹数 = " + _one(_v))
    # Maximum number of components：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of components")
    if _v in (None, ''):
        parts.append("最大分量数 = 1000")
    else:
        parts.append("最大分量数 = " + _one(_v))
    # Sensor configurations：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor configurations")
    if _v in (None, ''):
        parts.append("跟踪传感器的配置 = struct('SensorIndex',1,'IsValidTime',true)")
    else:
        parts.append("跟踪传感器的配置 = " + _one(_v))
    # Update sensor configurations with time：开关量，if/else 分支
    _v = _get(values, "Update sensor configurations with time")
    if _v is None:
        parts.append("随时间更新传感器配置 = 关")
    elif _on(_v):
        parts.append("随时间更新传感器配置 = 开")
    else:
        parts.append("随时间更新传感器配置 = 关")
    # Track state parameters：要填值或数据，取实例值或占位符
    _v = _get(values, "Track state parameters")
    if _v not in (None, ''):
        parts.append("航迹状态参考系的参数 = " + _one(_v))
    # Update track state parameters with time：开关量，if/else 分支
    _v = _get(values, "Update track state parameters with time")
    if _v is None:
        parts.append("随时间更新航迹状态参数 = 关")
    elif _on(_v):
        parts.append("随时间更新航迹状态参数 = 开")
    else:
        parts.append("随时间更新航迹状态参数 = 关")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("要运行的仿真类型 Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("要运行的仿真类型 Interpreted = Code Generation")
    else:
        parts.append("要运行的仿真类型 Interpreted = " + _one(_v))
    # Birth rate of new targets：要填值或数据，取实例值或占位符
    _v = _get(values, "Birth rate of new targets")
    if _v in (None, ''):
        parts.append("密度中新目标的出生率 = 1e-3")
    else:
        parts.append("密度中新目标的出生率 = " + _one(_v))
    # Death rate of components：要填值或数据，取实例值或占位符
    _v = _get(values, "Death rate of components")
    if _v in (None, ''):
        parts.append("密度中分量的死亡率 = 1e-6")
    else:
        parts.append("密度中分量的死亡率 = " + _one(_v))
    # Threshold for initializing tentative tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for initializing tentative tracks")
    if _v in (None, ''):
        parts.append("初始化暂定航迹的阈值 = 0.5")
    else:
        parts.append("初始化暂定航迹的阈值 = " + _one(_v))
    # Threshold for track confirmation：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for track confirmation")
    if _v in (None, ''):
        parts.append("航迹确认阈值 = 0.8")
    else:
        parts.append("航迹确认阈值 = " + _one(_v))
    # Threshold for track deletion：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for track deletion")
    if _v in (None, ''):
        parts.append("分量删除阈值 = 1e-3")
    else:
        parts.append("分量删除阈值 = " + _one(_v))
    # Threshold for components merging：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for components merging")
    if _v in (None, ''):
        parts.append("分量合并阈值 = 25")
    else:
        parts.append("分量合并阈值 = " + _one(_v))
    # Thresholds for label management：要填值或数据，取实例值或占位符
    _v = _get(values, "Thresholds for label management")
    if _v in (None, ''):
        parts.append("标签管理阈值 = [1.1 1 0.8]")
    else:
        parts.append("标签管理阈值 = " + _one(_v))
    # Prediction time source：选择量，按文档取值分支
    _v = _get(values, "Prediction time source")
    if _v is None:
        parts.append("预测时间来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("预测时间来源 = Auto")
    elif _same(_v, "Input port"):
        parts.append("预测时间来源 = Input port")
    else:
        parts.append("预测时间来源 = " + _one(_v))
    # Enable tentative tracks output：开关量，if/else 分支
    _v = _get(values, "Enable tentative tracks output")
    if _v is None:
        parts.append("启用暂定航迹输出端口 = 关")
    elif _on(_v):
        parts.append("启用暂定航迹输出端口 = 开")
    else:
        parts.append("启用暂定航迹输出端口 = 关")
    # Enable all tracks output：开关量，if/else 分支
    _v = _get(values, "Enable all tracks output")
    if _v is None:
        parts.append("启用所有航迹输出端口 = 关")
    elif _on(_v):
        parts.append("启用所有航迹输出端口 = 开")
    else:
        parts.append("启用所有航迹输出端口 = 关")
    # Enable information output：开关量，if/else 分支
    _v = _get(values, "Enable information output")
    if _v is None:
        parts.append("启用分析信息的输出端口 = 关")
    elif _on(_v):
        parts.append("启用分析信息的输出端口 = 开")
    else:
        parts.append("启用分析信息的输出端口 = 关")
    # Source of output bus name：选择量，按文档取值分支
    _v = _get(values, "Source of output bus name")
    if _v is None:
        parts.append("输出航迹总线名称的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("输出航迹总线名称的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("输出航迹总线名称的来源 = Property")
    else:
        parts.append("输出航迹总线名称的来源 = " + _one(_v))
    # Source of output info bus name：选择量，按文档取值分支
    _v = _get(values, "Source of output info bus name")
    if _v is None:
        parts.append("输出信息总线名称的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("输出信息总线名称的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("输出信息总线名称的来源 = Property")
    else:
        parts.append("输出信息总线名称的来源 = " + _one(_v))

