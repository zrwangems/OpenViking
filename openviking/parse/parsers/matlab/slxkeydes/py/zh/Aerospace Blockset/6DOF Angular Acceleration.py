# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Equations of Motion/6DOF/b_6DOF_Angular_Acceleration.md
"""块描述：6DOF Angular Acceleration（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "6DOF Angular Acceleration"
TITLE = "6DOF Angular Acceleration"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Equations of Motion/6DOF/b_6DOF_Angular_Acceleration.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "实现相对于体轴的六自由度运动方程的四元数表示"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "6DOF (Quaternion) 模块实现相对于体轴的六自由度运动方程的四元数表示。有关坐标系和平移动力学的说明，请参阅 6DOF (Euler Angles) 模块的模块说明。 有关四元数向量变化率积分的详细信息，请参阅算法。 6DOF (Quaternion)、Simple Variable Mass 6DOF (Quaternion) 和 Custom Variable Mass 6DOF (Quaternion) 模块是同一模块的替代配置。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("F xyz (N)", "input", "施加的力 three-element vector"),
    ("M xyz (N-m)", "input", "施加的力矩 three-element vector"),
    ("V e", "output", "平面地球参考坐标系中的速度 three-element vector"),
    ("X e", "output", "平面地球参考坐标系中的位置 three-element vector"),
    ("φ θ ψ (rad)", "output", "欧拉旋转角 three-element vector"),
    ("q", "output", "四元数 4-by-1 vector"),
    ("DCM be", "output", "坐标变换 3-by-3 matrix"),
    ("V b", "output", "体固连坐标系中的速度 three-element vector"),
    ("ω b (rad/s)", "output", "体固连坐标轴中的角速率 three-element vector"),
    ("m", "output", "质量 scalar"),
    ("I", "output", "惯性张量矩阵 3-by-3 matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "输入和输出单位 Metric", "choice", "(MKS)"),
    ("Mass type", "Mass type", "质量类型", "choice", "Fixed"),
    ("Initial position in inertial axes [Xe,Ye,Ze]", "Initial position in inertial axes [Xe,Ye,Ze]", "惯性坐标轴中的位置", "value", "[0 0 0]"),
    ("Initial velocity in body axes [U,v,w]", "Initial velocity in body axes [U,v,w]", "体轴中的速度", "value", "[0 0 0]"),
    ("Initial Euler orientation [roll, pitch, yaw]", "Initial Euler orientation [roll, pitch, yaw]", "初始欧拉姿态", "value", "[0 0 0]"),
    ("Initial body rotation rates [p,q,r]", "Initial body rotation rates [p,q,r]", "初始机体旋转", "value", "[0 0 0]"),
    ("Initial mass", "Initial mass", "初始质量", "value", "1.0"),
    ("Inertia", "Inertia", "惯性", "value", "eye(3)"),
    ("Position: e.g., （'Xe','Ye','Ze'）", "Position: e.g., （'Xe','Ye','Ze'）", "位置状态名称", "choice", "''"),
    ("Velocity: e.g., （'U','v','w'）", "Velocity: e.g., （'U','v','w'）", "速度状态名称", "choice", "''"),
    ("Quaternion: e.g., （'qr','qi','qj','qk'）", "Quaternion: e.g., （'qr','qi','qj','qk'）", "四元数向量状态名称", "choice", "''"),
    ("Body rotation rates: e.g., （'p','q','r'）", "Body rotation rates: e.g., （'p','q','r'）", "机体旋转状态名称", "choice", "''"),
    ("Output mass properties for acceleration computation", "Output mass properties for acceleration computation", "包含用于加速度端口的质量属性", "toggle", "off"),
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
    # Mass type：选择量，按文档取值分支
    _v = _get(values, "Mass type")
    if _v is None:
        parts.append("质量类型 = Fixed")
    elif _same(_v, "Fixed"):
        parts.append("质量类型 = Fixed")
    elif _same(_v, "Simple Variable"):
        parts.append("质量类型 = Simple Variable")
    elif _same(_v, "Custom Variable"):
        parts.append("质量类型 = Custom Variable")
    else:
        parts.append("质量类型 = " + _one(_v))
    # Initial position in inertial axes [Xe,Ye,Ze]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position in inertial axes [Xe,Ye,Ze]")
    if _v in (None, ''):
        parts.append("惯性坐标轴中的位置 = [0 0 0]")
    else:
        parts.append("惯性坐标轴中的位置 = " + _one(_v))
    # Initial velocity in body axes [U,v,w]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial velocity in body axes [U,v,w]")
    if _v in (None, ''):
        parts.append("体轴中的速度 = [0 0 0]")
    else:
        parts.append("体轴中的速度 = " + _one(_v))
    # Initial Euler orientation [roll, pitch, yaw]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial Euler orientation [roll, pitch, yaw]")
    if _v in (None, ''):
        parts.append("初始欧拉姿态 = [0 0 0]")
    else:
        parts.append("初始欧拉姿态 = " + _one(_v))
    # Initial body rotation rates [p,q,r]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial body rotation rates [p,q,r]")
    if _v in (None, ''):
        parts.append("初始机体旋转 = [0 0 0]")
    else:
        parts.append("初始机体旋转 = " + _one(_v))
    # Initial mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial mass")
    if _v in (None, ''):
        parts.append("初始质量 = 1.0")
    else:
        parts.append("初始质量 = " + _one(_v))
    # Inertia：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia")
    if _v in (None, ''):
        parts.append("惯性 = eye(3)")
    else:
        parts.append("惯性 = " + _one(_v))
    # Position: e.g., （'Xe','Ye','Ze'）：选择量，按文档取值分支
    _v = _get(values, "Position: e.g., （'Xe','Ye','Ze'）")
    if _v is None:
        parts.append("位置状态名称 = ''")
    elif _same(_v, "''"):
        parts.append("位置状态名称 = ''")
    elif _same(_v, "comma-separated list surrounded by braces"):
        parts.append("位置状态名称 = comma-separated list surrounded by braces")
    else:
        parts.append("位置状态名称 = " + _one(_v))
    # Velocity: e.g., （'U','v','w'）：选择量，按文档取值分支
    _v = _get(values, "Velocity: e.g., （'U','v','w'）")
    if _v is None:
        parts.append("速度状态名称 = ''")
    elif _same(_v, "''"):
        parts.append("速度状态名称 = ''")
    elif _same(_v, "comma-separated list surrounded by braces"):
        parts.append("速度状态名称 = comma-separated list surrounded by braces")
    else:
        parts.append("速度状态名称 = " + _one(_v))
    # Quaternion: e.g., （'qr','qi','qj','qk'）：选择量，按文档取值分支
    _v = _get(values, "Quaternion: e.g., （'qr','qi','qj','qk'）")
    if _v is None:
        parts.append("四元数向量状态名称 = ''")
    elif _same(_v, "''"):
        parts.append("四元数向量状态名称 = ''")
    elif _same(_v, "comma-separated list surrounded by braces"):
        parts.append("四元数向量状态名称 = comma-separated list surrounded by braces")
    else:
        parts.append("四元数向量状态名称 = " + _one(_v))
    # Body rotation rates: e.g., （'p','q','r'）：选择量，按文档取值分支
    _v = _get(values, "Body rotation rates: e.g., （'p','q','r'）")
    if _v is None:
        parts.append("机体旋转状态名称 = ''")
    elif _same(_v, "''"):
        parts.append("机体旋转状态名称 = ''")
    elif _same(_v, "comma-separated list surrounded by braces"):
        parts.append("机体旋转状态名称 = comma-separated list surrounded by braces")
    else:
        parts.append("机体旋转状态名称 = " + _one(_v))
    # Output mass properties for acceleration computation：开关量，if/else 分支
    _v = _get(values, "Output mass properties for acceleration computation")
    if _v is None:
        parts.append("包含用于加速度端口的质量属性 = 关")
    elif _on(_v):
        parts.append("包含用于加速度端口的质量属性 = 开")
    else:
        parts.append("包含用于加速度端口的质量属性 = 关")

