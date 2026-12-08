# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Sensor Fusion and Tracking Toolbox/Multi-Object Tracking Algorithms/Joint_Probabilistic_Data_Association_Multi_Object_Tracker.md
"""块描述：fusion.simulink.trackerJPDA（Sensor Fusion and Tracking Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "fusion.simulink.trackerJPDA"
TITLE = "Joint Probabilistic Data Association Multi Object Tracker"
TOOLBOX = "Sensor Fusion and Tracking Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Sensor Fusion and Tracking Toolbox/Multi-Object Tracking Algorithms/Joint_Probabilistic_Data_Association_Multi_Object_Tracker.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "联合概率数据关联跟踪器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Joint Probabilistic Data Association Multi Object Tracker 模块能够处理来自多个传感器的多个目标的检测。该跟踪器使用联合概率数据关联将检测分配给每个航迹。该跟踪器应用软分配，其中多个检测可以对每个航迹有贡献。该跟踪器初始化、确认、修正、预测（执行惯性滑行）和删除航迹。该跟踪器为每个航迹估计状态向量和状态估计误差协方差矩阵。每个检测至少分配给一个航迹。如果检测无法分配给任何现有航迹，则跟踪器会创建新航迹。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Detections", "input", "检测列表 Simulink ® bus containing MATLAB ® structure"),
    ("Prediction Time", "input", "航迹更新时间 real scalar"),
    ("Cost Matrix", "input", "代价矩阵 real-valued N t -by- N d matrix"),
    ("Detectable TrackIDs", "input", "可检测航迹 ID real-valued M -by-1 vector | real-valued M -by-2 matrix"),
    ("State Parameters", "input", "航迹状态参数 Simulink bus containing MATLAB structure"),
    ("Confirmed Tracks", "output", "已确认航迹 Simulink bus containing MATLAB structure"),
    ("Tentative Tracks", "output", "暂定航迹 Simulink bus containing MATLAB structure"),
    ("All Tracks", "output", "已确认和暂定航迹 Simulink bus containing MATLAB structure"),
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
    ("Filter initialization function", "Filter initialization function", "滤波器初始化函数", "choice", "initcvekf"),
    ("Value of k for k-best JPDA", "Value of k for k-best JPDA", "k-best", "value", "JPDA inf"),
    ("Feasible joint events generation function name", "Feasible joint events generation function name", "可行联合事件生成函数名称", "choice", "jpdaEvents"),
    ("Maximum number of tracks", "Maximum number of tracks", "最大航迹数", "value", "100"),
    ("Maximum number of sensors", "Maximum number of sensors", "最大传感器数", "value", "20"),
    ("Absolute tolerance between time stamps of detections", "Absolute tolerance between time stamps of detections", "检测的时间戳之间的绝对容差", "value", "20"),
    ("Out-of-sequence measurements handling", "Out-of-sequence measurements handling", "乱序测量处理", "choice", "Terminate"),
    ("Maximum number of OOSM steps", "Maximum number of OOSM steps", "最大", "value", "OOSM steps 3"),
    ("Track state parameters", "Track state parameters", "航迹状态参考系的参数", "value", None),
    ("Update track state parameters with time", "Update track state parameters with time", "随时间更新航迹状态参数", "toggle", "off"),
    ("Enable memory management", "Enable memory management", "启用内存管理", "toggle", "off"),
    ("Simulate using", "Simulate using", "要运行的仿真类型 Interpreted", "choice", "Execution"),
    ("Threshold for assigning detections to tracks", "Threshold for assigning detections to tracks", "将检测分配给航迹的阈值 30*[1", "value", "Inf]"),
    ("Threshold to initialize a track", "Threshold to initialize a track", "初始化航迹的阈值", "value", "0"),
    ("Probability of detection", "Probability of detection", "检测概率", "value", "0.9"),
    ("Spatial density of clutter measurements", "Spatial density of clutter measurements", "杂波测量的空间密度", "value", "1e-5"),
    ("Type of track confirmation and deletion logic", "Type of track confirmation and deletion logic", "确认和删除逻辑类型", "choice", "History"),
    ("Confirmation threshold [M N]", "Confirmation threshold [M N]", "历史逻辑的航迹确认阈值", "value", "[2, 3]"),
    ("Deletion threshold [P Q]", "Deletion threshold [P Q]", "历史逻辑的航迹删除阈值", "value", "[5, 5]"),
    ("Threshold for registering 'hit' or 'miss'", "Threshold for registering 'hit' or 'miss'", "注册", "value", "'Hit' or a 'Miss' 0.2"),
    ("Confirmation threshold [Probability]", "Confirmation threshold [Probability]", "积分逻辑的航迹确认阈值", "value", "0.95"),
    ("Deletion threshold [Probability]", "Deletion threshold [Probability]", "积分逻辑的航迹删除阈值", "value", "0.1"),
    ("Spatial density of new targets", "Spatial density of new targets", "新目标的空间密度", "value", "1e-5"),
    ("Time rate of true target deaths", "Time rate of true target deaths", "真实目标消亡的时间速率", "value", "0.01"),
    ("Prediction time source", "Prediction time source", "预测时间来源", "choice", "Auto"),
    ("Enable cost matrix input", "Enable cost matrix input", "启用代价矩阵输入端口", "toggle", "off"),
    ("Enable detectable track IDs input", "Enable detectable track IDs input", "启用可检测航迹 ID 输入", "toggle", "off"),
    ("Enable tentative tracks output", "Enable tentative tracks output", "启用暂定航迹输出端口", "toggle", "off"),
    ("Enable all tracks output", "Enable all tracks output", "启用所有航迹输出端口", "toggle", "off"),
    ("Enable information output", "Enable information output", "启用分析信息的输出端口", "toggle", "off"),
    ("Source of output bus name", "Source of output bus name", "输出航迹总线名称的来源", "choice", "Auto"),
    ("Source of output info bus name", "Source of output info bus name", "输出信息总线名称的来源", "choice", "Auto"),
    ("Maximum number of detections per sensor", "Maximum number of detections per sensor", "每个传感器的最大检测数", "value", "100"),
    ("Maximum number of detections per cluster", "Maximum number of detections per cluster", "每个聚类的最大检测数", "value", "5"),
    ("Maximum number of tracks per cluster", "Maximum number of tracks per cluster", "每个聚类的最大航迹数", "value", "5"),
    ("Handle run-time violation of cluster size", "Handle run-time violation of cluster size", "处理聚类大小的运行时违规", "choice", "Auto"),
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
    # Filter initialization function：选择量，按文档取值分支
    _v = _get(values, "Filter initialization function")
    if _v is None:
        parts.append("滤波器初始化函数 = initcvekf")
    elif _same(_v, "initcvekf"):
        parts.append("滤波器初始化函数 = initcvekf")
    elif _same(_v, "function name"):
        parts.append("滤波器初始化函数 = function name")
    else:
        parts.append("滤波器初始化函数 = " + _one(_v))
    # Value of k for k-best JPDA：要填值或数据，取实例值或占位符
    _v = _get(values, "Value of k for k-best JPDA")
    if _v in (None, ''):
        parts.append("k-best = JPDA 的 k 值 inf")
    else:
        parts.append("k-best = " + _one(_v))
    # Feasible joint events generation function name：选择量，按文档取值分支
    _v = _get(values, "Feasible joint events generation function name")
    if _v is None:
        parts.append("可行联合事件生成函数名称 = jpdaEvents")
    elif _same(_v, "jpdaEvents"):
        parts.append("可行联合事件生成函数名称 = jpdaEvents")
    elif _same(_v, "function name"):
        parts.append("可行联合事件生成函数名称 = function name")
    else:
        parts.append("可行联合事件生成函数名称 = " + _one(_v))
    # Maximum number of tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of tracks")
    if _v in (None, ''):
        parts.append("最大航迹数 = 100")
    else:
        parts.append("最大航迹数 = " + _one(_v))
    # Maximum number of sensors：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of sensors")
    if _v in (None, ''):
        parts.append("最大传感器数 = 20")
    else:
        parts.append("最大传感器数 = " + _one(_v))
    # Absolute tolerance between time stamps of detections：要填值或数据，取实例值或占位符
    _v = _get(values, "Absolute tolerance between time stamps of detections")
    if _v in (None, ''):
        parts.append("检测的时间戳之间的绝对容差 = 20")
    else:
        parts.append("检测的时间戳之间的绝对容差 = " + _one(_v))
    # Out-of-sequence measurements handling：选择量，按文档取值分支
    _v = _get(values, "Out-of-sequence measurements handling")
    if _v is None:
        parts.append("乱序测量处理 = Terminate")
    elif _same(_v, "Terminate"):
        parts.append("乱序测量处理 = Terminate")
    elif _same(_v, "Neglect"):
        parts.append("乱序测量处理 = Neglect")
    elif _same(_v, "Retrodiction"):
        parts.append("乱序测量处理 = Retrodiction")
    else:
        parts.append("乱序测量处理 = " + _one(_v))
    # Maximum number of OOSM steps：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of OOSM steps")
    if _v in (None, ''):
        parts.append("最大 = OOSM 步数 3")
    else:
        parts.append("最大 = " + _one(_v))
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
    # Enable memory management：开关量，if/else 分支
    _v = _get(values, "Enable memory management")
    if _v is None:
        parts.append("启用内存管理 = 关")
    elif _on(_v):
        parts.append("启用内存管理 = 开")
    else:
        parts.append("启用内存管理 = 关")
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
    # Threshold for assigning detections to tracks：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for assigning detections to tracks")
    if _v in (None, ''):
        parts.append("将检测分配给航迹的阈值 30*[1 = Inf]")
    else:
        parts.append("将检测分配给航迹的阈值 30*[1 = " + _one(_v))
    # Threshold to initialize a track：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold to initialize a track")
    if _v in (None, ''):
        parts.append("初始化航迹的阈值 = 0")
    else:
        parts.append("初始化航迹的阈值 = " + _one(_v))
    # Probability of detection：要填值或数据，取实例值或占位符
    _v = _get(values, "Probability of detection")
    if _v in (None, ''):
        parts.append("检测概率 = 0.9")
    else:
        parts.append("检测概率 = " + _one(_v))
    # Spatial density of clutter measurements：要填值或数据，取实例值或占位符
    _v = _get(values, "Spatial density of clutter measurements")
    if _v in (None, ''):
        parts.append("杂波测量的空间密度 = 1e-5")
    else:
        parts.append("杂波测量的空间密度 = " + _one(_v))
    # Type of track confirmation and deletion logic：选择量，按文档取值分支
    _v = _get(values, "Type of track confirmation and deletion logic")
    if _v is None:
        parts.append("确认和删除逻辑类型 = History")
    elif _same(_v, "History"):
        parts.append("确认和删除逻辑类型 = History")
    elif _same(_v, "Integrated"):
        parts.append("确认和删除逻辑类型 = Integrated")
    else:
        parts.append("确认和删除逻辑类型 = " + _one(_v))
    # Confirmation threshold [M N]：要填值或数据，取实例值或占位符
    _v = _get(values, "Confirmation threshold [M N]")
    if _v in (None, ''):
        parts.append("历史逻辑的航迹确认阈值 = [2, 3]")
    else:
        parts.append("历史逻辑的航迹确认阈值 = " + _one(_v))
    # Deletion threshold [P Q]：要填值或数据，取实例值或占位符
    _v = _get(values, "Deletion threshold [P Q]")
    if _v in (None, ''):
        parts.append("历史逻辑的航迹删除阈值 = [5, 5]")
    else:
        parts.append("历史逻辑的航迹删除阈值 = " + _one(_v))
    # Threshold for registering 'hit' or 'miss'：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold for registering 'hit' or 'miss'")
    if _v in (None, ''):
        parts.append("注册 = 'Hit' 或 'Miss' 的阈值 0.2")
    else:
        parts.append("注册 = " + _one(_v))
    # Confirmation threshold [Probability]：要填值或数据，取实例值或占位符
    _v = _get(values, "Confirmation threshold [Probability]")
    if _v in (None, ''):
        parts.append("积分逻辑的航迹确认阈值 = 0.95")
    else:
        parts.append("积分逻辑的航迹确认阈值 = " + _one(_v))
    # Deletion threshold [Probability]：要填值或数据，取实例值或占位符
    _v = _get(values, "Deletion threshold [Probability]")
    if _v in (None, ''):
        parts.append("积分逻辑的航迹删除阈值 = 0.1")
    else:
        parts.append("积分逻辑的航迹删除阈值 = " + _one(_v))
    # Spatial density of new targets：要填值或数据，取实例值或占位符
    _v = _get(values, "Spatial density of new targets")
    if _v in (None, ''):
        parts.append("新目标的空间密度 = 1e-5")
    else:
        parts.append("新目标的空间密度 = " + _one(_v))
    # Time rate of true target deaths：要填值或数据，取实例值或占位符
    _v = _get(values, "Time rate of true target deaths")
    if _v in (None, ''):
        parts.append("真实目标消亡的时间速率 = 0.01")
    else:
        parts.append("真实目标消亡的时间速率 = " + _one(_v))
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
    # Maximum number of detections per sensor：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of detections per sensor")
    if _v in (None, ''):
        parts.append("每个传感器的最大检测数 = 100")
    else:
        parts.append("每个传感器的最大检测数 = " + _one(_v))
    # Maximum number of detections per cluster：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of detections per cluster")
    if _v in (None, ''):
        parts.append("每个聚类的最大检测数 = 5")
    else:
        parts.append("每个聚类的最大检测数 = " + _one(_v))
    # Maximum number of tracks per cluster：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum number of tracks per cluster")
    if _v in (None, ''):
        parts.append("每个聚类的最大航迹数 = 5")
    else:
        parts.append("每个聚类的最大航迹数 = " + _one(_v))
    # Handle run-time violation of cluster size：选择量，按文档取值分支
    _v = _get(values, "Handle run-time violation of cluster size")
    if _v is None:
        parts.append("处理聚类大小的运行时违规 = Auto")
    elif _same(_v, "Auto"):
        parts.append("处理聚类大小的运行时违规 = Auto")
    elif _same(_v, "Property"):
        parts.append("处理聚类大小的运行时违规 = Property")
    else:
        parts.append("处理聚类大小的运行时违规 = " + _one(_v))

