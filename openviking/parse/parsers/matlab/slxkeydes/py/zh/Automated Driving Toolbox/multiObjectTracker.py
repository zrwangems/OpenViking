# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Automated Driving Toolbox/Multi_Object_Tracker.md
"""块描述：multiObjectTracker（Automated Driving Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "multiObjectTracker"
TITLE = "Multi-Object Tracker"
TOOLBOX = "Automated Driving Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Automated Driving Toolbox/Multi_Object_Tracker.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "创建并管理多个目标的航迹"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Multi-Object Tracker 模块初始化、确认、预测、校正和删除移动目标的航迹。多目标跟踪器的输入是由 Driving Radar Data Generator 和 Vision Detection Generator 模块生成的检测报告。多目标跟踪器接受来自多个传感器的检测，并使用全局最近邻 (GNN) 准则将它们分配给航迹。每个检测被分配给一个单独的航迹。如果检测无法分配给任何航迹，多目标跟踪器会创建新航迹。 新航迹以 暂定 状态开始。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Detections", "input", "检测列表 Simulink bus containing MATLAB ® structure"),
    ("Prediction Time", "input", "航迹更新时间 real scalar"),
    ("Cost Matrix", "input", "代价矩阵 real-valued N t -by- N d matrix"),
    ("Detectable Track IDs", "input", "可检测航迹 ID real-valued M -by-1 vector | real-valued M -by-2 matrix"),
    ("State Parameters", "input", "航迹状态参数 Simulink bus containing MATLAB structure"),
    ("Confirmed Tracks", "output", "已确认航迹 Simulink bus containing MATLAB structure"),
    ("Tentative Tracks", "output", "暂定航迹 Simulink bus containing MATLAB structure"),
    ("All Tracks", "output", "所有航迹 Simulink bus containing MATLAB structure"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Tracker identifier", "Tracker identifier", "唯一跟踪器标识符", "value", "0"),
    ("Filter initialization function name", "Filter initialization function name", "卡尔曼滤波器初始化函数", "choice", "initcvkf"),
    ("Threshold for assigning detections to tracks", "Threshold for assigning detections to tracks", "检测分配阈值", "value", "30.0"),
    ("M and N for the M-out-of-N confirmation", "M and N for the M-out-of-N confirmation", "航迹创建的确认参数", "value", "[2,3]"),
    ("P and R for the P-out-of-R deletion", "P and R for the P-out-of-R deletion", "航迹删除阈值", "value", "[5 5]"),
    ("Maximum number of tracks", "Maximum number of tracks", "最大航迹数", "value", "200"),
    ("Maximum number of sensors", "Maximum number of sensors", "最大传感器数", "value", "20"),
    ("Out-of-sequence measurements handling", "Out-of-sequence measurements handling", "乱序测量处理", "choice", "Terminate"),
    ("Track state parameters", "Track state parameters", "航迹状态参考系的参数", "value", None),
    ("Update track state parameters with time", "Update track state parameters with time", "随时间更新航迹状态参数", "toggle", "off"),
    ("Prediction time source", "Prediction time source", "预测时间来源", "choice", "Input port"),
    ("Enable cost matrix input", "Enable cost matrix input", "启用代价矩阵输入端口", "toggle", "off"),
    ("Enable detectable track IDs input", "Enable detectable track IDs input", "启用可检测航迹 ID 输入", "toggle", "off"),
    ("Source of output bus name", "Source of output bus name", "输出总线名称的来源", "choice", "Auto"),
    ("Specify an output bus name", "Specify an output bus name", "输出总线名称 no default", "value", None),
    ("Enable tentative tracks output", "Enable tentative tracks output", "启用暂定航迹输出端口", "toggle", "off"),
    ("Enable all tracks output", "Enable all tracks output", "启用所有航迹输出端口", "toggle", "off"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Interpreted execution"),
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
    # Filter initialization function name：选择量，按文档取值分支
    _v = _get(values, "Filter initialization function name")
    if _v is None:
        parts.append("卡尔曼滤波器初始化函数 = initcvkf")
    elif _same(_v, "initcvkf"):
        parts.append("卡尔曼滤波器初始化函数 = initcvkf")
    elif _same(_v, "function name"):
        parts.append("卡尔曼滤波器初始化函数 = function name")
    else:
        parts.append("卡尔曼滤波器初始化函数 = " + _one(_v))
    # Threshold for assigning detections to tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for assigning detections to tracks")
    if _v in (None, ''):
        parts.append("检测分配阈值 = 30.0")
    else:
        parts.append("检测分配阈值 = " + _one(_v))
    # M and N for the M-out-of-N confirmation：要填值或数据，取实例值或占位符
    _v = _get(values, "M and N for the M-out-of-N confirmation")
    if _v in (None, ''):
        parts.append("航迹创建的确认参数 = [2,3]")
    else:
        parts.append("航迹创建的确认参数 = " + _one(_v))
    # P and R for the P-out-of-R deletion：要填值或数据，取实例值或占位符
    _v = _get(values, "P and R for the P-out-of-R deletion")
    if _v in (None, ''):
        parts.append("航迹删除阈值 = [5 5]")
    else:
        parts.append("航迹删除阈值 = " + _one(_v))
    # Maximum number of tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of tracks")
    if _v in (None, ''):
        parts.append("最大航迹数 = 200")
    else:
        parts.append("最大航迹数 = " + _one(_v))
    # Maximum number of sensors：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of sensors")
    if _v in (None, ''):
        parts.append("最大传感器数 = 20")
    else:
        parts.append("最大传感器数 = " + _one(_v))
    # Out-of-sequence measurements handling：选择量，按文档取值分支
    _v = _get(values, "Out-of-sequence measurements handling")
    if _v is None:
        parts.append("乱序测量处理 = Terminate")
    elif _same(_v, "Terminate"):
        parts.append("乱序测量处理 = Terminate")
    elif _same(_v, "neglect"):
        parts.append("乱序测量处理 = neglect")
    else:
        parts.append("乱序测量处理 = " + _one(_v))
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
    # Prediction time source：选择量，按文档取值分支
    _v = _get(values, "Prediction time source")
    if _v is None:
        parts.append("预测时间来源 = Input port")
    elif _same(_v, "Input port"):
        parts.append("预测时间来源 = Input port")
    elif _same(_v, "Auto"):
        parts.append("预测时间来源 = Auto")
    else:
        parts.append("预测时间来源 = " + _one(_v))
    # Enable cost matrix input：开关量，if/else 分支
    _v = _get(values, "Enable cost matrix input")
    if _v is None:
        parts.append("启用代价矩阵输入端口 = 关")
    elif _on(_v):
        parts.append("启用代价矩阵输入端口 = 开")
    else:
        parts.append("启用代价矩阵输入端口 = 关")
    # Enable detectable track IDs input：开关量，if/else 分支
    _v = _get(values, "Enable detectable track IDs input")
    if _v is None:
        parts.append("启用可检测航迹 ID 输入 = 关")
    elif _on(_v):
        parts.append("启用可检测航迹 ID 输入 = 开")
    else:
        parts.append("启用可检测航迹 ID 输入 = 关")
    # Source of output bus name：选择量，按文档取值分支
    _v = _get(values, "Source of output bus name")
    if _v is None:
        parts.append("输出总线名称的来源 = Auto")
    elif _same(_v, "Auto"):
        parts.append("输出总线名称的来源 = Auto")
    elif _same(_v, "Property"):
        parts.append("输出总线名称的来源 = Property")
    else:
        parts.append("输出总线名称的来源 = " + _one(_v))
    # Specify an output bus name：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify an output bus name")
    if _v not in (None, ''):
        parts.append("输出总线名称 no default = " + _one(_v))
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
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真类型 = Code generation")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))

