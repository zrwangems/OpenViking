# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Wheels and Tires/Dugoff_Wheel_2DOF.md
"""块描述：Dugoff 2DOF（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Dugoff 2DOF"
TITLE = "Dugoff Wheel 2DOF"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Wheels and Tires/Dugoff_Wheel_2DOF.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Dugoff Wheel 2DOF 车轮，带盘式制动器、鼓式制动器或映射制动器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Dugoff Wheel 2DOF 模块基于 H. Dugoff 模型[[1]](dugoffwheel2dof.html#mw_317bb2ee-d833-4242-91ae-ddab5653951d)实现一个简化轮胎，具备纵向和横向滑移能力。该模块使用平移摩擦模型来计算纵向与横向复合滑移期间的力和力矩，所需参数比 Combined Slip Wheel 2DOF 模块更少。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("BrkPrs", "input", "制动压力 scalar | N -by- 1 vector"),
    ("AxlTrq", "input", "车轴扭矩 scalar | N -by- 1 vector"),
    ("Vx", "input", "纵向速度 scalar | N -by- 1 vector"),
    ("Vy", "input", "横向速度 scalar | N -by- 1 vector"),
    ("Camber", "input", "倾角 scalar | N -by- 1 vector"),
    ("YawRate", "input", "轮胎角速度 scalar | N -by- 1 vector"),
    ("Prs", "input", "轮胎充气压力 scalar | N -by- 1 vector"),
    ("Gnd", "input", "地面位移 scalar | N -by- 1 vector"),
    ("Fext", "input", "施加到轮胎上的车轴力 scalar | N -by- 1 vector"),
    ("RadialDeflct", "input", "轮胎径向变形 scalar | N -by- 1 vector"),
    ("ScaleFctrs", "input", "比例因子 scalar | N -by- 1 vector"),
    ("Info", "output", "模块数据 bus"),
    ("Omega", "output", "车轮角速度 scalar | N -by- 1 vector"),
    ("Fx", "output", "车轴纵向力 scalar | N -by- 1 vector"),
    ("Fy", "output", "车轴横向力 scalar | N -by- 1 vector"),
    ("Fz", "output", "车轴垂向力 scalar | N -by- 1 vector"),
    ("Mx", "output", "侧翻力矩 scalar | N -by- 1 vector"),
    ("My", "output", "滚动阻力矩 scalar | N -by- 1 vector"),
    ("Mz", "output", "回正力矩 scalar | N -by- 1 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Tire type", "Tire type", "选择类型", "value", "User defined"),
    ("Model slip type", "Model slip type", "Model slip type", "choice", "Nominal slip"),
    ("Brake type", "Brake type", "Brake type", "choice", "None"),
    ("Rolling Resistance", "Rolling Resistance", "滚动阻力转矩", "choice", "None"),
    ("Vertical Motion", "Vertical Motion", "Vertical motion model", "choice", "None"),
    ("Longitudinal stiffness, Ckappa", "Longitudinal stiffness, Ckappa", "Longitudinal stiffness", "value", "1e7"),
    ("Lateral stiffness per slip angle, Calpha", "Lateral stiffness per slip angle, Calpha", "Lateral stiffness", "value", "4.5e4"),
    ("Camber stiffness, Cgamma", "Camber stiffness, Cgamma", "Camber stiffness", "value", "1e3"),
    ("Maximum friction scaling coefficient, mu0", "Maximum friction scaling coefficient, mu0", "Maximum friction scaling coefficient", "value", "0.8"),
    ("Friction reduction factor, As", "Friction reduction factor, As", "Friction reduction factor", "value", "0.01"),
    ("Longitudinal relaxation length, Lrelx", "Longitudinal relaxation length, Lrelx", "Longitudinal relaxation length", "value", "0.05"),
    ("Lateral relaxation length, Lrely", "Lateral relaxation length, Lrely", "Lateral relaxation length", "value", "0.15"),
    ("Longitudinal squared slip correction factor, gx1", "Longitudinal squared slip correction factor, gx1", "Longitudinal squared slip correction factor", "value", "1.14"),
    ("Longitudinal squared slip friction correction factor, gx2", "Longitudinal squared slip friction correction factor, gx2", "纵向平方滑移摩擦修正因子", "value", "-0.75"),
    ("Longitudinal linear slip correction factor, gx3", "Longitudinal linear slip correction factor, gx3", "纵向线性滑移修正因子", "value", "1.63"),
    ("Longitudinal linear slip friction correction factor, gx4", "Longitudinal linear slip friction correction factor, gx4", "纵向线性滑移摩擦修正因子", "value", "-0.75"),
    ("Longitudinal offset correction factor, gx5", "Longitudinal offset correction factor, gx5", "纵向偏移修正因子", "value", "1.5"),
    ("Lateral maximum friction correction factor, gy1", "Lateral maximum friction correction factor, gy1", "横向最大摩擦修正因子", "value", "-1.6"),
    ("Lateral offset correction factor, gy2", "Lateral offset correction factor, gy2", "横向偏移修正因子", "value", "1.5"),
    ("Velocity independent force coefficient, aMy", "Velocity independent force coefficient, aMy", "速度无关的力系数", "value", "84e-4"),
    ("Linear velocity force component, bMy", "Linear velocity force component, bMy", "线性速度力分量", "value", "6.2e-4"),
    ("Quadratic velocity force component, cMy", "Quadratic velocity force component, cMy", "二次速度力分量", "value", "1.6e-4"),
    ("Tire pressure exponent, alphaMy", "Tire pressure exponent, alphaMy", "轮胎压力指数", "value", "-0.003"),
    ("Normal force exponent, betaMy", "Normal force exponent, betaMy", "法向力指数", "value", "0.97"),
    ("Parasitic losses force, Fpl", "Parasitic losses force, Fpl", "寄生力损失", "value", "10"),
    ("Rolling resistance constant, Cr", "Rolling resistance constant, Cr", "滚动阻力常数", "value", "1e-3"),
    ("Thermal correction factor, Kt", "Thermal correction factor, Kt", "热修正因子", "value", "0.008"),
    ("Measured temperature, Tmeas", "Measured temperature, Tmeas", "测试期间温度", "value", "298.15"),
    ("Ambient temperature, Tamb", "Ambient temperature, Tamb", "应用环境中的温度", "value", "298.15"),
    ("Input ambient temperature", "Input ambient temperature", "输入环境温度的选项", "toggle", "off"),
    ("Rolling resistance torque coefficient, QSY1", "Rolling resistance torque coefficient, QSY1", "扭矩系数", "value", "0.007"),
    ("Longitudinal force rolling resistance coefficient, QSY2", "Longitudinal force rolling resistance coefficient, QSY2", "力阻力系数", "value", "0"),
    ("Linear rotational speed rolling resistance coefficient, QSY3", "Linear rotational speed rolling resistance coefficient, QSY3", "线性速度系数", "value", "0.0015"),
    ("Quartic rotational speed rolling resistance coefficient, QSY4", "Quartic rotational speed rolling resistance coefficient, QSY4", "四次方速度系数", "value", "8.5e-05"),
    ("Camber squared rolling resistance torque, QSY5", "Camber squared rolling resistance torque, QSY5", "外倾阻力矩", "value", "0"),
    ("Load based camber squared rolling resistance torque, QSY6", "Load based camber squared rolling resistance torque, QSY6", "载荷阻力矩", "value", "0"),
    ("Normal load rolling resistance coefficient, QSY8", "Normal load rolling resistance coefficient, QSY8", "法向阻力系数", "value", "0.9"),
    ("Pressure load rolling resistance coefficient, QSY8", "Pressure load rolling resistance coefficient, QSY8", "压力阻力系数", "value", "-0.4"),
    ("Rolling resistance scaling factor, lam_My", "Rolling resistance scaling factor, lam_My", "缩放因子", "value", "1"),
    ("Spin axis velocity breakpoints, VxMy", "Spin axis velocity breakpoints, VxMy", "自旋轴速度断点", "value", "-20:1:20"),
    ("Normal force breakpoints, FzMy", "Normal force breakpoints, FzMy", "法向力断点", "value", "0:200:1e4"),
    ("Rolling resistance torque map, MyMap", "Rolling resistance torque map, MyMap", "滚动阻力矩映射 array", "value", None),
    ("Tire nominal section width, WIDTH", "Tire nominal section width, WIDTH", "轮胎名义断面宽度 scalar", "value", None),
    ("Linear yaw rate resistance, bMz", "Linear yaw rate resistance, bMz", "线性横摆角速度阻力", "value", "0"),
    ("Static friction coefficient, mu_static", "Static friction coefficient, mu_static", "静摩擦系数", "value", "0.3"),
    ("Kinetic friction coefficient, mu_kinetic", "Kinetic friction coefficient, mu_kinetic", "动摩擦", "value", "0.2"),
    ("Disc brake actuator bore, disc_abore", "Disc brake actuator bore, disc_abore", "缸径距离", "value", "0.05"),
    ("Brake pad mean radius, Rm", "Brake pad mean radius, Rm", "半径", "value", "0.177"),
    ("Number of brake pads, num_pads", "Number of brake pads, num_pads", "制动片数量", "value", "2"),
    ("Drum brake actuator bore, drum_abore", "Drum brake actuator bore, drum_abore", "缸径距离", "value", "0.0508"),
    ("Shoe pin to drum center distance, drum_a", "Shoe pin to drum center distance, drum_a", "制动蹄销到制动鼓中心的距离", "value", "0.123"),
    ("Shoe pin center to force application point distance, drum_c", "Shoe pin center to force application point distance, drum_c", "制动蹄销中心到力作用点的距离", "value", "0.212"),
    ("Drum internal radius, drum_r", "Drum internal radius, drum_r", "制动鼓内半径", "value", "0.15"),
    ("Shoe pin to pad start angle, drum_theta1", "Shoe pin to pad start angle, drum_theta1", "制动蹄销到制动片起始角度", "value", "0"),
    ("Shoe pin to pad end angle, drum_theta2", "Shoe pin to pad end angle, drum_theta2", "制动蹄销到制动片终止角度", "value", "126"),
    ("Brake actuator pressure breakpoints, brake_p_bpt", "Brake actuator pressure breakpoints, brake_p_bpt", "制动器执行器压力断点 vector", "value", None),
    ("Wheel speed breakpoints, brake_n_bpt", "Wheel speed breakpoints, brake_n_bpt", "车轮速度断点 vector", "value", None),
    ("Brake torque map, f_brake_t", "Brake torque map, f_brake_t", "制动扭矩查找表 array", "value", None),
    ("Rotational damping, br", "Rotational damping, br", "旋转阻尼", "value", None),
    ("Tire rotational inertia (rolling axis), IYY", "Tire rotational inertia (rolling axis), IYY", "轮胎转动惯量", "value", None),
    ("Initial wheel rotational velocity, omegao", "Initial wheel rotational velocity, omegao", "初始车轮旋转速度", "value", None),
    ("Tire unloaded radius, UNLOADED_RADIUS", "Tire unloaded radius, UNLOADED_RADIUS", "轮胎无载半径", "value", "0.309384029954441"),
    ("Tire mass, MASS", "Tire mass, MASS", "轮胎质量", "value", "9.46491996974568"),
    ("Initial tire displacement, zo", "Initial tire displacement, zo", "轮胎初始位移", "value", "0"),
    ("Initial wheel vertical velocity (wheel fixed frame), zdoto", "Initial wheel vertical velocity (wheel fixed frame), zdoto", "车轮初始垂向速度", "value", "0"),
    ("Gravitational acceleration, GRAVITY", "Gravitational acceleration, GRAVITY", "重力加速度", "value", "-9.81"),
    ("Vertical deflection breakpoints, zFz", "Vertical deflection breakpoints, zFz", "垂向变形断点", "value", "[0.01.1]"),
    ("Pressure breakpoints, pFz", "Pressure breakpoints, pFz", "压力断点", "value", "[10000 1000000]"),
    ("Force due to deflection, Fzz", "Force due to deflection, Fzz", "由变形产生的力", "value", "[0 1e3 1e4; 0 1e4 1e5]"),
    ("Vertical velocity breakpoints, zdotFz", "Vertical velocity breakpoints, zdotFz", "垂向速度断点", "value", "[-20 0 20]"),
    ("Force due to velocity, Fzzdot", "Force due to velocity, Fzzdot", "由速度产生的力", "value", "[500 0 -500;250 0 -250]"),
    ("Maximum normal force, FZMAX", "Maximum normal force, FZMAX", "最大法向力", "value", "10000"),
    ("Minimum normal force, FZMIN", "Minimum normal force, FZMIN", "最小法向力", "value", "0"),
    ("Maximum pressure, PRESMAX", "Maximum pressure, PRESMAX", "最大压力", "value", "1003118"),
    ("Minimum pressure, PRESMIN", "Minimum pressure, PRESMIN", "最小压力", "value", "9982"),
    ("Max allowable slip ratio (absolute), KPUMAX", "Max allowable slip ratio (absolute), KPUMAX", "最大允许滑移率", "value", "0.999"),
    ("Minimum allowable slip ratio (absolute), KPUMIN", "Minimum allowable slip ratio (absolute), KPUMIN", "最小允许滑移率", "value", "-0.999"),
    ("Max allowable slip angle (absolute), ALPMAX", "Max allowable slip angle (absolute), ALPMAX", "最大允许侧偏角", "value", "1.5708"),
    ("Minimum allowable slip angle (absolute), ALPMIN", "Minimum allowable slip angle (absolute), ALPMIN", "最小允许侧偏角", "value", "-1.5708"),
    ("Maximum allowable camber angle, CAMMAX", "Maximum allowable camber angle, CAMMAX", "最大允许外倾角", "value", "0.173"),
    ("Minimum allowable camber angle, CAMMIN", "Minimum allowable camber angle, CAMMIN", "最小允许外倾角", "value", "-0.173"),
    ("Minimum ambient temperature, TMIN", "Minimum ambient temperature, TMIN", "最低环境温度", "value", "0"),
    ("Maximum ambient temperature, TMAX", "Maximum ambient temperature, TMAX", "最高环境温度", "value", "400"),
    ("Install Extended Tire Features", "Install Extended Tire Features", "用于安装 Extended Tire Features for Vehicle Dynamics Blockset™ 支持包的选项 button", "action", None),
    ("Plot steady state force, moment response", "Plot steady state force, moment response", "用于绘制稳态力和力矩轮胎响应的选项 button", "action", None),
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
    # Tire type：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire type")
    if _v in (None, ''):
        parts.append("选择类型 = User defined")
    else:
        parts.append("选择类型 = " + _one(_v))
    # Model slip type：选择量，按文档取值分支
    _v = _get(values, "Model slip type")
    if _v is None:
        parts.append("Model slip type = Nominal slip")
    elif _same(_v, "Nominal slip"):
        parts.append("Model slip type = Nominal slip")
    elif _same(_v, "Extended slip"):
        parts.append("Model slip type = Extended slip")
    else:
        parts.append("Model slip type = " + _one(_v))
    # Brake type：选择量，按文档取值分支
    _v = _get(values, "Brake type")
    if _v is None:
        parts.append("Brake type = None")
    elif _same(_v, "None"):
        parts.append("Brake type = None")
    elif _same(_v, "Disc"):
        parts.append("Brake type = Disc")
    elif _same(_v, "Drum"):
        parts.append("Brake type = Drum")
    elif _same(_v, "Mapped"):
        parts.append("Brake type = Mapped")
    else:
        parts.append("Brake type = " + _one(_v))
    # Rolling Resistance：选择量，按文档取值分支
    _v = _get(values, "Rolling Resistance")
    if _v is None:
        parts.append("滚动阻力转矩 = None")
    elif _same(_v, "None"):
        parts.append("滚动阻力转矩 = None")
    elif _same(_v, "Pressure and velocity"):
        parts.append("滚动阻力转矩 = Pressure and velocity")
    elif _same(_v, "ISO 28580"):
        parts.append("滚动阻力转矩 = ISO 28580")
    elif _same(_v, "Magic Formula"):
        parts.append("滚动阻力转矩 = Magic Formula")
    elif _same(_v, "Mapped torque"):
        parts.append("滚动阻力转矩 = Mapped torque")
    else:
        parts.append("滚动阻力转矩 = " + _one(_v))
    # Vertical Motion：选择量，按文档取值分支
    _v = _get(values, "Vertical Motion")
    if _v is None:
        parts.append("Vertical motion model = None")
    elif _same(_v, "None"):
        parts.append("Vertical motion model = None")
    elif _same(_v, "Mapped stiffness and damping"):
        parts.append("Vertical motion model = Mapped stiffness and damping")
    elif _same(_v, "External deflection"):
        parts.append("Vertical motion model = External deflection")
    else:
        parts.append("Vertical motion model = " + _one(_v))
    # Longitudinal stiffness, Ckappa：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal stiffness, Ckappa")
    if _v in (None, ''):
        parts.append("Longitudinal stiffness = 1e7")
    else:
        parts.append("Longitudinal stiffness = " + _one(_v))
    # Lateral stiffness per slip angle, Calpha：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral stiffness per slip angle, Calpha")
    if _v in (None, ''):
        parts.append("Lateral stiffness = 4.5e4")
    else:
        parts.append("Lateral stiffness = " + _one(_v))
    # Camber stiffness, Cgamma：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber stiffness, Cgamma")
    if _v in (None, ''):
        parts.append("Camber stiffness = 1e3")
    else:
        parts.append("Camber stiffness = " + _one(_v))
    # Maximum friction scaling coefficient, mu0：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum friction scaling coefficient, mu0")
    if _v in (None, ''):
        parts.append("Maximum friction scaling coefficient = 0.8")
    else:
        parts.append("Maximum friction scaling coefficient = " + _one(_v))
    # Friction reduction factor, As：要填值或数据，取实例值或占位符
    _v = _get(values, "Friction reduction factor, As")
    if _v in (None, ''):
        parts.append("Friction reduction factor = 0.01")
    else:
        parts.append("Friction reduction factor = " + _one(_v))
    # Longitudinal relaxation length, Lrelx：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal relaxation length, Lrelx")
    if _v in (None, ''):
        parts.append("Longitudinal relaxation length = 0.05")
    else:
        parts.append("Longitudinal relaxation length = " + _one(_v))
    # Lateral relaxation length, Lrely：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral relaxation length, Lrely")
    if _v in (None, ''):
        parts.append("Lateral relaxation length = 0.15")
    else:
        parts.append("Lateral relaxation length = " + _one(_v))
    # Longitudinal squared slip correction factor, gx1：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal squared slip correction factor, gx1")
    if _v in (None, ''):
        parts.append("Longitudinal squared slip correction factor = 1.14")
    else:
        parts.append("Longitudinal squared slip correction factor = " + _one(_v))
    # Longitudinal squared slip friction correction factor, gx2：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal squared slip friction correction factor, gx2")
    if _v in (None, ''):
        parts.append("纵向平方滑移摩擦修正因子 = -0.75")
    else:
        parts.append("纵向平方滑移摩擦修正因子 = " + _one(_v))
    # Longitudinal linear slip correction factor, gx3：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal linear slip correction factor, gx3")
    if _v in (None, ''):
        parts.append("纵向线性滑移修正因子 = 1.63")
    else:
        parts.append("纵向线性滑移修正因子 = " + _one(_v))
    # Longitudinal linear slip friction correction factor, gx4：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal linear slip friction correction factor, gx4")
    if _v in (None, ''):
        parts.append("纵向线性滑移摩擦修正因子 = -0.75")
    else:
        parts.append("纵向线性滑移摩擦修正因子 = " + _one(_v))
    # Longitudinal offset correction factor, gx5：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal offset correction factor, gx5")
    if _v in (None, ''):
        parts.append("纵向偏移修正因子 = 1.5")
    else:
        parts.append("纵向偏移修正因子 = " + _one(_v))
    # Lateral maximum friction correction factor, gy1：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral maximum friction correction factor, gy1")
    if _v in (None, ''):
        parts.append("横向最大摩擦修正因子 = -1.6")
    else:
        parts.append("横向最大摩擦修正因子 = " + _one(_v))
    # Lateral offset correction factor, gy2：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral offset correction factor, gy2")
    if _v in (None, ''):
        parts.append("横向偏移修正因子 = 1.5")
    else:
        parts.append("横向偏移修正因子 = " + _one(_v))
    # Velocity independent force coefficient, aMy：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity independent force coefficient, aMy")
    if _v in (None, ''):
        parts.append("速度无关的力系数 = 84e-4")
    else:
        parts.append("速度无关的力系数 = " + _one(_v))
    # Linear velocity force component, bMy：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear velocity force component, bMy")
    if _v in (None, ''):
        parts.append("线性速度力分量 = 6.2e-4")
    else:
        parts.append("线性速度力分量 = " + _one(_v))
    # Quadratic velocity force component, cMy：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic velocity force component, cMy")
    if _v in (None, ''):
        parts.append("二次速度力分量 = 1.6e-4")
    else:
        parts.append("二次速度力分量 = " + _one(_v))
    # Tire pressure exponent, alphaMy：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire pressure exponent, alphaMy")
    if _v in (None, ''):
        parts.append("轮胎压力指数 = -0.003")
    else:
        parts.append("轮胎压力指数 = " + _one(_v))
    # Normal force exponent, betaMy：要填值或数据，取实例值或占位符
    _v = _get(values, "Normal force exponent, betaMy")
    if _v in (None, ''):
        parts.append("法向力指数 = 0.97")
    else:
        parts.append("法向力指数 = " + _one(_v))
    # Parasitic losses force, Fpl：要填值或数据，取实例值或占位符
    _v = _get(values, "Parasitic losses force, Fpl")
    if _v in (None, ''):
        parts.append("寄生力损失 = 10")
    else:
        parts.append("寄生力损失 = " + _one(_v))
    # Rolling resistance constant, Cr：要填值或数据，取实例值或占位符
    _v = _get(values, "Rolling resistance constant, Cr")
    if _v in (None, ''):
        parts.append("滚动阻力常数 = 1e-3")
    else:
        parts.append("滚动阻力常数 = " + _one(_v))
    # Thermal correction factor, Kt：要填值或数据，取实例值或占位符
    _v = _get(values, "Thermal correction factor, Kt")
    if _v in (None, ''):
        parts.append("热修正因子 = 0.008")
    else:
        parts.append("热修正因子 = " + _one(_v))
    # Measured temperature, Tmeas：要填值或数据，取实例值或占位符
    _v = _get(values, "Measured temperature, Tmeas")
    if _v in (None, ''):
        parts.append("测试期间温度 = 298.15")
    else:
        parts.append("测试期间温度 = " + _one(_v))
    # Ambient temperature, Tamb：要填值或数据，取实例值或占位符
    _v = _get(values, "Ambient temperature, Tamb")
    if _v in (None, ''):
        parts.append("应用环境中的温度 = 298.15")
    else:
        parts.append("应用环境中的温度 = " + _one(_v))
    # Input ambient temperature：开关量，if/else 分支
    _v = _get(values, "Input ambient temperature")
    if _v is None:
        parts.append("输入环境温度的选项 = 关")
    elif _on(_v):
        parts.append("输入环境温度的选项 = 开")
    else:
        parts.append("输入环境温度的选项 = 关")
    # Rolling resistance torque coefficient, QSY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Rolling resistance torque coefficient, QSY1")
    if _v in (None, ''):
        parts.append("扭矩系数 = 0.007")
    else:
        parts.append("扭矩系数 = " + _one(_v))
    # Longitudinal force rolling resistance coefficient, QSY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal force rolling resistance coefficient, QSY2")
    if _v in (None, ''):
        parts.append("力阻力系数 = 0")
    else:
        parts.append("力阻力系数 = " + _one(_v))
    # Linear rotational speed rolling resistance coefficient, QSY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear rotational speed rolling resistance coefficient, QSY3")
    if _v in (None, ''):
        parts.append("线性速度系数 = 0.0015")
    else:
        parts.append("线性速度系数 = " + _one(_v))
    # Quartic rotational speed rolling resistance coefficient, QSY4：要填值或数据，取实例值或占位符
    _v = _get(values, "Quartic rotational speed rolling resistance coefficient, QSY4")
    if _v in (None, ''):
        parts.append("四次方速度系数 = 8.5e-05")
    else:
        parts.append("四次方速度系数 = " + _one(_v))
    # Camber squared rolling resistance torque, QSY5：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber squared rolling resistance torque, QSY5")
    if _v in (None, ''):
        parts.append("外倾阻力矩 = 0")
    else:
        parts.append("外倾阻力矩 = " + _one(_v))
    # Load based camber squared rolling resistance torque, QSY6：要填值或数据，取实例值或占位符
    _v = _get(values, "Load based camber squared rolling resistance torque, QSY6")
    if _v in (None, ''):
        parts.append("载荷阻力矩 = 0")
    else:
        parts.append("载荷阻力矩 = " + _one(_v))
    # Normal load rolling resistance coefficient, QSY8：要填值或数据，取实例值或占位符
    _v = _get(values, "Normal load rolling resistance coefficient, QSY8")
    if _v in (None, ''):
        parts.append("法向阻力系数 = 0.9")
    else:
        parts.append("法向阻力系数 = " + _one(_v))
    # Pressure load rolling resistance coefficient, QSY8：要填值或数据，取实例值或占位符
    _v = _get(values, "Pressure load rolling resistance coefficient, QSY8")
    if _v in (None, ''):
        parts.append("压力阻力系数 = -0.4")
    else:
        parts.append("压力阻力系数 = " + _one(_v))
    # Rolling resistance scaling factor, lam_My：要填值或数据，取实例值或占位符
    _v = _get(values, "Rolling resistance scaling factor, lam_My")
    if _v in (None, ''):
        parts.append("缩放因子 = 1")
    else:
        parts.append("缩放因子 = " + _one(_v))
    # Spin axis velocity breakpoints, VxMy：要填值或数据，取实例值或占位符
    _v = _get(values, "Spin axis velocity breakpoints, VxMy")
    if _v in (None, ''):
        parts.append("自旋轴速度断点 = -20:1:20")
    else:
        parts.append("自旋轴速度断点 = " + _one(_v))
    # Normal force breakpoints, FzMy：要填值或数据，取实例值或占位符
    _v = _get(values, "Normal force breakpoints, FzMy")
    if _v in (None, ''):
        parts.append("法向力断点 = 0:200:1e4")
    else:
        parts.append("法向力断点 = " + _one(_v))
    # Rolling resistance torque map, MyMap：要填值或数据，取实例值或占位符
    _v = _get(values, "Rolling resistance torque map, MyMap")
    if _v not in (None, ''):
        parts.append("滚动阻力矩映射 array = " + _one(_v))
    # Tire nominal section width, WIDTH：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire nominal section width, WIDTH")
    if _v not in (None, ''):
        parts.append("轮胎名义断面宽度 scalar = " + _one(_v))
    # Linear yaw rate resistance, bMz：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear yaw rate resistance, bMz")
    if _v in (None, ''):
        parts.append("线性横摆角速度阻力 = 0")
    else:
        parts.append("线性横摆角速度阻力 = " + _one(_v))
    # Static friction coefficient, mu_static：要填值或数据，取实例值或占位符
    _v = _get(values, "Static friction coefficient, mu_static")
    if _v in (None, ''):
        parts.append("静摩擦系数 = 0.3")
    else:
        parts.append("静摩擦系数 = " + _one(_v))
    # Kinetic friction coefficient, mu_kinetic：要填值或数据，取实例值或占位符
    _v = _get(values, "Kinetic friction coefficient, mu_kinetic")
    if _v in (None, ''):
        parts.append("动摩擦 = 0.2")
    else:
        parts.append("动摩擦 = " + _one(_v))
    # Disc brake actuator bore, disc_abore：要填值或数据，取实例值或占位符
    _v = _get(values, "Disc brake actuator bore, disc_abore")
    if _v in (None, ''):
        parts.append("缸径距离 = 0.05")
    else:
        parts.append("缸径距离 = " + _one(_v))
    # Brake pad mean radius, Rm：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake pad mean radius, Rm")
    if _v in (None, ''):
        parts.append("半径 = 0.177")
    else:
        parts.append("半径 = " + _one(_v))
    # Number of brake pads, num_pads：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of brake pads, num_pads")
    if _v in (None, ''):
        parts.append("制动片数量 = 2")
    else:
        parts.append("制动片数量 = " + _one(_v))
    # Drum brake actuator bore, drum_abore：要填值或数据，取实例值或占位符
    _v = _get(values, "Drum brake actuator bore, drum_abore")
    if _v in (None, ''):
        parts.append("缸径距离 = 0.0508")
    else:
        parts.append("缸径距离 = " + _one(_v))
    # Shoe pin to drum center distance, drum_a：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin to drum center distance, drum_a")
    if _v in (None, ''):
        parts.append("制动蹄销到制动鼓中心的距离 = 0.123")
    else:
        parts.append("制动蹄销到制动鼓中心的距离 = " + _one(_v))
    # Shoe pin center to force application point distance, drum_c：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin center to force application point distance, drum_c")
    if _v in (None, ''):
        parts.append("制动蹄销中心到力作用点的距离 = 0.212")
    else:
        parts.append("制动蹄销中心到力作用点的距离 = " + _one(_v))
    # Drum internal radius, drum_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Drum internal radius, drum_r")
    if _v in (None, ''):
        parts.append("制动鼓内半径 = 0.15")
    else:
        parts.append("制动鼓内半径 = " + _one(_v))
    # Shoe pin to pad start angle, drum_theta1：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin to pad start angle, drum_theta1")
    if _v in (None, ''):
        parts.append("制动蹄销到制动片起始角度 = 0")
    else:
        parts.append("制动蹄销到制动片起始角度 = " + _one(_v))
    # Shoe pin to pad end angle, drum_theta2：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin to pad end angle, drum_theta2")
    if _v in (None, ''):
        parts.append("制动蹄销到制动片终止角度 = 126")
    else:
        parts.append("制动蹄销到制动片终止角度 = " + _one(_v))
    # Brake actuator pressure breakpoints, brake_p_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake actuator pressure breakpoints, brake_p_bpt")
    if _v not in (None, ''):
        parts.append("制动器执行器压力断点 vector = " + _one(_v))
    # Wheel speed breakpoints, brake_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel speed breakpoints, brake_n_bpt")
    if _v not in (None, ''):
        parts.append("车轮速度断点 vector = " + _one(_v))
    # Brake torque map, f_brake_t：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake torque map, f_brake_t")
    if _v not in (None, ''):
        parts.append("制动扭矩查找表 array = " + _one(_v))
    # Rotational damping, br：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotational damping, br")
    if _v not in (None, ''):
        parts.append("旋转阻尼 = " + _one(_v))
    # Tire rotational inertia (rolling axis), IYY：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire rotational inertia (rolling axis), IYY")
    if _v not in (None, ''):
        parts.append("轮胎转动惯量 = " + _one(_v))
    # Initial wheel rotational velocity, omegao：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial wheel rotational velocity, omegao")
    if _v not in (None, ''):
        parts.append("初始车轮旋转速度 = " + _one(_v))
    # Tire unloaded radius, UNLOADED_RADIUS：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire unloaded radius, UNLOADED_RADIUS")
    if _v in (None, ''):
        parts.append("轮胎无载半径 = 0.309384029954441")
    else:
        parts.append("轮胎无载半径 = " + _one(_v))
    # Tire mass, MASS：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire mass, MASS")
    if _v in (None, ''):
        parts.append("轮胎质量 = 9.46491996974568")
    else:
        parts.append("轮胎质量 = " + _one(_v))
    # Initial tire displacement, zo：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial tire displacement, zo")
    if _v in (None, ''):
        parts.append("轮胎初始位移 = 0")
    else:
        parts.append("轮胎初始位移 = " + _one(_v))
    # Initial wheel vertical velocity (wheel fixed frame), zdoto：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial wheel vertical velocity (wheel fixed frame), zdoto")
    if _v in (None, ''):
        parts.append("车轮初始垂向速度 = 0")
    else:
        parts.append("车轮初始垂向速度 = " + _one(_v))
    # Gravitational acceleration, GRAVITY：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravitational acceleration, GRAVITY")
    if _v in (None, ''):
        parts.append("重力加速度 = -9.81")
    else:
        parts.append("重力加速度 = " + _one(_v))
    # Vertical deflection breakpoints, zFz：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical deflection breakpoints, zFz")
    if _v in (None, ''):
        parts.append("垂向变形断点 = [0.01.1]")
    else:
        parts.append("垂向变形断点 = " + _one(_v))
    # Pressure breakpoints, pFz：要填值或数据，取实例值或占位符
    _v = _get(values, "Pressure breakpoints, pFz")
    if _v in (None, ''):
        parts.append("压力断点 = [10000 1000000]")
    else:
        parts.append("压力断点 = " + _one(_v))
    # Force due to deflection, Fzz：要填值或数据，取实例值或占位符
    _v = _get(values, "Force due to deflection, Fzz")
    if _v in (None, ''):
        parts.append("由变形产生的力 = [0 1e3 1e4; 0 1e4 1e5]")
    else:
        parts.append("由变形产生的力 = " + _one(_v))
    # Vertical velocity breakpoints, zdotFz：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical velocity breakpoints, zdotFz")
    if _v in (None, ''):
        parts.append("垂向速度断点 = [-20 0 20]")
    else:
        parts.append("垂向速度断点 = " + _one(_v))
    # Force due to velocity, Fzzdot：要填值或数据，取实例值或占位符
    _v = _get(values, "Force due to velocity, Fzzdot")
    if _v in (None, ''):
        parts.append("由速度产生的力 = [500 0 -500;250 0 -250]")
    else:
        parts.append("由速度产生的力 = " + _one(_v))
    # Maximum normal force, FZMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum normal force, FZMAX")
    if _v in (None, ''):
        parts.append("最大法向力 = 10000")
    else:
        parts.append("最大法向力 = " + _one(_v))
    # Minimum normal force, FZMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum normal force, FZMIN")
    if _v in (None, ''):
        parts.append("最小法向力 = 0")
    else:
        parts.append("最小法向力 = " + _one(_v))
    # Maximum pressure, PRESMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum pressure, PRESMAX")
    if _v in (None, ''):
        parts.append("最大压力 = 1003118")
    else:
        parts.append("最大压力 = " + _one(_v))
    # Minimum pressure, PRESMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum pressure, PRESMIN")
    if _v in (None, ''):
        parts.append("最小压力 = 9982")
    else:
        parts.append("最小压力 = " + _one(_v))
    # Max allowable slip ratio (absolute), KPUMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Max allowable slip ratio (absolute), KPUMAX")
    if _v in (None, ''):
        parts.append("最大允许滑移率 = 0.999")
    else:
        parts.append("最大允许滑移率 = " + _one(_v))
    # Minimum allowable slip ratio (absolute), KPUMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum allowable slip ratio (absolute), KPUMIN")
    if _v in (None, ''):
        parts.append("最小允许滑移率 = -0.999")
    else:
        parts.append("最小允许滑移率 = " + _one(_v))
    # Max allowable slip angle (absolute), ALPMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Max allowable slip angle (absolute), ALPMAX")
    if _v in (None, ''):
        parts.append("最大允许侧偏角 = 1.5708")
    else:
        parts.append("最大允许侧偏角 = " + _one(_v))
    # Minimum allowable slip angle (absolute), ALPMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum allowable slip angle (absolute), ALPMIN")
    if _v in (None, ''):
        parts.append("最小允许侧偏角 = -1.5708")
    else:
        parts.append("最小允许侧偏角 = " + _one(_v))
    # Maximum allowable camber angle, CAMMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum allowable camber angle, CAMMAX")
    if _v in (None, ''):
        parts.append("最大允许外倾角 = 0.173")
    else:
        parts.append("最大允许外倾角 = " + _one(_v))
    # Minimum allowable camber angle, CAMMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum allowable camber angle, CAMMIN")
    if _v in (None, ''):
        parts.append("最小允许外倾角 = -0.173")
    else:
        parts.append("最小允许外倾角 = " + _one(_v))
    # Minimum ambient temperature, TMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum ambient temperature, TMIN")
    if _v in (None, ''):
        parts.append("最低环境温度 = 0")
    else:
        parts.append("最低环境温度 = " + _one(_v))
    # Maximum ambient temperature, TMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum ambient temperature, TMAX")
    if _v in (None, ''):
        parts.append("最高环境温度 = 400")
    else:
        parts.append("最高环境温度 = " + _one(_v))
    # Install Extended Tire Features：按钮型，只有帮助说明
    parts.append("用于安装 Extended Tire Features for Vehicle Dynamics Blockset™ 支持包的选项")
    # Plot steady state force, moment response：按钮型，只有帮助说明
    parts.append("用于绘制稳态力和力矩轮胎响应的选项")

