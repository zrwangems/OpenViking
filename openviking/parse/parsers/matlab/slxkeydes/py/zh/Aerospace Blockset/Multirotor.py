# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Propulsion/Multirotor.md
"""块描述：Multirotor（Aerospace Blockset，中文）。

key 由块本身算出（block_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Multirotor"
TITLE = "Multirotor"
TOOLBOX = "Aerospace Blockset"
KIND = "block_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Propulsion/Multirotor.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "计算气动力和力矩"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Multirotor 模块计算由多个旋转螺旋桨或旋翼（例如四轴飞行器）在全部三个维度上生成的气动力和力矩。您还可以包含简化的挥舞（或稳态）空气动力学。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Ω (rad/sec)", "input", "旋翼转速 N -element vector"),
    ("ρ", "input", "空气密度 positive scalar"),
    ("V b", "input", "旋翼的机体速度 3-by-1 vector | 1-by-3 vector"),
    ("ω b", "input", "角速度 3-by-1 vector | 1-by-3 vector"),
    ("θ 0", "input", "桨叶总距角 N-by-1 vector | 1-by-N vector"),
    ("θ c", "input", "横向周期变距桨距角 N-by-1 vector | 1-by-N vector"),
    ("θ s", "input", "纵向周期变距桨距角 N-by-1 vector | 1-by-N vector"),
    ("C T", "input", "输入推力系数 nonzero positive scalar | N-by-1 vector"),
    ("C Q", "input", "输入转矩系数 nonzero positive scalar | N-by-1 vector"),
    ("F xyz (N)", "output", "总力 three-element vector"),
    ("M xyz (Nm)", "output", "净力矩 three-element vector"),
    ("C T", "output", "计算得出的推力系数 positive vector"),
    ("C Q", "output", "计算得出的转矩系数 positive vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "输入和输出单位 Metric", "choice", "(MKS)"),
    ("Modeling", "Modeling", "旋翼推力计算方法", "choice", "Without flap effects"),
    ("Include pitch angle inputs", "Include pitch angle inputs", "启用桨距角输入", "toggle", "off"),
    ("Configuration", "Configuration", "飞行器配置 Quadcopter", "choice", "X"),
    ("Arm length (m)", "Arm length (m)", "飞行器臂长", "value", "0.0624"),
    ("Height (m)", "Height (m)", "相对于飞行器重心的垂直偏移", "value", "-0.0159"),
    ("CT and CQ Source", "CT and CQ Source", "用于选择推力系数和扭矩系数值来源的下拉菜单", "choice", "'Dialog'"),
    ("Thrust coefficient (CT)", "Thrust coefficient (CT)", "推力系数", "value", "0.0107"),
    ("Torque coefficient (CQ)", "Torque coefficient (CQ)", "扭矩系数", "value", "7.8263e-4"),
    ("Number of blades", "Number of blades", "每个旋翼的叶片数", "value", "2"),
    ("Output computed CT and CQ", "Output computed CT and CQ", "输出计算得到的推力系数和扭矩系数", "toggle", "off"),
    ("Radius (m)", "Radius (m)", "旋翼半径", "value", "0.0330"),
    ("Chord (m)", "Chord (m)", "叶片弦长", "value", "0.0080"),
    ("Hinge offset (m)", "Hinge offset (m)", "铰链偏移", "value", "0"),
    ("Lift curve slope (per rad)", "Lift curve slope (per rad)", "升力曲线斜率", "value", "5.5"),
    ("Mean drag coefficient", "Mean drag coefficient", "平均阻力系数", "value", "0"),
    ("Lock number", "Lock number", "洛克数", "value", "0.6051"),
    ("Twist distribution", "Twist distribution", "旋翼叶片扭转分布", "choice", "Linear"),
    ("Blade root angle (rad)", "Blade root angle (rad)", "叶片根部桨距角", "value", "0.2548"),
    ("Blade twist angle (rad)", "Blade twist angle (rad)", "叶片扭转角", "value", "-0.1361"),
    ("Blade tip angle (rad)", "Blade tip angle (rad)", "叶尖桨距角", "value", "0.1018"),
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
    # Units：选择量，按文档取值分支
    _v = _get(values, "Units")
    if _v is None:
        parts.append("输入和输出单位 Metric = (MKS)")
    elif _same(_v, "(MKS)"):
        parts.append("输入和输出单位 Metric = (MKS)")
    elif _same(_v, "English (Velocity in ft/s)"):
        parts.append("输入和输出单位 Metric = English (Velocity in ft/s)")
    elif _same(_v, "English (Velocity in kts)"):
        parts.append("输入和输出单位 Metric = English (Velocity in kts)")
    else:
        parts.append("输入和输出单位 Metric = " + _one(_v))
    # Modeling：选择量，按文档取值分支
    _v = _get(values, "Modeling")
    if _v is None:
        parts.append("旋翼推力计算方法 = Without flap effects")
    elif _same(_v, "Without flap effects"):
        parts.append("旋翼推力计算方法 = Without flap effects")
    elif _same(_v, "With flap effects"):
        parts.append("旋翼推力计算方法 = With flap effects")
    else:
        parts.append("旋翼推力计算方法 = " + _one(_v))
    # Include pitch angle inputs：开关量，if/else 分支
    _v = _get(values, "Include pitch angle inputs")
    if _v is None:
        parts.append("启用桨距角输入 = 关")
    elif _on(_v):
        parts.append("启用桨距角输入 = 开")
    else:
        parts.append("启用桨距角输入 = 关")
    # Configuration：选择量，按文档取值分支
    _v = _get(values, "Configuration")
    if _v is None:
        parts.append("飞行器配置 Quadcopter = X")
    elif _same(_v, "X"):
        parts.append("飞行器配置 Quadcopter = X")
    elif _same(_v, "Quadcopter +"):
        parts.append("飞行器配置 Quadcopter = Quadcopter +")
    else:
        parts.append("飞行器配置 Quadcopter = " + _one(_v))
    # Arm length (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Arm length (m)")
    if _v in (None, ''):
        parts.append("飞行器臂长 = 0.0624")
    else:
        parts.append("飞行器臂长 = " + _one(_v))
    # Height (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Height (m)")
    if _v in (None, ''):
        parts.append("相对于飞行器重心的垂直偏移 = -0.0159")
    else:
        parts.append("相对于飞行器重心的垂直偏移 = " + _one(_v))
    # CT and CQ Source：选择量，按文档取值分支
    _v = _get(values, "CT and CQ Source")
    if _v is None:
        parts.append("用于选择推力系数和扭矩系数值来源的下拉菜单 = 'Dialog'")
    elif _same(_v, "'Dialog'"):
        parts.append("用于选择推力系数和扭矩系数值来源的下拉菜单 = 'Dialog'")
    elif _same(_v, "'Compute using BEMT'"):
        parts.append("用于选择推力系数和扭矩系数值来源的下拉菜单 = 'Compute using BEMT'")
    elif _same(_v, "'Ports'"):
        parts.append("用于选择推力系数和扭矩系数值来源的下拉菜单 = 'Ports'")
    else:
        parts.append("用于选择推力系数和扭矩系数值来源的下拉菜单 = " + _one(_v))
    # Thrust coefficient (CT)：要填值或数据，取实例值或占位符
    _v = _get(values, "Thrust coefficient (CT)")
    if _v in (None, ''):
        parts.append("推力系数 = 0.0107")
    else:
        parts.append("推力系数 = " + _one(_v))
    # Torque coefficient (CQ)：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque coefficient (CQ)")
    if _v in (None, ''):
        parts.append("扭矩系数 = 7.8263e-4")
    else:
        parts.append("扭矩系数 = " + _one(_v))
    # Number of blades：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of blades")
    if _v in (None, ''):
        parts.append("每个旋翼的叶片数 = 2")
    else:
        parts.append("每个旋翼的叶片数 = " + _one(_v))
    # Output computed CT and CQ：开关量，if/else 分支
    _v = _get(values, "Output computed CT and CQ")
    if _v is None:
        parts.append("输出计算得到的推力系数和扭矩系数 = 关")
    elif _on(_v):
        parts.append("输出计算得到的推力系数和扭矩系数 = 开")
    else:
        parts.append("输出计算得到的推力系数和扭矩系数 = 关")
    # Radius (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radius (m)")
    if _v in (None, ''):
        parts.append("旋翼半径 = 0.0330")
    else:
        parts.append("旋翼半径 = " + _one(_v))
    # Chord (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Chord (m)")
    if _v in (None, ''):
        parts.append("叶片弦长 = 0.0080")
    else:
        parts.append("叶片弦长 = " + _one(_v))
    # Hinge offset (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Hinge offset (m)")
    if _v in (None, ''):
        parts.append("铰链偏移 = 0")
    else:
        parts.append("铰链偏移 = " + _one(_v))
    # Lift curve slope (per rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lift curve slope (per rad)")
    if _v in (None, ''):
        parts.append("升力曲线斜率 = 5.5")
    else:
        parts.append("升力曲线斜率 = " + _one(_v))
    # Mean drag coefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "Mean drag coefficient")
    if _v in (None, ''):
        parts.append("平均阻力系数 = 0")
    else:
        parts.append("平均阻力系数 = " + _one(_v))
    # Lock number：要填值或数据，取实例值或占位符
    _v = _get(values, "Lock number")
    if _v in (None, ''):
        parts.append("洛克数 = 0.6051")
    else:
        parts.append("洛克数 = " + _one(_v))
    # Twist distribution：选择量，按文档取值分支
    _v = _get(values, "Twist distribution")
    if _v is None:
        parts.append("旋翼叶片扭转分布 = Linear")
    elif _same(_v, "Linear"):
        parts.append("旋翼叶片扭转分布 = Linear")
    elif _same(_v, "Ideal"):
        parts.append("旋翼叶片扭转分布 = Ideal")
    else:
        parts.append("旋翼叶片扭转分布 = " + _one(_v))
    # Blade root angle (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Blade root angle (rad)")
    if _v in (None, ''):
        parts.append("叶片根部桨距角 = 0.2548")
    else:
        parts.append("叶片根部桨距角 = " + _one(_v))
    # Blade twist angle (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Blade twist angle (rad)")
    if _v in (None, ''):
        parts.append("叶片扭转角 = -0.1361")
    else:
        parts.append("叶片扭转角 = " + _one(_v))
    # Blade tip angle (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Blade tip angle (rad)")
    if _v in (None, ''):
        parts.append("叶尖桨距角 = 0.1018")
    else:
        parts.append("叶尖桨距角 = " + _one(_v))

