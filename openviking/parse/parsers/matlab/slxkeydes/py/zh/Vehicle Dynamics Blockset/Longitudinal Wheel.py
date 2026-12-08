# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Wheels and Tires/Longitudinal_Wheel_Disc_Brake.md
"""块描述：Longitudinal Wheel（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Longitudinal Wheel"
TITLE = "Longitudinal Wheel - Disc Brake"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Wheels and Tires/Longitudinal_Wheel_Disc_Brake.md",
    "Vehicle Dynamics Blockset/Wheels and Tires/Longitudinal_Wheel_Drum_Brake.md",
    "Vehicle Dynamics Blockset/Wheels and Tires/Longitudinal_Wheel_Mapped_Brake.md",
    "Vehicle Dynamics Blockset/Wheels and Tires/Longitudinal_Wheel_No_Brake.md",
    "Powertrain Blockset/Drivetrain/Wheels/Longitudinal_Wheel_Disc_Brake.md",
    "Powertrain Blockset/Drivetrain/Wheels/Longitudinal_Wheel_Drum_Brake.md",
    "Powertrain Blockset/Drivetrain/Wheels/Longitudinal_Wheel_Mapped_Brake.md",
    "Powertrain Blockset/Drivetrain/Wheels/Longitudinal_Wheel_No_Brake.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "带盘式、鼓式或映射制动器的纵向车轮"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Longitudinal Wheel 模块实现理想车轮的纵向行为。您可以指定纵向力和滚动阻力计算方法以及制动器类型。在传动系统和车辆纵向仿真中，当需要低频轮胎-道路力和制动力来确定车辆加速、制动和车轮滚动阻力时，可使用该模块。例如，您可以使用该模块确定指定驾驶循环或制动事件所需的转矩和功率。该模块不适用于需要组合侧向滑移的应用。 Longitudinal Wheel 模块有四种类型。每种模块实现不同的制动器类型。 该模块将纵向力建模为相对于路面的车轮滑移的函数。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("BrkPrs", "input", "制动压力 scalar"),
    ("AxlTrq", "input", "车轴扭矩 scalar"),
    ("Vx", "input", "速度 scalar"),
    ("Fz", "input", "法向力 scalar"),
    ("Gnd", "input", "地面位移 scalar"),
    ("lam_mux", "input", "摩擦缩放因子 scalar"),
    ("TirePrs", "input", "轮胎压力 scalar"),
    ("Tamb", "input", "环境温度 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("Fx", "output", "车轴纵向力 scalar"),
    ("Omega", "output", "车轮角速度 scalar"),
    ("z", "output", "车轮垂向变形 scalar"),
    ("zdot", "output", "车轮垂向速度 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Longitudinal Force", "Longitudinal Force", "选择类型 Magic", "choice", "Formula constant value"),
    ("Rolling Resistance", "Rolling Resistance", "滚动阻力转矩", "choice", "None"),
    ("Brake Type", "Brake Type", "选择类型", "choice", "None"),
    ("Vertical Motion", "Vertical Motion", "选择类型", "choice", "None"),
    ("Longitudinal scaling factor, lam_x", "Longitudinal scaling factor, lam_x", "摩擦缩放因子 1", "value", None),
    ("Input friction scale factor", "Input friction scale factor", "选择", "toggle", "off"),
    ("Axle viscous damping coefficient, br", "Axle viscous damping coefficient, br", "阻尼", "value", "0.001"),
    ("Wheel inertia, Iyy", "Wheel inertia, Iyy", "惯性", "value", "0.8"),
    ("Wheel initial angular velocity, omegao", "Wheel initial angular velocity, omegao", "Wheel speed", "value", "0"),
    ("Relaxation length, Lrel", "Relaxation length, Lrel", "Relaxation length", "value", "0.5"),
    ("Loaded radius, Re", "Loaded radius, Re", "Loaded radius", "value", "0.3"),
    ("Unloaded radius, UNLOADED_RADIUS", "Unloaded radius, UNLOADED_RADIUS", "Unloaded radius", "value", "0.4"),
    ("Nominal longitudinal speed, LONGVL", "Nominal longitudinal speed, LONGVL", "速度", "value", "16"),
    ("Nominal camber angle, gamma", "Nominal camber angle, gamma", "Camber", "value", "0"),
    ("Nominal pressure, NOMPRES", "Nominal pressure, NOMPRES", "压力", "value", "220000"),
    ("Pressure, press", "Pressure, press", "压力", "value", "220000"),
    ("Pure longitudinal peak factor, Dx", "Pure longitudinal peak factor, Dx", "Factor", "value", "1"),
    ("Pure longitudinal shape factor, Cx", "Pure longitudinal shape factor, Cx", "Factor", "value", "1.65"),
    ("Pure longitudinal stiffness factor, Bx", "Pure longitudinal stiffness factor, Bx", "Factor", "value", "10"),
    ("Pure longitudinal curvature factor, Ex", "Pure longitudinal curvature factor, Ex", "Factor", "value", "0.01"),
    ("Cfx shape factor, PCX1", "Cfx shape factor, PCX1", "Factor", "value", "1.6"),
    ("Longitudinal friction at nominal normal load, PDX1", "Longitudinal friction at nominal normal load, PDX1", "Factor", "value", "1"),
    ("Frictional variation with load, PDX2", "Frictional variation with load, PDX2", "Factor", "value", "-0.08"),
    ("Frictional variation with camber, PDX3", "Frictional variation with camber, PDX3", "Factor", "value", "0"),
    ("Longitudinal curvature at nominal normal load, PEX1", "Longitudinal curvature at nominal normal load, PEX1", "Factor", "value", "0.112"),
    ("Variation of curvature factor with load, PEX2", "Variation of curvature factor with load, PEX2", "Factor", "value", "0.313"),
    ("Variation of curvature factor with square of load, PEX3", "Variation of curvature factor with square of load, PEX3", "Factor", "value", "0"),
    ("Longitudinal curvature factor with slip, PEX4", "Longitudinal curvature factor with slip, PEX4", "Factor", "value", "0.0016"),
    ("Longitudinal slip stiffness at nominal normal load, PKX1", "Longitudinal slip stiffness at nominal normal load, PKX1", "Factor", "value", "21.7"),
    ("Variation of slip stiffness with load, PKX2", "Variation of slip stiffness with load, PKX2", "Factor", "value", "13.77"),
    ("Slip stiffness exponent factor, PKX3", "Slip stiffness exponent factor, PKX3", "Factor", "value", "-0.412"),
    ("Horizontal shift in slip ratio at nominal normal load, PHX1", "Horizontal shift in slip ratio at nominal normal load, PHX1", "Factor", "value", "2.1585E-4"),
    ("Variation of horizontal slip ratio with load, PHX2", "Variation of horizontal slip ratio with load, PHX2", "Factor", "value", "0.00115"),
    ("Vertical shift in load at nominal normal load, PVX1", "Vertical shift in load at nominal normal load, PVX1", "Factor", "value", "1.5973E-5"),
    ("Variation of vertical shift with load, PVX2", "Variation of vertical shift with load, PVX2", "Factor", "value", "1.043E-4"),
    ("Linear variation of longitudinal slip stiffness with tire pressure, PPX1", "Linear variation of longitudinal slip stiffness with tire pressure, PPX1", "Factor", "value", "-0.3489"),
    ("Quadratic variation of longitudinal slip stiffness with tire pressure, PPX2", "Quadratic variation of longitudinal slip stiffness with tire pressure, PPX2", "Factor", "value", "0.382"),
    ("Linear variation of peak longitudinal friction with tire pressure, PPX3", "Linear variation of peak longitudinal friction with tire pressure, PPX3", "Factor", "value", "-0.09634"),
    ("Quadratic variation of peak longitudinal friction with tire pressure, PPX4", "Quadratic variation of peak longitudinal friction with tire pressure, PPX4", "Factor", "value", "0.06447"),
    ("Slip speed decay function scaling factor, lam_muV", "Slip speed decay function scaling factor, lam_muV", "Factor", "value", "1"),
    ("Brake slip stiffness scaling factor, lam_Kxkappa", "Brake slip stiffness scaling factor, lam_Kxkappa", "Factor", "value", "1"),
    ("Longitudinal shape scaling factor, lam_Cx", "Longitudinal shape scaling factor, lam_Cx", "Factor", "value", "1"),
    ("Longitudinal curvature scaling factor, lam_Ex", "Longitudinal curvature scaling factor, lam_Ex", "Factor", "value", "0"),
    ("Longitudinal horizontal shift scaling factor, lam_Hx", "Longitudinal horizontal shift scaling factor, lam_Hx", "Factor", "value", "1"),
    ("Longitudinal vertical shift scaling factor, lam_Vx", "Longitudinal vertical shift scaling factor, lam_Vx", "Factor", "value", "1"),
    ("Slip ratio breakpoints, kappaFx", "Slip ratio breakpoints, kappaFx", "断点 vector", "value", None),
    ("Normal force breakpoints, FzFx", "Normal force breakpoints, FzFx", "断点 vector", "value", None),
    ("Longitudinal force map, FxMap", "Longitudinal force map, FxMap", "查找表 array", "value", None),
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
    ("Static friction coefficient, mu_static", "Static friction coefficient, mu_static", "静摩擦", "value", ".3"),
    ("Kinetic friction coefficient, mu_kinetic", "Kinetic friction coefficient, mu_kinetic", "动摩擦", "value", ".2"),
    ("Disc brake actuator bore, disc_abore", "Disc brake actuator bore, disc_abore", "缸径距离", "value", ".05"),
    ("Brake pad mean radius, Rm", "Brake pad mean radius, Rm", "半径", "value", ".177"),
    ("Number of brake pads, num_pads", "Number of brake pads, num_pads", "数量", "value", "2"),
    ("Drum brake actuator bore, disc_abore", "Drum brake actuator bore, disc_abore", "缸径距离", "value", "0.0508"),
    ("Shoe pin to drum center distance, drum_a", "Shoe pin to drum center distance, drum_a", "距离", "value", "0.123"),
    ("Shoe pin center to force application point distance, drum_c", "Shoe pin center to force application point distance, drum_c", "距离", "value", "0.212"),
    ("Drum internal radius, drum_r", "Drum internal radius, drum_r", "半径", "value", "0.15"),
    ("Shoe pin to pad start angle, drum_theta1", "Shoe pin to pad start angle, drum_theta1", "角度", "value", "0"),
    ("Shoe pin to pad end angle, drum_theta2", "Shoe pin to pad end angle, drum_theta2", "角度", "value", "126"),
    ("Brake actuator pressure breakpoints, brake_p_bpt", "Brake actuator pressure breakpoints, brake_p_bpt", "断点 vector", "value", None),
    ("Wheel speed breakpoints, brake_n_bpt", "Wheel speed breakpoints, brake_n_bpt", "断点 vector", "value", None),
    ("Brake torque map, f_brake_t", "Brake torque map, f_brake_t", "查找表 array", "value", None),
    ("Nominal normal force, FNOMIN", "Nominal normal force, FNOMIN", "力", "value", "2000"),
    ("Nominal rated load scaling factor, lam_Fzo", "Nominal rated load scaling factor, lam_Fzo", "Factor", "value", "1"),
    ("Wheel and unsprung mass, m", "Wheel and unsprung mass, m", "质量", "value", "10"),
    ("Initial deflection, zo", "Initial deflection, zo", "挠度", "value", "0"),
    ("Initial velocity, zdoto", "Initial velocity, zdoto", "速度", "value", "0"),
    ("Gravitational acceleration, g", "Gravitational acceleration, g", "重力", "value", "9.81"),
    ("Ground displacement, Gndz", "Ground displacement, Gndz", "位移", "value", "0"),
    ("Vertical deflection breakpoints, zFz", "Vertical deflection breakpoints, zFz", "断点", "value", "[0.01.1]"),
    ("Pressure breakpoints, pFz", "Pressure breakpoints, pFz", "断点", "value", "[10000 1000000]"),
    ("Force due to deflection, Fzz", "Force due to deflection, Fzz", "力", "value", "[0 1e3 1e4; 0 1e4 1e5]"),
    ("Vertical velocity breakpoints, zdotFz", "Vertical velocity breakpoints, zdotFz", "断点", "value", "[-20 0 20]"),
    ("Force due to velocity, Fzzdot", "Force due to velocity, Fzzdot", "力", "value", "[500 0 -500;250 0 -250]"),
    ("Minimum normal force, FZMIN", "Minimum normal force, FZMIN", "最小法向力", "value", "0"),
    ("Maximum normal force, FZMAX", "Maximum normal force, FZMAX", "最大法向力", "value", "10000"),
    ("Max allowable slip ratio (absolute), kappamax", "Max allowable slip ratio (absolute), kappamax", "比值", "value", "1.5"),
    ("Velocity tolerance used to handle low velocity situations, VXLOW", "Velocity tolerance used to handle low velocity situations, VXLOW", "容差", "value", "1"),
    ("Minimum ambient temperature, TMIN", "Minimum ambient temperature, TMIN", "最低环境温度", "value", "0"),
    ("Maximum ambient temperature, TMAX", "Maximum ambient temperature, TMAX", "最高环境温度", "value", "400"),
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
    # Longitudinal Force：选择量，按文档取值分支
    _v = _get(values, "Longitudinal Force")
    if _v is None:
        parts.append("选择类型 Magic = Formula constant value")
    elif _same(_v, "Formula constant value"):
        parts.append("选择类型 Magic = Formula constant value")
    elif _same(_v, "Magic Formula pure longitudinal slip"):
        parts.append("选择类型 Magic = Magic Formula pure longitudinal slip")
    elif _same(_v, "Mapped force"):
        parts.append("选择类型 Magic = Mapped force")
    else:
        parts.append("选择类型 Magic = " + _one(_v))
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
    # Brake Type：选择量，按文档取值分支
    _v = _get(values, "Brake Type")
    if _v is None:
        parts.append("选择类型 = None")
    elif _same(_v, "None"):
        parts.append("选择类型 = None")
    elif _same(_v, "Disc"):
        parts.append("选择类型 = Disc")
    elif _same(_v, "Drum"):
        parts.append("选择类型 = Drum")
    elif _same(_v, "Mapped"):
        parts.append("选择类型 = Mapped")
    else:
        parts.append("选择类型 = " + _one(_v))
    # Vertical Motion：选择量，按文档取值分支
    _v = _get(values, "Vertical Motion")
    if _v is None:
        parts.append("选择类型 = None")
    elif _same(_v, "None"):
        parts.append("选择类型 = None")
    elif _same(_v, "Mapped stiffness and damping"):
        parts.append("选择类型 = Mapped stiffness and damping")
    else:
        parts.append("选择类型 = " + _one(_v))
    # Longitudinal scaling factor, lam_x：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal scaling factor, lam_x")
    if _v not in (None, ''):
        parts.append("摩擦缩放因子 1 = " + _one(_v))
    # Input friction scale factor：开关量，if/else 分支
    _v = _get(values, "Input friction scale factor")
    if _v is None:
        parts.append("选择 = 关")
    elif _on(_v):
        parts.append("选择 = 开")
    else:
        parts.append("选择 = 关")
    # Axle viscous damping coefficient, br：要填值或数据，取实例值或占位符
    _v = _get(values, "Axle viscous damping coefficient, br")
    if _v in (None, ''):
        parts.append("阻尼 = 0.001")
    else:
        parts.append("阻尼 = " + _one(_v))
    # Wheel inertia, Iyy：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel inertia, Iyy")
    if _v in (None, ''):
        parts.append("惯性 = 0.8")
    else:
        parts.append("惯性 = " + _one(_v))
    # Wheel initial angular velocity, omegao：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel initial angular velocity, omegao")
    if _v in (None, ''):
        parts.append("Wheel speed = 0")
    else:
        parts.append("Wheel speed = " + _one(_v))
    # Relaxation length, Lrel：要填值或数据，取实例值或占位符
    _v = _get(values, "Relaxation length, Lrel")
    if _v in (None, ''):
        parts.append("Relaxation length = 0.5")
    else:
        parts.append("Relaxation length = " + _one(_v))
    # Loaded radius, Re：要填值或数据，取实例值或占位符
    _v = _get(values, "Loaded radius, Re")
    if _v in (None, ''):
        parts.append("Loaded radius = 0.3")
    else:
        parts.append("Loaded radius = " + _one(_v))
    # Unloaded radius, UNLOADED_RADIUS：要填值或数据，取实例值或占位符
    _v = _get(values, "Unloaded radius, UNLOADED_RADIUS")
    if _v in (None, ''):
        parts.append("Unloaded radius = 0.4")
    else:
        parts.append("Unloaded radius = " + _one(_v))
    # Nominal longitudinal speed, LONGVL：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal longitudinal speed, LONGVL")
    if _v in (None, ''):
        parts.append("速度 = 16")
    else:
        parts.append("速度 = " + _one(_v))
    # Nominal camber angle, gamma：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal camber angle, gamma")
    if _v in (None, ''):
        parts.append("Camber = 0")
    else:
        parts.append("Camber = " + _one(_v))
    # Nominal pressure, NOMPRES：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal pressure, NOMPRES")
    if _v in (None, ''):
        parts.append("压力 = 220000")
    else:
        parts.append("压力 = " + _one(_v))
    # Pressure, press：要填值或数据，取实例值或占位符
    _v = _get(values, "Pressure, press")
    if _v in (None, ''):
        parts.append("压力 = 220000")
    else:
        parts.append("压力 = " + _one(_v))
    # Pure longitudinal peak factor, Dx：要填值或数据，取实例值或占位符
    _v = _get(values, "Pure longitudinal peak factor, Dx")
    if _v in (None, ''):
        parts.append("Factor = 1")
    else:
        parts.append("Factor = " + _one(_v))
    # Pure longitudinal shape factor, Cx：要填值或数据，取实例值或占位符
    _v = _get(values, "Pure longitudinal shape factor, Cx")
    if _v in (None, ''):
        parts.append("Factor = 1.65")
    else:
        parts.append("Factor = " + _one(_v))
    # Pure longitudinal stiffness factor, Bx：要填值或数据，取实例值或占位符
    _v = _get(values, "Pure longitudinal stiffness factor, Bx")
    if _v in (None, ''):
        parts.append("Factor = 10")
    else:
        parts.append("Factor = " + _one(_v))
    # Pure longitudinal curvature factor, Ex：要填值或数据，取实例值或占位符
    _v = _get(values, "Pure longitudinal curvature factor, Ex")
    if _v in (None, ''):
        parts.append("Factor = 0.01")
    else:
        parts.append("Factor = " + _one(_v))
    # Cfx shape factor, PCX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Cfx shape factor, PCX1")
    if _v in (None, ''):
        parts.append("Factor = 1.6")
    else:
        parts.append("Factor = " + _one(_v))
    # Longitudinal friction at nominal normal load, PDX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal friction at nominal normal load, PDX1")
    if _v in (None, ''):
        parts.append("Factor = 1")
    else:
        parts.append("Factor = " + _one(_v))
    # Frictional variation with load, PDX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Frictional variation with load, PDX2")
    if _v in (None, ''):
        parts.append("Factor = -0.08")
    else:
        parts.append("Factor = " + _one(_v))
    # Frictional variation with camber, PDX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Frictional variation with camber, PDX3")
    if _v in (None, ''):
        parts.append("Factor = 0")
    else:
        parts.append("Factor = " + _one(_v))
    # Longitudinal curvature at nominal normal load, PEX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal curvature at nominal normal load, PEX1")
    if _v in (None, ''):
        parts.append("Factor = 0.112")
    else:
        parts.append("Factor = " + _one(_v))
    # Variation of curvature factor with load, PEX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of curvature factor with load, PEX2")
    if _v in (None, ''):
        parts.append("Factor = 0.313")
    else:
        parts.append("Factor = " + _one(_v))
    # Variation of curvature factor with square of load, PEX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of curvature factor with square of load, PEX3")
    if _v in (None, ''):
        parts.append("Factor = 0")
    else:
        parts.append("Factor = " + _one(_v))
    # Longitudinal curvature factor with slip, PEX4：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal curvature factor with slip, PEX4")
    if _v in (None, ''):
        parts.append("Factor = 0.0016")
    else:
        parts.append("Factor = " + _one(_v))
    # Longitudinal slip stiffness at nominal normal load, PKX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal slip stiffness at nominal normal load, PKX1")
    if _v in (None, ''):
        parts.append("Factor = 21.7")
    else:
        parts.append("Factor = " + _one(_v))
    # Variation of slip stiffness with load, PKX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of slip stiffness with load, PKX2")
    if _v in (None, ''):
        parts.append("Factor = 13.77")
    else:
        parts.append("Factor = " + _one(_v))
    # Slip stiffness exponent factor, PKX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Slip stiffness exponent factor, PKX3")
    if _v in (None, ''):
        parts.append("Factor = -0.412")
    else:
        parts.append("Factor = " + _one(_v))
    # Horizontal shift in slip ratio at nominal normal load, PHX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Horizontal shift in slip ratio at nominal normal load, PHX1")
    if _v in (None, ''):
        parts.append("Factor = 2.1585E-4")
    else:
        parts.append("Factor = " + _one(_v))
    # Variation of horizontal slip ratio with load, PHX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of horizontal slip ratio with load, PHX2")
    if _v in (None, ''):
        parts.append("Factor = 0.00115")
    else:
        parts.append("Factor = " + _one(_v))
    # Vertical shift in load at nominal normal load, PVX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical shift in load at nominal normal load, PVX1")
    if _v in (None, ''):
        parts.append("Factor = 1.5973E-5")
    else:
        parts.append("Factor = " + _one(_v))
    # Variation of vertical shift with load, PVX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of vertical shift with load, PVX2")
    if _v in (None, ''):
        parts.append("Factor = 1.043E-4")
    else:
        parts.append("Factor = " + _one(_v))
    # Linear variation of longitudinal slip stiffness with tire pressure, PPX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear variation of longitudinal slip stiffness with tire pressure, PPX1")
    if _v in (None, ''):
        parts.append("Factor = -0.3489")
    else:
        parts.append("Factor = " + _one(_v))
    # Quadratic variation of longitudinal slip stiffness with tire pressure, PPX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic variation of longitudinal slip stiffness with tire pressure, PPX2")
    if _v in (None, ''):
        parts.append("Factor = 0.382")
    else:
        parts.append("Factor = " + _one(_v))
    # Linear variation of peak longitudinal friction with tire pressure, PPX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear variation of peak longitudinal friction with tire pressure, PPX3")
    if _v in (None, ''):
        parts.append("Factor = -0.09634")
    else:
        parts.append("Factor = " + _one(_v))
    # Quadratic variation of peak longitudinal friction with tire pressure, PPX4：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic variation of peak longitudinal friction with tire pressure, PPX4")
    if _v in (None, ''):
        parts.append("Factor = 0.06447")
    else:
        parts.append("Factor = " + _one(_v))
    # Slip speed decay function scaling factor, lam_muV：要填值或数据，取实例值或占位符
    _v = _get(values, "Slip speed decay function scaling factor, lam_muV")
    if _v in (None, ''):
        parts.append("Factor = 1")
    else:
        parts.append("Factor = " + _one(_v))
    # Brake slip stiffness scaling factor, lam_Kxkappa：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake slip stiffness scaling factor, lam_Kxkappa")
    if _v in (None, ''):
        parts.append("Factor = 1")
    else:
        parts.append("Factor = " + _one(_v))
    # Longitudinal shape scaling factor, lam_Cx：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal shape scaling factor, lam_Cx")
    if _v in (None, ''):
        parts.append("Factor = 1")
    else:
        parts.append("Factor = " + _one(_v))
    # Longitudinal curvature scaling factor, lam_Ex：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal curvature scaling factor, lam_Ex")
    if _v in (None, ''):
        parts.append("Factor = 0")
    else:
        parts.append("Factor = " + _one(_v))
    # Longitudinal horizontal shift scaling factor, lam_Hx：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal horizontal shift scaling factor, lam_Hx")
    if _v in (None, ''):
        parts.append("Factor = 1")
    else:
        parts.append("Factor = " + _one(_v))
    # Longitudinal vertical shift scaling factor, lam_Vx：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal vertical shift scaling factor, lam_Vx")
    if _v in (None, ''):
        parts.append("Factor = 1")
    else:
        parts.append("Factor = " + _one(_v))
    # Slip ratio breakpoints, kappaFx：要填值或数据，取实例值或占位符
    _v = _get(values, "Slip ratio breakpoints, kappaFx")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Normal force breakpoints, FzFx：要填值或数据，取实例值或占位符
    _v = _get(values, "Normal force breakpoints, FzFx")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Longitudinal force map, FxMap：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal force map, FxMap")
    if _v not in (None, ''):
        parts.append("查找表 array = " + _one(_v))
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
    # Static friction coefficient, mu_static：要填值或数据，取实例值或占位符
    _v = _get(values, "Static friction coefficient, mu_static")
    if _v in (None, ''):
        parts.append("静摩擦 = .3")
    else:
        parts.append("静摩擦 = " + _one(_v))
    # Kinetic friction coefficient, mu_kinetic：要填值或数据，取实例值或占位符
    _v = _get(values, "Kinetic friction coefficient, mu_kinetic")
    if _v in (None, ''):
        parts.append("动摩擦 = .2")
    else:
        parts.append("动摩擦 = " + _one(_v))
    # Disc brake actuator bore, disc_abore：要填值或数据，取实例值或占位符
    _v = _get(values, "Disc brake actuator bore, disc_abore")
    if _v in (None, ''):
        parts.append("缸径距离 = .05")
    else:
        parts.append("缸径距离 = " + _one(_v))
    # Brake pad mean radius, Rm：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake pad mean radius, Rm")
    if _v in (None, ''):
        parts.append("半径 = .177")
    else:
        parts.append("半径 = " + _one(_v))
    # Number of brake pads, num_pads：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of brake pads, num_pads")
    if _v in (None, ''):
        parts.append("数量 = 2")
    else:
        parts.append("数量 = " + _one(_v))
    # Drum brake actuator bore, disc_abore：要填值或数据，取实例值或占位符
    _v = _get(values, "Drum brake actuator bore, disc_abore")
    if _v in (None, ''):
        parts.append("缸径距离 = 0.0508")
    else:
        parts.append("缸径距离 = " + _one(_v))
    # Shoe pin to drum center distance, drum_a：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin to drum center distance, drum_a")
    if _v in (None, ''):
        parts.append("距离 = 0.123")
    else:
        parts.append("距离 = " + _one(_v))
    # Shoe pin center to force application point distance, drum_c：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin center to force application point distance, drum_c")
    if _v in (None, ''):
        parts.append("距离 = 0.212")
    else:
        parts.append("距离 = " + _one(_v))
    # Drum internal radius, drum_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Drum internal radius, drum_r")
    if _v in (None, ''):
        parts.append("半径 = 0.15")
    else:
        parts.append("半径 = " + _one(_v))
    # Shoe pin to pad start angle, drum_theta1：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin to pad start angle, drum_theta1")
    if _v in (None, ''):
        parts.append("角度 = 0")
    else:
        parts.append("角度 = " + _one(_v))
    # Shoe pin to pad end angle, drum_theta2：要填值或数据，取实例值或占位符
    _v = _get(values, "Shoe pin to pad end angle, drum_theta2")
    if _v in (None, ''):
        parts.append("角度 = 126")
    else:
        parts.append("角度 = " + _one(_v))
    # Brake actuator pressure breakpoints, brake_p_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake actuator pressure breakpoints, brake_p_bpt")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Wheel speed breakpoints, brake_n_bpt：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel speed breakpoints, brake_n_bpt")
    if _v not in (None, ''):
        parts.append("断点 vector = " + _one(_v))
    # Brake torque map, f_brake_t：要填值或数据，取实例值或占位符
    _v = _get(values, "Brake torque map, f_brake_t")
    if _v not in (None, ''):
        parts.append("查找表 array = " + _one(_v))
    # Nominal normal force, FNOMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal normal force, FNOMIN")
    if _v in (None, ''):
        parts.append("力 = 2000")
    else:
        parts.append("力 = " + _one(_v))
    # Nominal rated load scaling factor, lam_Fzo：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal rated load scaling factor, lam_Fzo")
    if _v in (None, ''):
        parts.append("Factor = 1")
    else:
        parts.append("Factor = " + _one(_v))
    # Wheel and unsprung mass, m：要填值或数据，取实例值或占位符
    _v = _get(values, "Wheel and unsprung mass, m")
    if _v in (None, ''):
        parts.append("质量 = 10")
    else:
        parts.append("质量 = " + _one(_v))
    # Initial deflection, zo：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial deflection, zo")
    if _v in (None, ''):
        parts.append("挠度 = 0")
    else:
        parts.append("挠度 = " + _one(_v))
    # Initial velocity, zdoto：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial velocity, zdoto")
    if _v in (None, ''):
        parts.append("速度 = 0")
    else:
        parts.append("速度 = " + _one(_v))
    # Gravitational acceleration, g：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravitational acceleration, g")
    if _v in (None, ''):
        parts.append("重力 = 9.81")
    else:
        parts.append("重力 = " + _one(_v))
    # Ground displacement, Gndz：要填值或数据，取实例值或占位符
    _v = _get(values, "Ground displacement, Gndz")
    if _v in (None, ''):
        parts.append("位移 = 0")
    else:
        parts.append("位移 = " + _one(_v))
    # Vertical deflection breakpoints, zFz：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical deflection breakpoints, zFz")
    if _v in (None, ''):
        parts.append("断点 = [0.01.1]")
    else:
        parts.append("断点 = " + _one(_v))
    # Pressure breakpoints, pFz：要填值或数据，取实例值或占位符
    _v = _get(values, "Pressure breakpoints, pFz")
    if _v in (None, ''):
        parts.append("断点 = [10000 1000000]")
    else:
        parts.append("断点 = " + _one(_v))
    # Force due to deflection, Fzz：要填值或数据，取实例值或占位符
    _v = _get(values, "Force due to deflection, Fzz")
    if _v in (None, ''):
        parts.append("力 = [0 1e3 1e4; 0 1e4 1e5]")
    else:
        parts.append("力 = " + _one(_v))
    # Vertical velocity breakpoints, zdotFz：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical velocity breakpoints, zdotFz")
    if _v in (None, ''):
        parts.append("断点 = [-20 0 20]")
    else:
        parts.append("断点 = " + _one(_v))
    # Force due to velocity, Fzzdot：要填值或数据，取实例值或占位符
    _v = _get(values, "Force due to velocity, Fzzdot")
    if _v in (None, ''):
        parts.append("力 = [500 0 -500;250 0 -250]")
    else:
        parts.append("力 = " + _one(_v))
    # Minimum normal force, FZMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum normal force, FZMIN")
    if _v in (None, ''):
        parts.append("最小法向力 = 0")
    else:
        parts.append("最小法向力 = " + _one(_v))
    # Maximum normal force, FZMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum normal force, FZMAX")
    if _v in (None, ''):
        parts.append("最大法向力 = 10000")
    else:
        parts.append("最大法向力 = " + _one(_v))
    # Max allowable slip ratio (absolute), kappamax：要填值或数据，取实例值或占位符
    _v = _get(values, "Max allowable slip ratio (absolute), kappamax")
    if _v in (None, ''):
        parts.append("比值 = 1.5")
    else:
        parts.append("比值 = " + _one(_v))
    # Velocity tolerance used to handle low velocity situations, VXLOW：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity tolerance used to handle low velocity situations, VXLOW")
    if _v in (None, ''):
        parts.append("容差 = 1")
    else:
        parts.append("容差 = " + _one(_v))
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

