# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Equations of Motion/6DOF/Simple_Variable_Mass_6DOF_Wind_Quaternion.md
"""块描述：6DOF EoM (Wind Axis)（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "6DOF EoM (Wind Axis)"
TITLE = "Simple Variable Mass 6DOF Wind (Quaternion)"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Equations of Motion/6DOF/Simple_Variable_Mass_6DOF_Wind_Quaternion.md",
    "Aerospace Blockset/Equations of Motion/6DOF/Simple_Variable_Mass_6DOF_Wind_Wind_Angles.md",
    "Aerospace Blockset/Equations of Motion/6DOF/b_6DOF_Wind_Quaternion.md",
    "Aerospace Blockset/Equations of Motion/6DOF/b_6DOF_Wind_Wind_Angles.md",
    "Aerospace Blockset/Equations of Motion/6DOF/Custom_Variable_Mass_6DOF_Wind_Quaternion.md",
    "Aerospace Blockset/Equations of Motion/6DOF/Custom_Variable_Mass_6DOF_Wind_Wind_Angles.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "实现相对于风轴的简单变质量六自由度运动方程的四元数表示"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Simple Variable Mass 6DOF Wind (Quaternion) 模块实现相对于风轴的简单变质量六自由度运动方程的四元数表示。它考虑风固连坐标系 (Xw, Yw, Zw) 相对于平坦地球参考坐标系 (Xe, Ye, Ze) 的旋转。 Aerospace Blockset™ 使用按标量在前约定定义的四元数。有关风固连坐标系的详细信息，请参阅算法。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("F xyz (N)", "input", "施加的力 three-element vector"),
    ("M xyz (N-m)", "input", "施加的力矩 three-element vector"),
    ("dm/dt (kg/s)", "input", "质量变化率 scalar"),
    ("V re", "input", "相对速度 three-element vector"),
    ("V e", "output", "平面地球参考坐标系中的速度 three-element vector"),
    ("X e", "output", "平面地球参考坐标系中的位置 three-element vector"),
    ("μ γ x (rad)", "output", "风旋转角 three-element vector"),
    ("DCM we", "output", "坐标变换 3-by-3 matrix"),
    ("V w", "output", "风固定坐标系中的速度 three-element vector"),
    ("α β (rad)", "output", "迎角和侧滑角 two-element vector"),
    ("dα/dt dβ/dt", "output", "迎角变化率和侧滑角变化率 two-element vector"),
    ("ω b (rad/s)", "output", "体固连坐标轴中的角速率 three-element vector"),
    ("dω b /dt", "output", "体固连坐标系中的角加速度 three-element vector"),
    ("A bb", "output", "体轴系中的加速度 three-element vector"),
    ("Fuel", "output", "燃料箱状态 scalar"),
    ("A be", "output", "相对于惯性坐标系的加速度 three-element vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Units", "Units", "输入和输出单位 Metric", "choice", "(MKS)"),
    ("Mass type", "Mass type", "质量类型 Simple", "choice", "Variable"),
    ("Representation", "Representation", "运动方程表示", "choice", "Quaternion"),
    ("Initial position in inertial axes [Xe,Ye,Ze]", "Initial position in inertial axes [Xe,Ye,Ze]", "惯性坐标轴中的位置", "value", "[0 0 0]"),
    ("Initial airspeed, angle of attack, and sideslip angle [V,alpha,beta]", "Initial airspeed, angle of attack, and sideslip angle [V,alpha,beta]", "初始空速、迎角和侧滑角", "value", "[0 0 0]"),
    ("Initial wind orientation [bank angle,flight path angle,heading angle]", "Initial wind orientation [bank angle,flight path angle,heading angle]", "初始风朝向", "value", "[0 0 0]"),
    ("Initial body rotation rates [p,q,r]", "Initial body rotation rates [p,q,r]", "初始机体旋转", "value", "[0 0 0]"),
    ("Initial mass", "Initial mass", "初始质量", "value", "1.0"),
    ("Empty mass", "Empty mass", "空载质量", "value", "0.5"),
    ("Full mass", "Full mass", "机体的满载质量", "value", "2.0"),
    ("Inertia in body axis", "Inertia in body axis", "机体惯性", "value", "eye(3)"),
    ("Empty inertia matrix in body axis", "Empty inertia matrix in body axis", "空载惯量的惯性张量矩阵", "value", "eye(3)"),
    ("Full inertia matrix in body axis", "Full inertia matrix in body axis", "满载惯量的惯性张量矩阵", "value", "2*eye(3)"),
    ("Include mass flow relative velocity", "Include mass flow relative velocity", "质量流相对速度端口", "toggle", "off"),
    ("Include inertial acceleration", "Include inertial acceleration", "包括惯性加速度端口", "toggle", "off"),
    ("Position: e.g., （'Xe','Ye','Ze'）", "Position: e.g., （'Xe','Ye','Ze'）", "位置状态名称", "choice", "''"),
    ("Velocity: e.g., 'V'", "Velocity: e.g., 'V'", "速度状态名称", "value", "''"),
    ("Incidence angle e.g., 'alpha'", "Incidence angle e.g., 'alpha'", "入射角状态名称", "value", "''"),
    ("Sideslip angle e.g., 'beta'", "Sideslip angle e.g., 'beta'", "侧滑角状态名称", "value", "''"),
    ("Wind orientation e.g., （'mu', 'gamma', 'chi'）", "Wind orientation e.g., （'mu', 'gamma', 'chi'）", "风朝向状态名称", "choice", "''"),
    ("Quaternion vector: e.g., （'qr','qi','qj','qk'）", "Quaternion vector: e.g., （'qr','qi','qj','qk'）", "四元数向量状态名称", "choice", "''"),
    ("Body rotation rates: e.g., （'p','q','r'）", "Body rotation rates: e.g., （'p','q','r'）", "机体旋转状态名称", "choice", "''"),
    ("Mass: e.g., 'mass'", "Mass: e.g., 'mass'", "质量状态名称", "value", "''"),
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
        parts.append("质量类型 Simple = Variable")
    elif _same(_v, "Variable"):
        parts.append("质量类型 Simple = Variable")
    elif _same(_v, "Fixed"):
        parts.append("质量类型 Simple = Fixed")
    elif _same(_v, "Custom Variable"):
        parts.append("质量类型 Simple = Custom Variable")
    else:
        parts.append("质量类型 Simple = " + _one(_v))
    # Representation：选择量，按文档取值分支
    _v = _get(values, "Representation")
    if _v is None:
        parts.append("运动方程表示 = Quaternion")
    elif _same(_v, "Quaternion"):
        parts.append("运动方程表示 = Quaternion")
    elif _same(_v, "Wind Angles"):
        parts.append("运动方程表示 = Wind Angles")
    else:
        parts.append("运动方程表示 = " + _one(_v))
    # Initial position in inertial axes [Xe,Ye,Ze]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position in inertial axes [Xe,Ye,Ze]")
    if _v in (None, ''):
        parts.append("惯性坐标轴中的位置 = [0 0 0]")
    else:
        parts.append("惯性坐标轴中的位置 = " + _one(_v))
    # Initial airspeed, angle of attack, and sideslip angle [V,alpha,beta]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial airspeed, angle of attack, and sideslip angle [V,alpha,beta]")
    if _v in (None, ''):
        parts.append("初始空速、迎角和侧滑角 = [0 0 0]")
    else:
        parts.append("初始空速、迎角和侧滑角 = " + _one(_v))
    # Initial wind orientation [bank angle,flight path angle,heading angle]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial wind orientation [bank angle,flight path angle,heading angle]")
    if _v in (None, ''):
        parts.append("初始风朝向 = [0 0 0]")
    else:
        parts.append("初始风朝向 = " + _one(_v))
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
    # Empty mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Empty mass")
    if _v in (None, ''):
        parts.append("空载质量 = 0.5")
    else:
        parts.append("空载质量 = " + _one(_v))
    # Full mass：要填值或数据，取实例值或占位符
    _v = _get(values, "Full mass")
    if _v in (None, ''):
        parts.append("机体的满载质量 = 2.0")
    else:
        parts.append("机体的满载质量 = " + _one(_v))
    # Inertia in body axis：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia in body axis")
    if _v in (None, ''):
        parts.append("机体惯性 = eye(3)")
    else:
        parts.append("机体惯性 = " + _one(_v))
    # Empty inertia matrix in body axis：要填值或数据，取实例值或占位符
    _v = _get(values, "Empty inertia matrix in body axis")
    if _v in (None, ''):
        parts.append("空载惯量的惯性张量矩阵 = eye(3)")
    else:
        parts.append("空载惯量的惯性张量矩阵 = " + _one(_v))
    # Full inertia matrix in body axis：要填值或数据，取实例值或占位符
    _v = _get(values, "Full inertia matrix in body axis")
    if _v in (None, ''):
        parts.append("满载惯量的惯性张量矩阵 = 2*eye(3)")
    else:
        parts.append("满载惯量的惯性张量矩阵 = " + _one(_v))
    # Include mass flow relative velocity：开关量，if/else 分支
    _v = _get(values, "Include mass flow relative velocity")
    if _v is None:
        parts.append("质量流相对速度端口 = 关")
    elif _on(_v):
        parts.append("质量流相对速度端口 = 开")
    else:
        parts.append("质量流相对速度端口 = 关")
    # Include inertial acceleration：开关量，if/else 分支
    _v = _get(values, "Include inertial acceleration")
    if _v is None:
        parts.append("包括惯性加速度端口 = 关")
    elif _on(_v):
        parts.append("包括惯性加速度端口 = 开")
    else:
        parts.append("包括惯性加速度端口 = 关")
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
    # Velocity: e.g., 'V'：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity: e.g., 'V'")
    if _v in (None, ''):
        parts.append("速度状态名称 = ''")
    else:
        parts.append("速度状态名称 = " + _one(_v))
    # Incidence angle e.g., 'alpha'：要填值或数据，取实例值或占位符
    _v = _get(values, "Incidence angle e.g., 'alpha'")
    if _v in (None, ''):
        parts.append("入射角状态名称 = ''")
    else:
        parts.append("入射角状态名称 = " + _one(_v))
    # Sideslip angle e.g., 'beta'：要填值或数据，取实例值或占位符
    _v = _get(values, "Sideslip angle e.g., 'beta'")
    if _v in (None, ''):
        parts.append("侧滑角状态名称 = ''")
    else:
        parts.append("侧滑角状态名称 = " + _one(_v))
    # Wind orientation e.g., （'mu', 'gamma', 'chi'）：选择量，按文档取值分支
    _v = _get(values, "Wind orientation e.g., （'mu', 'gamma', 'chi'）")
    if _v is None:
        parts.append("风朝向状态名称 = ''")
    elif _same(_v, "''"):
        parts.append("风朝向状态名称 = ''")
    elif _same(_v, "comma-separated list surrounded by braces"):
        parts.append("风朝向状态名称 = comma-separated list surrounded by braces")
    else:
        parts.append("风朝向状态名称 = " + _one(_v))
    # Quaternion vector: e.g., （'qr','qi','qj','qk'）：选择量，按文档取值分支
    _v = _get(values, "Quaternion vector: e.g., （'qr','qi','qj','qk'）")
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
    # Mass: e.g., 'mass'：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass: e.g., 'mass'")
    if _v in (None, ''):
        parts.append("质量状态名称 = ''")
    else:
        parts.append("质量状态名称 = " + _one(_v))

