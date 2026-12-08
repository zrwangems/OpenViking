# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Aerospace Blockset/Equations of Motion/6DOF/Simple_Variable_Mass_6DOF_ECEF_Quaternion.md
"""块描述：6DOF EoM (ECEF)（Aerospace Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "6DOF EoM (ECEF)"
TITLE = "Simple Variable Mass 6DOF ECEF (Quaternion)"
TOOLBOX = "Aerospace Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Aerospace Blockset/Equations of Motion/6DOF/Simple_Variable_Mass_6DOF_ECEF_Quaternion.md",
    "Aerospace Blockset/Equations of Motion/6DOF/b_6DOF_ECEF_Quaternion.md",
    "Aerospace Blockset/Equations of Motion/6DOF/Custom_Variable_Mass_6DOF_ECEF_Quaternion.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "实现简单变质量六自由度运动方程在地心地球固连（ECEF）坐标中的四元数表示"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Simple Variable Mass 6DOF ECEF (Quaternion) 模块实现简单变质量六自由度运动方程在地心地球固连（ECEF）坐标中的四元数表示。它考虑地心地球固连（ECEF）坐标系 (XECEF, YECEF, ZECEF) 相对于地心惯性（ECI）参考坐标系 (XECI, YECI, ZECI) 的旋转。ECEF 坐标系的原点是地球中心。有关 ECEF 坐标系的详细信息，请参阅算法。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("F xyz", "input", "施加的力 three-element vector"),
    ("M xyz", "input", "施加的力矩 three-element vector"),
    ("dm/dt", "input", "质量变化率 scalar"),
    ("L G (0)", "input", "格林尼治初始天体经度 scalar"),
    ("L PM (0)", "input", "本初子午线初始天体经度角 scalar"),
    ("V re", "input", "相对速度 three-element vector"),
    ("V ff", "output", "物体相对于 ECEF 坐标系的速度， three-element vector"),
    ("X ff", "output", "ECEF 参考坐标系中的位置 three-element vector"),
    ("μ l h", "output", "以大地纬度、经度和高度表示的位置 three-element vector | M-by-3 array"),
    ("φ θ Ψ (rad)", "output", "物体旋转角度 three-element vector"),
    ("DCM bi", "output", "从 ECI 轴的坐标变换 3-by-3 matrix"),
    ("DCM be", "output", "从 NED 轴到体轴系的坐标变换 3-by-3 matrix"),
    ("DCM ef", "output", "从固定坐标系轴的坐标变换 3-by-3 matrix"),
    ("V b", "output", "物体相对于固定坐标系的速度 three-element vector"),
    ("ω rel", "output", "物体相对于 NED 坐标系的相对角速率 three-element vector"),
    ("ω b", "output", "物体相对于惯性坐标系的角速率 three-element vector"),
    ("dω b /dt", "output", "物体相对于惯性坐标系的角加速度 three-element vector"),
    ("A bb", "output", "体轴系中的加速度 three-element vector"),
    ("Fuel", "output", "燃料箱状态 scalar"),
    ("A b ff", "output", "体轴系中的加速度 three-element vector"),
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
    ("Initial position in geodetic latitude, longitude and altitude [mu,l,h]", "Initial position in geodetic latitude, longitude and altitude [mu,l,h]", "刚体的初始位置", "value", "[0 0 0]"),
    ("Initial velocity in body axes [U,v,w]", "Initial velocity in body axes [U,v,w]", "体轴中的速度", "value", "[0 0 0]"),
    ("Initial Euler orientation [roll, pitch, yaw]", "Initial Euler orientation [roll, pitch, yaw]", "初始欧拉姿态", "value", "[0 0 0]"),
    ("Initial body rotation rates [p,q,r]", "Initial body rotation rates [p,q,r]", "初始机体旋转", "value", "[0 0 0]"),
    ("Initial mass", "Initial mass", "初始质量", "value", "1.0"),
    ("Empty mass", "Empty mass", "空载质量", "value", "0.5"),
    ("Full mass", "Full mass", "机体的满载质量", "value", "2.0"),
    ("Inertia", "Inertia", "惯性", "value", "eye(3)"),
    ("Empty inertia", "Empty inertia", "空载惯性矩阵", "value", "eye(3)"),
    ("Full inertia", "Full inertia", "机体的满载惯性", "value", "2*eye(3)"),
    ("Include mass flow relative velocity", "Include mass flow relative velocity", "质量流相对速度端口", "toggle", "off"),
    ("Include inertial acceleration", "Include inertial acceleration", "包括惯性加速度端口", "toggle", "off"),
    ("Planet model", "Planet model", "行星模型 Earth", "choice", "(WGS84)"),
    ("Equatorial radius", "Equatorial radius", "行星赤道半径", "value", "6378137"),
    ("Flattening", "Flattening", "行星扁率", "value", "1/298.257223563"),
    ("Rotational rate", "Rotational rate", "旋转速率", "value", "7292115e-11"),
    ("Celestial longitude of Greenwich source", "Celestial longitude of Greenwich source", "格林尼治子午线初始天体经度的来源", "choice", "Internal"),
    ("Celestial longitude of Greenwich [deg]", "Celestial longitude of Greenwich [deg]", "初始角度", "value", "0"),
    ("Celestial longitude of prime meridian source", "Celestial longitude of prime meridian source", "本初子午线初始天体经度的来源", "choice", "Internal"),
    ("Celestial longitude of prime meridian [deg]", "Celestial longitude of prime meridian [deg]", "初始角度", "value", "0"),
    ("Quaternion vector: e.g., （'qr','qi','qj','qk'）", "Quaternion vector: e.g., （'qr','qi','qj','qk'）", "四元数向量状态名称", "choice", "''"),
    ("Body rotation rates: e.g., （'p','q','r'）", "Body rotation rates: e.g., （'p','q','r'）", "机体旋转状态名称", "choice", "''"),
    ("Velocity: e.g., （'U','v','w'）", "Velocity: e.g., （'U','v','w'）", "速度状态名称", "choice", "''"),
    ("Fixed frame position: e.g., （'Xff', 'Yff', 'Zff'）", "Fixed frame position: e.g., （'Xff', 'Yff', 'Zff'）", "ECEF 位置状态名称", "choice", "''"),
    ("Inertial position: e.g., （'Xinertial', 'Yinertial', 'Zinertial'）", "Inertial position: e.g., （'Xinertial', 'Yinertial', 'Zinertial'）", "惯性位置状态名称", "choice", "''"),
    ("Celestial longitude of Greenwich: e.g., 'LG'", "Celestial longitude of Greenwich: e.g., 'LG'", "天体经度状态名称", "value", "''"),
    ("Celestial longitude of prime meridian: e.g., 'LPM'", "Celestial longitude of prime meridian: e.g., 'LPM'", "本初子午线天体经度", "value", "''"),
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
    # Initial position in geodetic latitude, longitude and altitude [mu,l,h]：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial position in geodetic latitude, longitude and altitude [mu,l,h]")
    if _v in (None, ''):
        parts.append("刚体的初始位置 = [0 0 0]")
    else:
        parts.append("刚体的初始位置 = " + _one(_v))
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
    # Inertia：要填值或数据，取实例值或占位符
    _v = _get(values, "Inertia")
    if _v in (None, ''):
        parts.append("惯性 = eye(3)")
    else:
        parts.append("惯性 = " + _one(_v))
    # Empty inertia：要填值或数据，取实例值或占位符
    _v = _get(values, "Empty inertia")
    if _v in (None, ''):
        parts.append("空载惯性矩阵 = eye(3)")
    else:
        parts.append("空载惯性矩阵 = " + _one(_v))
    # Full inertia：要填值或数据，取实例值或占位符
    _v = _get(values, "Full inertia")
    if _v in (None, ''):
        parts.append("机体的满载惯性 = 2*eye(3)")
    else:
        parts.append("机体的满载惯性 = " + _one(_v))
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
    # Planet model：选择量，按文档取值分支
    _v = _get(values, "Planet model")
    if _v is None:
        parts.append("行星模型 Earth = (WGS84)")
    elif _same(_v, "(WGS84)"):
        parts.append("行星模型 Earth = (WGS84)")
    elif _same(_v, "Custom"):
        parts.append("行星模型 Earth = Custom")
    else:
        parts.append("行星模型 Earth = " + _one(_v))
    # Equatorial radius：要填值或数据，取实例值或占位符
    _v = _get(values, "Equatorial radius")
    if _v in (None, ''):
        parts.append("行星赤道半径 = 6378137")
    else:
        parts.append("行星赤道半径 = " + _one(_v))
    # Flattening：要填值或数据，取实例值或占位符
    _v = _get(values, "Flattening")
    if _v in (None, ''):
        parts.append("行星扁率 = 1/298.257223563")
    else:
        parts.append("行星扁率 = " + _one(_v))
    # Rotational rate：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotational rate")
    if _v in (None, ''):
        parts.append("旋转速率 = 7292115e-11")
    else:
        parts.append("旋转速率 = " + _one(_v))
    # Celestial longitude of Greenwich source：选择量，按文档取值分支
    _v = _get(values, "Celestial longitude of Greenwich source")
    if _v is None:
        parts.append("格林尼治子午线初始天体经度的来源 = Internal")
    elif _same(_v, "Internal"):
        parts.append("格林尼治子午线初始天体经度的来源 = Internal")
    elif _same(_v, "External"):
        parts.append("格林尼治子午线初始天体经度的来源 = External")
    else:
        parts.append("格林尼治子午线初始天体经度的来源 = " + _one(_v))
    # Celestial longitude of Greenwich [deg]：要填值或数据，取实例值或占位符
    _v = _get(values, "Celestial longitude of Greenwich [deg]")
    if _v in (None, ''):
        parts.append("初始角度 = 0")
    else:
        parts.append("初始角度 = " + _one(_v))
    # Celestial longitude of prime meridian source：选择量，按文档取值分支
    _v = _get(values, "Celestial longitude of prime meridian source")
    if _v is None:
        parts.append("本初子午线初始天体经度的来源 = Internal")
    elif _same(_v, "Internal"):
        parts.append("本初子午线初始天体经度的来源 = Internal")
    elif _same(_v, "External"):
        parts.append("本初子午线初始天体经度的来源 = External")
    else:
        parts.append("本初子午线初始天体经度的来源 = " + _one(_v))
    # Celestial longitude of prime meridian [deg]：要填值或数据，取实例值或占位符
    _v = _get(values, "Celestial longitude of prime meridian [deg]")
    if _v in (None, ''):
        parts.append("初始角度 = 0")
    else:
        parts.append("初始角度 = " + _one(_v))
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
    # Fixed frame position: e.g., （'Xff', 'Yff', 'Zff'）：选择量，按文档取值分支
    _v = _get(values, "Fixed frame position: e.g., （'Xff', 'Yff', 'Zff'）")
    if _v is None:
        parts.append("ECEF 位置状态名称 = ''")
    elif _same(_v, "''"):
        parts.append("ECEF 位置状态名称 = ''")
    elif _same(_v, "comma-separated list surrounded by braces"):
        parts.append("ECEF 位置状态名称 = comma-separated list surrounded by braces")
    else:
        parts.append("ECEF 位置状态名称 = " + _one(_v))
    # Inertial position: e.g., （'Xinertial', 'Yinertial', 'Zinertial'）：选择量，按文档取值分支
    _v = _get(values, "Inertial position: e.g., （'Xinertial', 'Yinertial', 'Zinertial'）")
    if _v is None:
        parts.append("惯性位置状态名称 = ''")
    elif _same(_v, "''"):
        parts.append("惯性位置状态名称 = ''")
    elif _same(_v, "comma-separated list surrounded by braces"):
        parts.append("惯性位置状态名称 = comma-separated list surrounded by braces")
    else:
        parts.append("惯性位置状态名称 = " + _one(_v))
    # Celestial longitude of Greenwich: e.g., 'LG'：要填值或数据，取实例值或占位符
    _v = _get(values, "Celestial longitude of Greenwich: e.g., 'LG'")
    if _v in (None, ''):
        parts.append("天体经度状态名称 = ''")
    else:
        parts.append("天体经度状态名称 = " + _one(_v))
    # Celestial longitude of prime meridian: e.g., 'LPM'：要填值或数据，取实例值或占位符
    _v = _get(values, "Celestial longitude of prime meridian: e.g., 'LPM'")
    if _v in (None, ''):
        parts.append("本初子午线天体经度 = ''")
    else:
        parts.append("本初子午线天体经度 = " + _one(_v))
    # Mass: e.g., 'mass'：要填值或数据，取实例值或占位符
    _v = _get(values, "Mass: e.g., 'mass'")
    if _v in (None, ''):
        parts.append("质量状态名称 = ''")
    else:
        parts.append("质量状态名称 = " + _one(_v))

