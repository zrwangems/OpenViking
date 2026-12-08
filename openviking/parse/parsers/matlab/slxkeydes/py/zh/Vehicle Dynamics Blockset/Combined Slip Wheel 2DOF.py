# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Wheels and Tires/Combined_Slip_Wheel_2DOF.md
"""块描述：Combined Slip Wheel 2DOF（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Combined Slip Wheel 2DOF"
TITLE = "Combined Slip Wheel 2DOF"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Wheels and Tires/Combined_Slip_Wheel_2DOF.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "组合滑移 2DOF 车轮，带盘式、鼓式或映射制动器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Combined Slip Wheel 2DOF 包含车轮运动的两个自由度（DOF），以及在复合纵向和侧向滑移工况下轮胎作用力的 6 个自由度。 车轮运动：绕旋转轴的旋转和垂直位移、轮胎力和力矩：Fx、Fy 和 Fz；Mx、My 和 Mz。 它使用 Magic Formula 6.2 对轮胎建模。"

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
    ("ScaleFctrs", "input", "比例因子 27 -by- N array"),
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
    ("Tire type", "Tire type", "选择类型", "value", "External file"),
    ("Tire file or object, tireParamSet", "Tire file or object, tireParamSet", "Tire file", "choice", "vdynPassCar.mat"),
    ("Vertical Motion", "Vertical Motion", "Vertical motion model Magic", "choice", "Formula"),
    ("Ply steer", "Ply steer", "Include ply steer", "toggle", "on"),
    ("Turn slip", "Turn slip", "Include turn slip", "toggle", "on"),
    ("Brake type", "Brake type", "Brake type", "choice", "None"),
    ("Install Extended Tire Features", "Install Extended Tire Features", "用于安装 Extended Tire Features for Vehicle Dynamics Blockset™ 支持包的选项 button", "action", None),
    ("Plot steady state force, moment response", "Plot steady state force, moment response", "用于绘制稳态力和力矩轮胎响应的选项 button", "action", None),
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
    ("Nominal pressure, NOMPRES", "Nominal pressure, NOMPRES", "压力 scalar", "value", None),
    ("Maximum pressure, PRESMAX", "Maximum pressure, PRESMAX", "最大压力 scalar", "value", None),
    ("Minimum pressure, PRESMIN", "Minimum pressure, PRESMIN", "最小压力 scalar", "value", None),
    ("Nominal normal force, FNOMIN", "Nominal normal force, FNOMIN", "力 scalar", "value", None),
    ("Maximum normal force, FZMAX", "Maximum normal force, FZMAX", "力 scalar", "value", None),
    ("Minimum normal force, FZMIN", "Minimum normal force, FZMIN", "力 scalar", "value", None),
    ("Velocity tolerance used to handle low velocity situations, VXLOW", "Velocity tolerance used to handle low velocity situations, VXLOW", "容差 scalar", "value", None),
    ("Max allowable slip ratio (absolute), KPUMAX", "Max allowable slip ratio (absolute), KPUMAX", "最大允许滑移率 scalar", "value", None),
    ("Minimum allowable slip ratio (absolute), KPUMIN", "Minimum allowable slip ratio (absolute), KPUMIN", "最小允许滑移率 scalar", "value", None),
    ("Max allowable slip angle (absolute), ALPMAX", "Max allowable slip angle (absolute), ALPMAX", "最大允许侧偏角 scalar", "value", None),
    ("Minimum allowable slip angle (absolute), ALPMIN", "Minimum allowable slip angle (absolute), ALPMIN", "最小允许侧偏角 scalar", "value", None),
    ("Maximum allowable camber angle, CAMMAX", "Maximum allowable camber angle, CAMMAX", "最大允许外倾角 scalar", "value", None),
    ("Minimum allowable camber angle, CAMMIN", "Minimum allowable camber angle, CAMMIN", "最小允许外倾角 scalar", "value", None),
    ("Nominal longitudinal speed, LONGVL", "Nominal longitudinal speed, LONGVL", "速度 scalar", "value", None),
    ("Initial wheel rotational velocity, omegao", "Initial wheel rotational velocity, omegao", "初始车轮旋转速度", "value", None),
    ("Tire unloaded radius, UNLOADED_RADIUS", "Tire unloaded radius, UNLOADED_RADIUS", "半径 scalar", "value", None),
    ("Tire nominal section width, WIDTH", "Tire nominal section width, WIDTH", "轮胎名义断面宽度 scalar", "value", None),
    ("Rim radius, RIM_RADIUS", "Rim radius, RIM_RADIUS", "半径 scalar", "value", None),
    ("Nominal aspect ratio, ASPECT_RATIO", "Nominal aspect ratio, ASPECT_RATIO", "比值 scalar", "value", None),
    ("Tire mass, MASS", "Tire mass, MASS", "质量", "value", None),
    ("Tire rotational inertia (rolling axis), IYY", "Tire rotational inertia (rolling axis), IYY", "轮胎转动惯量", "value", None),
    ("Rotational damping, br", "Rotational damping, br", "旋转阻尼", "value", None),
    ("Gravity, GRAVITY", "Gravity, GRAVITY", "重力 scalar", "value", None),
    ("Initial tire displacement, zo", "Initial tire displacement, zo", "位移", "value", None),
    ("Initial wheel vertical velocity (wheel fixed frame), zdoto", "Initial wheel vertical velocity (wheel fixed frame), zdoto", "速度", "value", None),
    ("Effective rolling radius at low load stiffness, BREFF", "Effective rolling radius at low load stiffness, BREFF", "刚度 scalar", "value", None),
    ("Effective rolling radius peak value, DREFF", "Effective rolling radius peak value, DREFF", "半径 scalar", "value", None),
    ("Effective rolling radius at high load stiffness, FREFF", "Effective rolling radius at high load stiffness, FREFF", "半径 scalar", "value", None),
    ("Unloaded to nominal rolling radius ratio, Q_RE0", "Unloaded to nominal rolling radius ratio, Q_RE0", "比值 scalar", "value", None),
    ("Radius rotational speed dependence, Q_V1", "Radius rotational speed dependence, Q_V1", "速度 scalar", "value", None),
    ("Stiffness rotational speed dependence, Q_V2", "Stiffness rotational speed dependence, Q_V2", "速度 scalar", "value", None),
    ("Linear load change with deflection, Q_FZ1", "Linear load change with deflection, Q_FZ1", "载荷变化 scalar", "value", None),
    ("Quadratic load change with deflection, Q_FZ2", "Quadratic load change with deflection, Q_FZ2", "载荷变化 scalar", "value", None),
    ("Linear load change with deflection and quadratic camber, Q_FZ3", "Linear load change with deflection and quadratic camber, Q_FZ3", "载荷变化 scalar", "value", None),
    ("Load response to longitudinal force, Q_FCX", "Load response to longitudinal force, Q_FCX", "力 scalar", "value", None),
    ("Load response to lateral force, Q_FCY", "Load response to lateral force, Q_FCY", "力 scalar", "value", None),
    ("Vertical stiffness change due to lateral load dependency on lateral stiffness, Q_FCY2", "Vertical stiffness change due to lateral load dependency on lateral stiffness, Q_FCY2", "刚度 scalar", "value", None),
    ("Stiffness response to pressure, PFZ1", "Stiffness response to pressure, PFZ1", "刚度", "value", "0.7098"),
    ("Vertical tire stiffness, VERTICAL_STIFFNESS", "Vertical tire stiffness, VERTICAL_STIFFNESS", "刚度 scalar", "value", None),
    ("Vertical tire damping, VERTICAL_DAMPING", "Vertical tire damping, VERTICAL_DAMPING", "阻尼 scalar", "value", None),
    ("Rim bottoming out offset, BOTTOM_OFFST", "Rim bottoming out offset, BOTTOM_OFFST", "偏移 scalar", "value", None),
    ("Bottoming out stiffness, BOTTOM_STIFF", "Bottoming out stiffness, BOTTOM_STIFF", "刚度 scalar", "value", None),
    ("Linear load dependent camber angle effect on vertical stiffness, Q_CAM1", "Linear load dependent camber angle effect on vertical stiffness, Q_CAM1", "刚度 scalar", "value", None),
    ("Quadratic load dependent camber angle effect on vertical stiffness, Q_CAM2", "Quadratic load dependent camber angle effect on vertical stiffness, Q_CAM2", "刚度 scalar", "value", None),
    ("Linear reduction of stiffness with load and camber angle, Q_CAM3", "Linear reduction of stiffness with load and camber angle, Q_CAM3", "刚度 scalar", "value", None),
    ("Constant camber and slip angle effect on vertical stiffness, Q_FYS1", "Constant camber and slip angle effect on vertical stiffness, Q_FYS1", "刚度 scalar", "value", None),
    ("Linear camber and slip angle effect on vertical stiffness, Q_FYS2", "Linear camber and slip angle effect on vertical stiffness, Q_FYS2", "刚度 scalar", "value", None),
    ("Quadratic camber and slip angle effect on vertical stiffness, Q_FYS3", "Quadratic camber and slip angle effect on vertical stiffness, Q_FYS3", "刚度 scalar", "value", None),
    ("Longitudinal stiffness, LONGITUDINAL_STIFFNESS", "Longitudinal stiffness, LONGITUDINAL_STIFFNESS", "刚度 scalar", "value", None),
    ("Lateral stiffness, LATERAL_STIFFNESS", "Lateral stiffness, LATERAL_STIFFNESS", "刚度 scalar", "value", None),
    ("Linear vertical deflection influence on longitudinal stiffness, PCFX1", "Linear vertical deflection influence on longitudinal stiffness, PCFX1", "挠度影响 scalar", "value", None),
    ("Quadratic vertical deflection influence on longitudinal stiffness, PCFX2", "Quadratic vertical deflection influence on longitudinal stiffness, PCFX2", "挠度影响 scalar", "value", None),
    ("Pressure dependency on longitudinal stiffness, PCFX3", "Pressure dependency on longitudinal stiffness, PCFX3", "压力依赖性 scalar", "value", None),
    ("Linear vertical deflection influence on lateral stiffness, PCFY1", "Linear vertical deflection influence on lateral stiffness, PCFY1", "挠度影响 scalar", "value", None),
    ("Quadratic vertical deflection influence on lateral stiffness, PCFY2", "Quadratic vertical deflection influence on lateral stiffness, PCFY2", "挠度影响 scalar", "value", None),
    ("Pressure dependency on longitudinal stiffness, PCFY3", "Pressure dependency on longitudinal stiffness, PCFY3", "压力依赖性 scalar", "value", None),
    ("Contact length square root term, Q_RA1", "Contact length square root term, Q_RA1", "长度项 scalar", "value", None),
    ("Contact length linear term, Q_RA2", "Contact length linear term, Q_RA2", "长度项 scalar", "value", None),
    ("Contact width root term, Q_RB1", "Contact width root term, Q_RB1", "宽度项 scalar", "value", None),
    ("Contact width linear term, Q_RB2", "Contact width linear term, Q_RB2", "宽度项 scalar", "value", None),
    ("Cfx shape factor, PCX1", "Cfx shape factor, PCX1", "形状因子 scalar", "value", None),
    ("Longitudinal friction at nominal normal load, PDX1", "Longitudinal friction at nominal normal load, PDX1", "摩擦 scalar", "value", None),
    ("Frictional variation with load, PDX2", "Frictional variation with load, PDX2", "摩擦变化 scalar", "value", None),
    ("Frictional variation with camber, PDX3", "Frictional variation with camber, PDX3", "摩擦变化 scalar", "value", None),
    ("Longitudinal curvature at nominal normal load, PEX1", "Longitudinal curvature at nominal normal load, PEX1", "曲率 scalar", "value", None),
    ("Variation of curvature factor with load, PEX2", "Variation of curvature factor with load, PEX2", "曲率变化 scalar", "value", None),
    ("Variation of curvature factor with square of load, PEX3", "Variation of curvature factor with square of load, PEX3", "曲率变化 scalar", "value", None),
    ("Longitudinal curvature factor with slip, PEX4", "Longitudinal curvature factor with slip, PEX4", "曲率 scalar", "value", None),
    ("Longitudinal slip stiffness at nominal normal load, PKX1", "Longitudinal slip stiffness at nominal normal load, PKX1", "刚度 scalar", "value", None),
    ("Variation of slip stiffness with load, PKX2", "Variation of slip stiffness with load, PKX2", "刚度变化 scalar", "value", None),
    ("Slip stiffness exponent factor, PKX3", "Slip stiffness exponent factor, PKX3", "滑移刚度 scalar", "value", None),
    ("Horizontal shift in slip ratio at nominal normal load, PHX1", "Horizontal shift in slip ratio at nominal normal load, PHX1", "滑移率偏移 scalar", "value", None),
    ("Variation of horizontal slip ratio with load, PHX2", "Variation of horizontal slip ratio with load, PHX2", "滑移变化 scalar", "value", None),
    ("Vertical shift in load at nominal normal load, PVX1", "Vertical shift in load at nominal normal load, PVX1", "载荷偏移 scalar", "value", None),
    ("Variation of vertical shift with load, PVX2", "Variation of vertical shift with load, PVX2", "载荷变化 scalar", "value", None),
    ("Linear variation of longitudinal slip stiffness with tire pressure, PPX1", "Linear variation of longitudinal slip stiffness with tire pressure, PPX1", "刚度变化 scalar", "value", None),
    ("Quadratic variation of longitudinal slip stiffness with tire pressure, PPX2", "Quadratic variation of longitudinal slip stiffness with tire pressure, PPX2", "刚度变化 scalar", "value", None),
    ("Linear variation of peak longitudinal friction with tire pressure, PPX3", "Linear variation of peak longitudinal friction with tire pressure, PPX3", "摩擦变化 scalar", "value", None),
    ("Quadratic variation of peak longitudinal friction with tire pressure, PPX4", "Quadratic variation of peak longitudinal friction with tire pressure, PPX4", "摩擦变化 scalar", "value", None),
    ("Combined slip Fx slope factor reduction, RBX1", "Combined slip Fx slope factor reduction, RBX1", "联合滑移纵向力斜率因子折减 scalar", "value", None),
    ("Slip ratio Fx slope reduction variation, RBX2", "Slip ratio Fx slope reduction variation, RBX2", "滑移率纵向力斜率折减变化 scalar", "value", None),
    ("Camber influence on combined slip Fx stiffness, RBX3", "Camber influence on combined slip Fx stiffness, RBX3", "外倾对联合滑移纵向力刚度的影响 scalar", "value", None),
    ("Shape factor for combined slip Fx reduction, RCX1", "Shape factor for combined slip Fx reduction, RCX1", "联合滑移纵向力减小量的形状因子 scalar", "value", None),
    ("Combined Fx curvature factor, REX1", "Combined Fx curvature factor, REX1", "联合纵向力曲率因子 scalar", "value", None),
    ("Combined Fx curvature factor with load, REX2", "Combined Fx curvature factor with load, REX2", "联合纵向力曲率因子 scalar", "value", None),
    ("Combined slip Fx shift factor reduction, RHX1", "Combined slip Fx shift factor reduction, RHX1", "联合滑移纵向力滑移因子 scalar", "value", None),
    ("Vertical shift of overturning moment, QSX1", "Vertical shift of overturning moment, QSX1", "侧翻力矩 scalar", "value", None),
    ("Overturning moment due to camber, QSX2", "Overturning moment due to camber, QSX2", "由外倾引起的侧翻力矩 scalar", "value", None),
    ("Overturning moment due to Fy, QSX3", "Overturning moment due to Fy, QSX3", "由侧向力引起的侧翻力矩 scalar", "value", None),
    ("Mx combined lateral force load and camber, QSX4", "Mx combined lateral force load and camber, QSX4", "侧翻力矩 scalar", "value", None),
    ("Mx load effect due to lateral force and camber, QSX5", "Mx load effect due to lateral force and camber, QSX5", "侧翻力矩 scalar", "value", None),
    ("Mx load effect due to B-factor, QSX6", "Mx load effect due to B-factor, QSX6", "侧翻力矩 scalar", "value", None),
    ("Mx due to camber and load, QSX7", "Mx due to camber and load, QSX7", "侧翻力矩 scalar", "value", None),
    ("Mx due to lateral force and load, QSX8", "Mx due to lateral force and load, QSX8", "侧翻力矩 scalar", "value", None),
    ("Mx due to B-factor of lateral force and load, QSX9", "Mx due to B-factor of lateral force and load, QSX9", "侧翻力矩 scalar", "value", None),
    ("Mx due to vertical force and camber, QSX10", "Mx due to vertical force and camber, QSX10", "侧翻力矩 scalar", "value", None),
    ("Mx due to B-factor of vertical force and camber, QSX11", "Mx due to B-factor of vertical force and camber, QSX11", "侧翻力矩 scalar", "value", None),
    ("Mx due to squared camber, QSX12", "Mx due to squared camber, QSX12", "侧翻力矩 scalar", "value", None),
    ("Mx due to lateral force, QSX13", "Mx due to lateral force, QSX13", "侧翻力矩 scalar", "value", None),
    ("Mx due to lateral force with camber, QSX14", "Mx due to lateral force with camber, QSX14", "侧翻力矩 scalar", "value", None),
    ("Mx due to inflation pressure, PPMX1", "Mx due to inflation pressure, PPMX1", "由充气压力引起的侧翻力矩 scalar", "value", None),
    ("Cfy shape factor for lateral force, PCY1", "Cfy shape factor for lateral force, PCY1", "侧向力形状因子 scalar", "value", None),
    ("Lateral friction muy, PDY1", "Lateral friction muy, PDY1", "侧向摩擦 scalar", "value", None),
    ("Lateral friction variation of muy with load, PDY2", "Lateral friction variation of muy with load, PDY2", "侧向摩擦变化量 scalar", "value", None),
    ("Lateral friction variation of muy with squared camber, PDY3", "Lateral friction variation of muy with squared camber, PDY3", "侧向摩擦变化量 scalar", "value", None),
    ("Efy lateral curvature at nominal force FZNOM, PEY1", "Efy lateral curvature at nominal force FZNOM, PEY1", "额定力下的侧向曲率 scalar", "value", None),
    ("Efy curvature variation with load, PEY2", "Efy curvature variation with load, PEY2", "侧向曲率变化量 scalar", "value", None),
    ("Efy curvature constant camber dependency, PEY3", "Efy curvature constant camber dependency, PEY3", "侧向曲率常数 scalar", "value", None),
    ("Efy curvature variation with camber, PEY4", "Efy curvature variation with camber, PEY4", "侧向曲率变化量 scalar", "value", None),
    ("Efy curvature variation with camber squared, PEY5", "Efy curvature variation with camber squared, PEY5", "侧向曲率变化量 scalar", "value", None),
    ("Maximum KFy/FZNOM stiffness, PKY1", "Maximum KFy/FZNOM stiffness, PKY1", "最大刚度 scalar", "value", None),
    ("Load at maximum KFy/FZNOM stiffness, PKY2", "Load at maximum KFy/FZNOM stiffness, PKY2", "载荷 scalar", "value", None),
    ("KFy/FZNOM stiffness variation with camber, PKY3", "KFy/FZNOM stiffness variation with camber, PKY3", "刚度变化 scalar", "value", None),
    ("KFy curvature, PKY4", "KFy curvature, PKY4", "横向力刚度曲率 scalar", "value", None),
    ("Variation of peak stiffness with squared camber, PKY5", "Variation of peak stiffness with squared camber, PKY5", "刚度变化 scalar", "value", None),
    ("Fy camber stiffness factor, PKY6", "Fy camber stiffness factor, PKY6", "横向力外倾刚度因子 scalar", "value", None),
    ("Camber stiffness vertical load dependency, PKY7", "Camber stiffness vertical load dependency, PKY7", "刚度 scalar", "value", None),
    ("SHY horizontal shift at FZNOM, PHY1", "SHY horizontal shift at FZNOM, PHY1", "额定力下的水平偏移 scalar", "value", None),
    ("SHY variation with load, PHY2", "SHY variation with load, PHY2", "水平偏移变化 scalar", "value", None),
    ("Svy/Fz vertical shift at FZNOM, PVY1", "Svy/Fz vertical shift at FZNOM, PVY1", "额定力下的垂直偏移 scalar", "value", None),
    ("Svy/Fz variation with load, PVY2", "Svy/Fz variation with load, PVY2", "垂直偏移随载荷的变化 scalar", "value", None),
    ("Svy/Fz variation with camber, PVY3", "Svy/Fz variation with camber, PVY3", "垂直偏移随外倾角的变化 scalar", "value", None),
    ("Svy/Fz variation with load and camber, PVY4", "Svy/Fz variation with load and camber, PVY4", "垂直偏移随载荷和外倾角的变化 scalar", "value", None),
    ("Cornering stiffness variation with inflation pressure, PPY1", "Cornering stiffness variation with inflation pressure, PPY1", "刚度随压力的变化 scalar", "value", None),
    ("Cornering stiffness variation with inflation pressure induced nominal load dependency, PPY2", "Cornering stiffness variation with inflation pressure induced nominal load dependency, PPY2", "刚度随压力的变化 scalar", "value", None),
    ("Linear inflation pressure on peak lateral friction, PPY3", "Linear inflation pressure on peak lateral friction, PPY3", "压力 scalar", "value", None),
    ("Quadratic inflation pressure on peak lateral friction, PPY4", "Quadratic inflation pressure on peak lateral friction, PPY4", "压力 scalar", "value", None),
    ("Inflation pressure effect on camber stiffness, PPY5", "Inflation pressure effect on camber stiffness, PPY5", "压力 scalar", "value", None),
    ("Combined Fy reduction slope factor, RBY1", "Combined Fy reduction slope factor, RBY1", "组合横向力降低斜率因子 scalar", "value", None),
    ("Fy slope reduction with slip angle, RBY2", "Fy slope reduction with slip angle, RBY2", "横向力斜率随侧偏角的降低 scalar", "value", None),
    ("Fy shift reduction with slip angle, RBY3", "Fy shift reduction with slip angle, RBY3", "横向力偏移随侧偏角的降低 scalar", "value", None),
    ("Fy combined stiffness variation from camber, RBY4", "Fy combined stiffness variation from camber, RBY4", "横向力组合刚度随外倾角的变化 scalar", "value", None),
    ("Fy combined reduction shape factor, RCY1", "Fy combined reduction shape factor, RCY1", "侧向力组合折减形状因子 scalar", "value", None),
    ("Fy combined curvature factor, REY1", "Fy combined curvature factor, REY1", "侧向力组合曲率因子 scalar", "value", None),
    ("Fy combined curvature factor with load, REY2", "Fy combined curvature factor with load, REY2", "带载荷的侧向力组合曲率因子 scalar", "value", None),
    ("Fy combined reduction shift factor, RHY1", "Fy combined reduction shift factor, RHY1", "侧向力组合折减偏移因子 scalar", "value", None),
    ("Fy combined reduction shift factor with load, RHY2", "Fy combined reduction shift factor with load, RHY2", "带载荷的侧向力组合折减偏移因子 scalar", "value", None),
    ("Slip ratio side force Svyk/Muy*Fz at FZNOM, RVY1", "Slip ratio side force Svyk/Muy*Fz at FZNOM, RVY1", "额定力下的滑移率侧向力 scalar", "value", None),
    ("Side force Svyk/Muy*Fz variation with load, RVY2", "Side force Svyk/Muy*Fz variation with load, RVY2", "侧向力随载荷的变化 scalar", "value", None),
    ("Side force Svyk/Muy*Fz variation with camber, RVY3", "Side force Svyk/Muy*Fz variation with camber, RVY3", "侧向力随外倾角的变化 scalar", "value", None),
    ("Side force Svyk/Muy*Fz variation with slip angle, RVY4", "Side force Svyk/Muy*Fz variation with slip angle, RVY4", "侧向力随侧偏角的变化 scalar", "value", None),
    ("Side force Svyk/Muy*Fz variation with slip ratio, RVY5", "Side force Svyk/Muy*Fz variation with slip ratio, RVY5", "侧向力随滑移率的变化 scalar", "value", None),
    ("Side force Svyk/Muy*Fz variation with slip ratio arctangent, RVY6", "Side force Svyk/Muy*Fz variation with slip ratio arctangent, RVY6", "侧向力随滑移率反正切的变化 scalar", "value", None),
    ("Torque resistance coefficient, QSY1", "Torque resistance coefficient, QSY1", "阻力矩 scalar", "value", None),
    ("Torque resistance due to Fx, QSY2", "Torque resistance due to Fx, QSY2", "由纵向力引起的阻力矩 scalar", "value", None),
    ("Torque resistance due to speed, QSY3", "Torque resistance due to speed, QSY3", "由速度引起的阻力矩 scalar", "value", None),
    ("Torque resistance due to speed^4, QSY4", "Torque resistance due to speed^4, QSY4", "由速度引起的阻力矩 scalar", "value", None),
    ("Torque resistance due to square of camber, QSY5", "Torque resistance due to square of camber, QSY5", "由外倾角引起的阻力矩 scalar", "value", None),
    ("Torque resistance due to square of camber and load, QSY6", "Torque resistance due to square of camber and load, QSY6", "由外倾角和载荷引起的阻力矩 scalar", "value", None),
    ("Torque resistance due to load, QSY7", "Torque resistance due to load, QSY7", "由载荷引起的阻力矩 scalar", "value", None),
    ("Torque resistance due to pressure, QSY8", "Torque resistance due to pressure, QSY8", "由压力引起的阻力矩 scalar", "value", None),
    ("Trail slope factor for trail Bpt at FZNOM, QBZ1", "Trail slope factor for trail Bpt at FZNOM, QBZ1", "额定力下的拖距斜率因子 scalar", "value", None),
    ("Bpt slope variation with load, QBZ2", "Bpt slope variation with load, QBZ2", "斜率随载荷的变化 scalar", "value", None),
    ("Bpt slope variation with square of load, QBZ3", "Bpt slope variation with square of load, QBZ3", "斜率随载荷的变化", "value", "0"),
    ("Bpt slope variation with camber, QBZ4", "Bpt slope variation with camber, QBZ4", "斜率随外倾角的变化 scalar", "value", None),
    ("Bpt slope variation with absolute value of camber, QBZ5", "Bpt slope variation with absolute value of camber, QBZ5", "斜率随外倾角的变化 scalar", "value", None),
    ("Bpt slope variation with square of camber, QBZ6", "Bpt slope variation with square of camber, QBZ6", "斜率随外倾角的变化 scalar", "value", None),
    ("Br of Mzr slope scaling factor, QBZ9", "Br of Mzr slope scaling factor, QBZ9", "斜率缩放因子 scalar", "value", None),
    ("Br of Mzr cornering stiffness factor, QBZ10", "Br of Mzr cornering stiffness factor, QBZ10", "侧偏刚度因子 scalar", "value", None),
    ("Cpt pneumatic trail shape factor, QCZ1", "Cpt pneumatic trail shape factor, QCZ1", "气胎拖距形状因子 scalar", "value", None),
    ("Dpt peak trail, QDZ1", "Dpt peak trail, QDZ1", "峰值拖距 scalar", "value", None),
    ("Dpt peak trail variation with load, QDZ2", "Dpt peak trail variation with load, QDZ2", "峰值拖距随载荷的变化 scalar", "value", None),
    ("Dpt peak trail variation with camber, QDZ3", "Dpt peak trail variation with camber, QDZ3", "峰值拖距随外倾角的变化 scalar", "value", None),
    ("Dpt peak trail variation with square of camber, QDZ4", "Dpt peak trail variation with square of camber, QDZ4", "峰值拖距随外倾角的变化 scalar", "value", None),
    ("Dmr peak residual torque, QDZ6", "Dmr peak residual torque, QDZ6", "峰值残余扭矩 scalar", "value", None),
    ("Dmr peak residual torque variation with load, QDZ7", "Dmr peak residual torque variation with load, QDZ7", "峰值残余扭矩随载荷的变化 scalar", "value", None),
    ("Dmr peak residual torque variation with camber, QDZ8", "Dmr peak residual torque variation with camber, QDZ8", "峰值残余扭矩随外倾角的变化 scalar", "value", None),
    ("Dmr peak residual torque variation with camber and load, QDZ9", "Dmr peak residual torque variation with camber and load, QDZ9", "峰值残余扭矩随外倾角和载荷的变化 scalar", "value", None),
    ("Dmr peak residual torque variation with square of camber, QDZ10", "Dmr peak residual torque variation with square of camber, QDZ10", "峰值残余扭矩随外倾角的变化 scalar", "value", None),
    ("Dmr peak residual torque variation with square of load, QDZ11", "Dmr peak residual torque variation with square of load, QDZ11", "峰值残余扭矩随载荷的变化 scalar", "value", None),
    ("Ept trail curvature at FZNOM, QEZ1", "Ept trail curvature at FZNOM, QEZ1", "额定力下的拖距曲率 scalar", "value", None),
    ("Ept variation with load, QEZ2", "Ept variation with load, QEZ2", "拖距曲率随载荷的变化 scalar", "value", None),
    ("Ept variation with square of load, QEZ3", "Ept variation with square of load, QEZ3", "拖距曲率随载荷的变化 scalar", "value", None),
    ("Ept variation with sign of alpha-t, QEZ4", "Ept variation with sign of alpha-t, QEZ4", "拖距曲率变化 scalar", "value", None),
    ("Ept variation with sign of alpha-t and camber, QEZ5", "Ept variation with sign of alpha-t and camber, QEZ5", "变化 scalar", "value", None),
    ("Sht horizontal trail shift at FZNOM, QHZ1", "Sht horizontal trail shift at FZNOM, QHZ1", "额定载荷下的水平拖距偏移 scalar", "value", None),
    ("Sht variation with load, QHZ2", "Sht variation with load, QHZ2", "水平拖距偏移随载荷的变化 scalar", "value", None),
    ("Sht variation with camber, QHZ3", "Sht variation with camber, QHZ3", "水平拖距偏移随外倾角的变化 scalar", "value", None),
    ("Sht variation with load and camber, QHZ4", "Sht variation with load and camber, QHZ4", "水平拖距偏移随载荷和外倾角的变化 scalar", "value", None),
    ("Inflation pressure influence on trail length, PPZ1", "Inflation pressure influence on trail length, PPZ1", "压力对拖距长度的影响 scalar", "value", None),
    ("Inflation pressure influence on residual aligning torque, PPZ2", "Inflation pressure influence on residual aligning torque, PPZ2", "压力对回正力矩的影响 scalar", "value", None),
    ("Nominal value of s/R0: effect of Fx on Mz, SSZ1", "Nominal value of s/R0: effect of Fx on Mz, SSZ1", "纵向力对回正力矩的影响 scalar", "value", None),
    ("s/R0 variation with lateral to nominal force ratio, SSZ2", "s/R0 variation with lateral to nominal force ratio, SSZ2", "随侧向力与标称力之比的变化 scalar", "value", None),
    ("s/R0 variation with camber, SSZ3", "s/R0 variation with camber, SSZ3", "随外倾角的变化 scalar", "value", None),
    ("s/R0 variation with camber and load, SSZ4", "s/R0 variation with camber and load, SSZ4", "随外倾角和载荷的变化 scalar", "value", None),
    ("Fx peak reduction due to spin, PDXP1", "Fx peak reduction due to spin, PDXP1", "因自旋导致的纵向力峰值降低 scalar", "value", None),
    ("Fx peak reduction due to spin with varying load, PDXP2", "Fx peak reduction due to spin with varying load, PDXP2", "因自旋导致的纵向力峰值降低 scalar", "value", None),
    ("Fx peak reduction due to spin with slip ratio, PDXP3", "Fx peak reduction due to spin with slip ratio, PDXP3", "因自旋导致的纵向力峰值降低 scalar", "value", None),
    ("Cornering stiffness reduction due to spin, PKYP1", "Cornering stiffness reduction due to spin, PKYP1", "因自旋导致的刚度降低 scalar", "value", None),
    ("Fy peak reduction due to spin, PDYP1", "Fy peak reduction due to spin, PDYP1", "因自旋导致的侧向力峰值降低 scalar", "value", None),
    ("Fy peak reduction due to spin with varying load, PDYP2", "Fy peak reduction due to spin with varying load, PDYP2", "因自旋导致的侧向力峰值降低 scalar", "value", None),
    ("Fy peak reduction due to spin with slip angle, PDYP3", "Fy peak reduction due to spin with slip angle, PDYP3", "因自旋导致的侧向力峰值降低 scalar", "value", None),
    ("Fy peak reduction due to square root of spin, PDYP4", "Fy peak reduction due to square root of spin, PDYP4", "因自旋导致的侧向力峰值降低 scalar", "value", None),
    ("Fy vs. slip angle response lateral shift limit, PHYP1", "Fy vs. slip angle response lateral shift limit, PHYP1", "侧向力随侧偏角的响应 scalar", "value", None),
    ("Fy vs. slip angle response max lateral shift limit, PHYP2", "Fy vs. slip angle response max lateral shift limit, PHYP2", "侧向力随侧偏角的响应 scalar", "value", None),
    ("Fy vs. slip angle response max lateral shift limit with load, PHYP3", "Fy vs. slip angle response max lateral shift limit with load, PHYP3", "侧向力随侧偏角的响应 scalar", "value", None),
    ("Fy vs. slip angle response lateral shift curvature factor, PHYP4", "Fy vs. slip angle response lateral shift curvature factor, PHYP4", "侧向力随侧偏角的响应 scalar", "value", None),
    ("Camber stiffness reduction due to spin, PECP1", "Camber stiffness reduction due to spin, PECP1", "外倾刚度降低 scalar", "value", None),
    ("Camber stiffness reduction due to spin with load, PECP2", "Camber stiffness reduction due to spin with load, PECP2", "外倾刚度降低 scalar", "value", None),
    ("Turn slip pneumatic trail reduction factor, QDTP1", "Turn slip pneumatic trail reduction factor, QDTP1", "转向滑移的轮胎拖距降低因子 scalar", "value", None),
    ("Turn moment for constant turning and zero longitudinal speed, QCRP1", "Turn moment for constant turning and zero longitudinal speed, QCRP1", "恒定转向时的转向力矩 scalar", "value", None),
    ("Turn slip moment increase with spin at 90deg slip angle, QCRP2", "Turn slip moment increase with spin at 90deg slip angle, QCRP2", "转向滑移力矩 scalar", "value", None),
    ("Residual spin torque reduction from side slip, QBRP1", "Residual spin torque reduction from side slip, QBRP1", "残余自旋扭矩降低 scalar", "value", None),
    ("Turn slip moment peak magnitude, QDRP1", "Turn slip moment peak magnitude, QDRP1", "转向滑移力矩峰值幅度 scalar", "value", None),
    ("Turn slip moment curvature, QDRP2", "Turn slip moment curvature, QDRP2", "转向滑移力矩曲率 scalar", "value", None),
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
        parts.append("选择类型 = External file")
    else:
        parts.append("选择类型 = " + _one(_v))
    # Tire file or object, tireParamSet：选择量，按文档取值分支
    _v = _get(values, "Tire file or object, tireParamSet")
    if _v is None:
        parts.append("Tire file = vdynPassCar.mat")
    elif _same(_v, "vdynPassCar.mat"):
        parts.append("Tire file = vdynPassCar.mat")
    elif _same(_v, ".tir"):
        parts.append("Tire file = .tir")
    elif _same(_v, ".txt"):
        parts.append("Tire file = .txt")
    else:
        parts.append("Tire file = " + _one(_v))
    # Vertical Motion：选择量，按文档取值分支
    _v = _get(values, "Vertical Motion")
    if _v is None:
        parts.append("Vertical motion model Magic = Formula")
    elif _same(_v, "Formula"):
        parts.append("Vertical motion model Magic = Formula")
    elif _same(_v, "None"):
        parts.append("Vertical motion model Magic = None")
    elif _same(_v, "External deflection"):
        parts.append("Vertical motion model Magic = External deflection")
    else:
        parts.append("Vertical motion model Magic = " + _one(_v))
    # Ply steer：开关量，if/else 分支
    _v = _get(values, "Ply steer")
    if _v is None:
        parts.append("Include ply steer = 开")
    elif _on(_v):
        parts.append("Include ply steer = 开")
    else:
        parts.append("Include ply steer = 关")
    # Turn slip：开关量，if/else 分支
    _v = _get(values, "Turn slip")
    if _v is None:
        parts.append("Include turn slip = 开")
    elif _on(_v):
        parts.append("Include turn slip = 开")
    else:
        parts.append("Include turn slip = 关")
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
    # Install Extended Tire Features：按钮型，只有帮助说明
    parts.append("用于安装 Extended Tire Features for Vehicle Dynamics Blockset™ 支持包的选项")
    # Plot steady state force, moment response：按钮型，只有帮助说明
    parts.append("用于绘制稳态力和力矩轮胎响应的选项")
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
    # Nominal pressure, NOMPRES：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal pressure, NOMPRES")
    if _v not in (None, ''):
        parts.append("压力 scalar = " + _one(_v))
    # Maximum pressure, PRESMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum pressure, PRESMAX")
    if _v not in (None, ''):
        parts.append("最大压力 scalar = " + _one(_v))
    # Minimum pressure, PRESMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum pressure, PRESMIN")
    if _v not in (None, ''):
        parts.append("最小压力 scalar = " + _one(_v))
    # Nominal normal force, FNOMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal normal force, FNOMIN")
    if _v not in (None, ''):
        parts.append("力 scalar = " + _one(_v))
    # Maximum normal force, FZMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum normal force, FZMAX")
    if _v not in (None, ''):
        parts.append("力 scalar = " + _one(_v))
    # Minimum normal force, FZMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum normal force, FZMIN")
    if _v not in (None, ''):
        parts.append("力 scalar = " + _one(_v))
    # Velocity tolerance used to handle low velocity situations, VXLOW：要填值或数据，取实例值或占位符
    _v = _get(values, "Velocity tolerance used to handle low velocity situations, VXLOW")
    if _v not in (None, ''):
        parts.append("容差 scalar = " + _one(_v))
    # Max allowable slip ratio (absolute), KPUMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Max allowable slip ratio (absolute), KPUMAX")
    if _v not in (None, ''):
        parts.append("最大允许滑移率 scalar = " + _one(_v))
    # Minimum allowable slip ratio (absolute), KPUMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum allowable slip ratio (absolute), KPUMIN")
    if _v not in (None, ''):
        parts.append("最小允许滑移率 scalar = " + _one(_v))
    # Max allowable slip angle (absolute), ALPMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Max allowable slip angle (absolute), ALPMAX")
    if _v not in (None, ''):
        parts.append("最大允许侧偏角 scalar = " + _one(_v))
    # Minimum allowable slip angle (absolute), ALPMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum allowable slip angle (absolute), ALPMIN")
    if _v not in (None, ''):
        parts.append("最小允许侧偏角 scalar = " + _one(_v))
    # Maximum allowable camber angle, CAMMAX：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum allowable camber angle, CAMMAX")
    if _v not in (None, ''):
        parts.append("最大允许外倾角 scalar = " + _one(_v))
    # Minimum allowable camber angle, CAMMIN：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum allowable camber angle, CAMMIN")
    if _v not in (None, ''):
        parts.append("最小允许外倾角 scalar = " + _one(_v))
    # Nominal longitudinal speed, LONGVL：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal longitudinal speed, LONGVL")
    if _v not in (None, ''):
        parts.append("速度 scalar = " + _one(_v))
    # Initial wheel rotational velocity, omegao：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial wheel rotational velocity, omegao")
    if _v not in (None, ''):
        parts.append("初始车轮旋转速度 = " + _one(_v))
    # Tire unloaded radius, UNLOADED_RADIUS：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire unloaded radius, UNLOADED_RADIUS")
    if _v not in (None, ''):
        parts.append("半径 scalar = " + _one(_v))
    # Tire nominal section width, WIDTH：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire nominal section width, WIDTH")
    if _v not in (None, ''):
        parts.append("轮胎名义断面宽度 scalar = " + _one(_v))
    # Rim radius, RIM_RADIUS：要填值或数据，取实例值或占位符
    _v = _get(values, "Rim radius, RIM_RADIUS")
    if _v not in (None, ''):
        parts.append("半径 scalar = " + _one(_v))
    # Nominal aspect ratio, ASPECT_RATIO：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal aspect ratio, ASPECT_RATIO")
    if _v not in (None, ''):
        parts.append("比值 scalar = " + _one(_v))
    # Tire mass, MASS：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire mass, MASS")
    if _v not in (None, ''):
        parts.append("质量 = " + _one(_v))
    # Tire rotational inertia (rolling axis), IYY：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire rotational inertia (rolling axis), IYY")
    if _v not in (None, ''):
        parts.append("轮胎转动惯量 = " + _one(_v))
    # Rotational damping, br：要填值或数据，取实例值或占位符
    _v = _get(values, "Rotational damping, br")
    if _v not in (None, ''):
        parts.append("旋转阻尼 = " + _one(_v))
    # Gravity, GRAVITY：要填值或数据，取实例值或占位符
    _v = _get(values, "Gravity, GRAVITY")
    if _v not in (None, ''):
        parts.append("重力 scalar = " + _one(_v))
    # Initial tire displacement, zo：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial tire displacement, zo")
    if _v not in (None, ''):
        parts.append("位移 = " + _one(_v))
    # Initial wheel vertical velocity (wheel fixed frame), zdoto：要填值或数据，取实例值或占位符
    _v = _get(values, "Initial wheel vertical velocity (wheel fixed frame), zdoto")
    if _v not in (None, ''):
        parts.append("速度 = " + _one(_v))
    # Effective rolling radius at low load stiffness, BREFF：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective rolling radius at low load stiffness, BREFF")
    if _v not in (None, ''):
        parts.append("刚度 scalar = " + _one(_v))
    # Effective rolling radius peak value, DREFF：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective rolling radius peak value, DREFF")
    if _v not in (None, ''):
        parts.append("半径 scalar = " + _one(_v))
    # Effective rolling radius at high load stiffness, FREFF：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective rolling radius at high load stiffness, FREFF")
    if _v not in (None, ''):
        parts.append("半径 scalar = " + _one(_v))
    # Unloaded to nominal rolling radius ratio, Q_RE0：要填值或数据，取实例值或占位符
    _v = _get(values, "Unloaded to nominal rolling radius ratio, Q_RE0")
    if _v not in (None, ''):
        parts.append("比值 scalar = " + _one(_v))
    # Radius rotational speed dependence, Q_V1：要填值或数据，取实例值或占位符
    _v = _get(values, "Radius rotational speed dependence, Q_V1")
    if _v not in (None, ''):
        parts.append("速度 scalar = " + _one(_v))
    # Stiffness rotational speed dependence, Q_V2：要填值或数据，取实例值或占位符
    _v = _get(values, "Stiffness rotational speed dependence, Q_V2")
    if _v not in (None, ''):
        parts.append("速度 scalar = " + _one(_v))
    # Linear load change with deflection, Q_FZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear load change with deflection, Q_FZ1")
    if _v not in (None, ''):
        parts.append("载荷变化 scalar = " + _one(_v))
    # Quadratic load change with deflection, Q_FZ2：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic load change with deflection, Q_FZ2")
    if _v not in (None, ''):
        parts.append("载荷变化 scalar = " + _one(_v))
    # Linear load change with deflection and quadratic camber, Q_FZ3：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear load change with deflection and quadratic camber, Q_FZ3")
    if _v not in (None, ''):
        parts.append("载荷变化 scalar = " + _one(_v))
    # Load response to longitudinal force, Q_FCX：要填值或数据，取实例值或占位符
    _v = _get(values, "Load response to longitudinal force, Q_FCX")
    if _v not in (None, ''):
        parts.append("力 scalar = " + _one(_v))
    # Load response to lateral force, Q_FCY：要填值或数据，取实例值或占位符
    _v = _get(values, "Load response to lateral force, Q_FCY")
    if _v not in (None, ''):
        parts.append("力 scalar = " + _one(_v))
    # Vertical stiffness change due to lateral load dependency on lateral stiffness, Q_FCY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical stiffness change due to lateral load dependency on lateral stiffness, Q_FCY2")
    if _v not in (None, ''):
        parts.append("刚度 scalar = " + _one(_v))
    # Stiffness response to pressure, PFZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Stiffness response to pressure, PFZ1")
    if _v in (None, ''):
        parts.append("刚度 = 0.7098")
    else:
        parts.append("刚度 = " + _one(_v))
    # Vertical tire stiffness, VERTICAL_STIFFNESS：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical tire stiffness, VERTICAL_STIFFNESS")
    if _v not in (None, ''):
        parts.append("刚度 scalar = " + _one(_v))
    # Vertical tire damping, VERTICAL_DAMPING：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical tire damping, VERTICAL_DAMPING")
    if _v not in (None, ''):
        parts.append("阻尼 scalar = " + _one(_v))
    # Rim bottoming out offset, BOTTOM_OFFST：要填值或数据，取实例值或占位符
    _v = _get(values, "Rim bottoming out offset, BOTTOM_OFFST")
    if _v not in (None, ''):
        parts.append("偏移 scalar = " + _one(_v))
    # Bottoming out stiffness, BOTTOM_STIFF：要填值或数据，取实例值或占位符
    _v = _get(values, "Bottoming out stiffness, BOTTOM_STIFF")
    if _v not in (None, ''):
        parts.append("刚度 scalar = " + _one(_v))
    # Linear load dependent camber angle effect on vertical stiffness, Q_CAM1：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear load dependent camber angle effect on vertical stiffness, Q_CAM1")
    if _v not in (None, ''):
        parts.append("刚度 scalar = " + _one(_v))
    # Quadratic load dependent camber angle effect on vertical stiffness, Q_CAM2：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic load dependent camber angle effect on vertical stiffness, Q_CAM2")
    if _v not in (None, ''):
        parts.append("刚度 scalar = " + _one(_v))
    # Linear reduction of stiffness with load and camber angle, Q_CAM3：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear reduction of stiffness with load and camber angle, Q_CAM3")
    if _v not in (None, ''):
        parts.append("刚度 scalar = " + _one(_v))
    # Constant camber and slip angle effect on vertical stiffness, Q_FYS1：要填值或数据，取实例值或占位符
    _v = _get(values, "Constant camber and slip angle effect on vertical stiffness, Q_FYS1")
    if _v not in (None, ''):
        parts.append("刚度 scalar = " + _one(_v))
    # Linear camber and slip angle effect on vertical stiffness, Q_FYS2：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear camber and slip angle effect on vertical stiffness, Q_FYS2")
    if _v not in (None, ''):
        parts.append("刚度 scalar = " + _one(_v))
    # Quadratic camber and slip angle effect on vertical stiffness, Q_FYS3：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic camber and slip angle effect on vertical stiffness, Q_FYS3")
    if _v not in (None, ''):
        parts.append("刚度 scalar = " + _one(_v))
    # Longitudinal stiffness, LONGITUDINAL_STIFFNESS：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal stiffness, LONGITUDINAL_STIFFNESS")
    if _v not in (None, ''):
        parts.append("刚度 scalar = " + _one(_v))
    # Lateral stiffness, LATERAL_STIFFNESS：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral stiffness, LATERAL_STIFFNESS")
    if _v not in (None, ''):
        parts.append("刚度 scalar = " + _one(_v))
    # Linear vertical deflection influence on longitudinal stiffness, PCFX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear vertical deflection influence on longitudinal stiffness, PCFX1")
    if _v not in (None, ''):
        parts.append("挠度影响 scalar = " + _one(_v))
    # Quadratic vertical deflection influence on longitudinal stiffness, PCFX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic vertical deflection influence on longitudinal stiffness, PCFX2")
    if _v not in (None, ''):
        parts.append("挠度影响 scalar = " + _one(_v))
    # Pressure dependency on longitudinal stiffness, PCFX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Pressure dependency on longitudinal stiffness, PCFX3")
    if _v not in (None, ''):
        parts.append("压力依赖性 scalar = " + _one(_v))
    # Linear vertical deflection influence on lateral stiffness, PCFY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear vertical deflection influence on lateral stiffness, PCFY1")
    if _v not in (None, ''):
        parts.append("挠度影响 scalar = " + _one(_v))
    # Quadratic vertical deflection influence on lateral stiffness, PCFY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic vertical deflection influence on lateral stiffness, PCFY2")
    if _v not in (None, ''):
        parts.append("挠度影响 scalar = " + _one(_v))
    # Pressure dependency on longitudinal stiffness, PCFY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Pressure dependency on longitudinal stiffness, PCFY3")
    if _v not in (None, ''):
        parts.append("压力依赖性 scalar = " + _one(_v))
    # Contact length square root term, Q_RA1：要填值或数据，取实例值或占位符
    _v = _get(values, "Contact length square root term, Q_RA1")
    if _v not in (None, ''):
        parts.append("长度项 scalar = " + _one(_v))
    # Contact length linear term, Q_RA2：要填值或数据，取实例值或占位符
    _v = _get(values, "Contact length linear term, Q_RA2")
    if _v not in (None, ''):
        parts.append("长度项 scalar = " + _one(_v))
    # Contact width root term, Q_RB1：要填值或数据，取实例值或占位符
    _v = _get(values, "Contact width root term, Q_RB1")
    if _v not in (None, ''):
        parts.append("宽度项 scalar = " + _one(_v))
    # Contact width linear term, Q_RB2：要填值或数据，取实例值或占位符
    _v = _get(values, "Contact width linear term, Q_RB2")
    if _v not in (None, ''):
        parts.append("宽度项 scalar = " + _one(_v))
    # Cfx shape factor, PCX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Cfx shape factor, PCX1")
    if _v not in (None, ''):
        parts.append("形状因子 scalar = " + _one(_v))
    # Longitudinal friction at nominal normal load, PDX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal friction at nominal normal load, PDX1")
    if _v not in (None, ''):
        parts.append("摩擦 scalar = " + _one(_v))
    # Frictional variation with load, PDX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Frictional variation with load, PDX2")
    if _v not in (None, ''):
        parts.append("摩擦变化 scalar = " + _one(_v))
    # Frictional variation with camber, PDX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Frictional variation with camber, PDX3")
    if _v not in (None, ''):
        parts.append("摩擦变化 scalar = " + _one(_v))
    # Longitudinal curvature at nominal normal load, PEX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal curvature at nominal normal load, PEX1")
    if _v not in (None, ''):
        parts.append("曲率 scalar = " + _one(_v))
    # Variation of curvature factor with load, PEX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of curvature factor with load, PEX2")
    if _v not in (None, ''):
        parts.append("曲率变化 scalar = " + _one(_v))
    # Variation of curvature factor with square of load, PEX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of curvature factor with square of load, PEX3")
    if _v not in (None, ''):
        parts.append("曲率变化 scalar = " + _one(_v))
    # Longitudinal curvature factor with slip, PEX4：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal curvature factor with slip, PEX4")
    if _v not in (None, ''):
        parts.append("曲率 scalar = " + _one(_v))
    # Longitudinal slip stiffness at nominal normal load, PKX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Longitudinal slip stiffness at nominal normal load, PKX1")
    if _v not in (None, ''):
        parts.append("刚度 scalar = " + _one(_v))
    # Variation of slip stiffness with load, PKX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of slip stiffness with load, PKX2")
    if _v not in (None, ''):
        parts.append("刚度变化 scalar = " + _one(_v))
    # Slip stiffness exponent factor, PKX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Slip stiffness exponent factor, PKX3")
    if _v not in (None, ''):
        parts.append("滑移刚度 scalar = " + _one(_v))
    # Horizontal shift in slip ratio at nominal normal load, PHX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Horizontal shift in slip ratio at nominal normal load, PHX1")
    if _v not in (None, ''):
        parts.append("滑移率偏移 scalar = " + _one(_v))
    # Variation of horizontal slip ratio with load, PHX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of horizontal slip ratio with load, PHX2")
    if _v not in (None, ''):
        parts.append("滑移变化 scalar = " + _one(_v))
    # Vertical shift in load at nominal normal load, PVX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical shift in load at nominal normal load, PVX1")
    if _v not in (None, ''):
        parts.append("载荷偏移 scalar = " + _one(_v))
    # Variation of vertical shift with load, PVX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of vertical shift with load, PVX2")
    if _v not in (None, ''):
        parts.append("载荷变化 scalar = " + _one(_v))
    # Linear variation of longitudinal slip stiffness with tire pressure, PPX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear variation of longitudinal slip stiffness with tire pressure, PPX1")
    if _v not in (None, ''):
        parts.append("刚度变化 scalar = " + _one(_v))
    # Quadratic variation of longitudinal slip stiffness with tire pressure, PPX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic variation of longitudinal slip stiffness with tire pressure, PPX2")
    if _v not in (None, ''):
        parts.append("刚度变化 scalar = " + _one(_v))
    # Linear variation of peak longitudinal friction with tire pressure, PPX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear variation of peak longitudinal friction with tire pressure, PPX3")
    if _v not in (None, ''):
        parts.append("摩擦变化 scalar = " + _one(_v))
    # Quadratic variation of peak longitudinal friction with tire pressure, PPX4：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic variation of peak longitudinal friction with tire pressure, PPX4")
    if _v not in (None, ''):
        parts.append("摩擦变化 scalar = " + _one(_v))
    # Combined slip Fx slope factor reduction, RBX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Combined slip Fx slope factor reduction, RBX1")
    if _v not in (None, ''):
        parts.append("联合滑移纵向力斜率因子折减 scalar = " + _one(_v))
    # Slip ratio Fx slope reduction variation, RBX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Slip ratio Fx slope reduction variation, RBX2")
    if _v not in (None, ''):
        parts.append("滑移率纵向力斜率折减变化 scalar = " + _one(_v))
    # Camber influence on combined slip Fx stiffness, RBX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber influence on combined slip Fx stiffness, RBX3")
    if _v not in (None, ''):
        parts.append("外倾对联合滑移纵向力刚度的影响 scalar = " + _one(_v))
    # Shape factor for combined slip Fx reduction, RCX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Shape factor for combined slip Fx reduction, RCX1")
    if _v not in (None, ''):
        parts.append("联合滑移纵向力减小量的形状因子 scalar = " + _one(_v))
    # Combined Fx curvature factor, REX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Combined Fx curvature factor, REX1")
    if _v not in (None, ''):
        parts.append("联合纵向力曲率因子 scalar = " + _one(_v))
    # Combined Fx curvature factor with load, REX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Combined Fx curvature factor with load, REX2")
    if _v not in (None, ''):
        parts.append("联合纵向力曲率因子 scalar = " + _one(_v))
    # Combined slip Fx shift factor reduction, RHX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Combined slip Fx shift factor reduction, RHX1")
    if _v not in (None, ''):
        parts.append("联合滑移纵向力滑移因子 scalar = " + _one(_v))
    # Vertical shift of overturning moment, QSX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Vertical shift of overturning moment, QSX1")
    if _v not in (None, ''):
        parts.append("侧翻力矩 scalar = " + _one(_v))
    # Overturning moment due to camber, QSX2：要填值或数据，取实例值或占位符
    _v = _get(values, "Overturning moment due to camber, QSX2")
    if _v not in (None, ''):
        parts.append("由外倾引起的侧翻力矩 scalar = " + _one(_v))
    # Overturning moment due to Fy, QSX3：要填值或数据，取实例值或占位符
    _v = _get(values, "Overturning moment due to Fy, QSX3")
    if _v not in (None, ''):
        parts.append("由侧向力引起的侧翻力矩 scalar = " + _one(_v))
    # Mx combined lateral force load and camber, QSX4：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx combined lateral force load and camber, QSX4")
    if _v not in (None, ''):
        parts.append("侧翻力矩 scalar = " + _one(_v))
    # Mx load effect due to lateral force and camber, QSX5：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx load effect due to lateral force and camber, QSX5")
    if _v not in (None, ''):
        parts.append("侧翻力矩 scalar = " + _one(_v))
    # Mx load effect due to B-factor, QSX6：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx load effect due to B-factor, QSX6")
    if _v not in (None, ''):
        parts.append("侧翻力矩 scalar = " + _one(_v))
    # Mx due to camber and load, QSX7：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to camber and load, QSX7")
    if _v not in (None, ''):
        parts.append("侧翻力矩 scalar = " + _one(_v))
    # Mx due to lateral force and load, QSX8：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to lateral force and load, QSX8")
    if _v not in (None, ''):
        parts.append("侧翻力矩 scalar = " + _one(_v))
    # Mx due to B-factor of lateral force and load, QSX9：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to B-factor of lateral force and load, QSX9")
    if _v not in (None, ''):
        parts.append("侧翻力矩 scalar = " + _one(_v))
    # Mx due to vertical force and camber, QSX10：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to vertical force and camber, QSX10")
    if _v not in (None, ''):
        parts.append("侧翻力矩 scalar = " + _one(_v))
    # Mx due to B-factor of vertical force and camber, QSX11：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to B-factor of vertical force and camber, QSX11")
    if _v not in (None, ''):
        parts.append("侧翻力矩 scalar = " + _one(_v))
    # Mx due to squared camber, QSX12：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to squared camber, QSX12")
    if _v not in (None, ''):
        parts.append("侧翻力矩 scalar = " + _one(_v))
    # Mx due to lateral force, QSX13：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to lateral force, QSX13")
    if _v not in (None, ''):
        parts.append("侧翻力矩 scalar = " + _one(_v))
    # Mx due to lateral force with camber, QSX14：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to lateral force with camber, QSX14")
    if _v not in (None, ''):
        parts.append("侧翻力矩 scalar = " + _one(_v))
    # Mx due to inflation pressure, PPMX1：要填值或数据，取实例值或占位符
    _v = _get(values, "Mx due to inflation pressure, PPMX1")
    if _v not in (None, ''):
        parts.append("由充气压力引起的侧翻力矩 scalar = " + _one(_v))
    # Cfy shape factor for lateral force, PCY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Cfy shape factor for lateral force, PCY1")
    if _v not in (None, ''):
        parts.append("侧向力形状因子 scalar = " + _one(_v))
    # Lateral friction muy, PDY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral friction muy, PDY1")
    if _v not in (None, ''):
        parts.append("侧向摩擦 scalar = " + _one(_v))
    # Lateral friction variation of muy with load, PDY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral friction variation of muy with load, PDY2")
    if _v not in (None, ''):
        parts.append("侧向摩擦变化量 scalar = " + _one(_v))
    # Lateral friction variation of muy with squared camber, PDY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Lateral friction variation of muy with squared camber, PDY3")
    if _v not in (None, ''):
        parts.append("侧向摩擦变化量 scalar = " + _one(_v))
    # Efy lateral curvature at nominal force FZNOM, PEY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Efy lateral curvature at nominal force FZNOM, PEY1")
    if _v not in (None, ''):
        parts.append("额定力下的侧向曲率 scalar = " + _one(_v))
    # Efy curvature variation with load, PEY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Efy curvature variation with load, PEY2")
    if _v not in (None, ''):
        parts.append("侧向曲率变化量 scalar = " + _one(_v))
    # Efy curvature constant camber dependency, PEY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Efy curvature constant camber dependency, PEY3")
    if _v not in (None, ''):
        parts.append("侧向曲率常数 scalar = " + _one(_v))
    # Efy curvature variation with camber, PEY4：要填值或数据，取实例值或占位符
    _v = _get(values, "Efy curvature variation with camber, PEY4")
    if _v not in (None, ''):
        parts.append("侧向曲率变化量 scalar = " + _one(_v))
    # Efy curvature variation with camber squared, PEY5：要填值或数据，取实例值或占位符
    _v = _get(values, "Efy curvature variation with camber squared, PEY5")
    if _v not in (None, ''):
        parts.append("侧向曲率变化量 scalar = " + _one(_v))
    # Maximum KFy/FZNOM stiffness, PKY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum KFy/FZNOM stiffness, PKY1")
    if _v not in (None, ''):
        parts.append("最大刚度 scalar = " + _one(_v))
    # Load at maximum KFy/FZNOM stiffness, PKY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Load at maximum KFy/FZNOM stiffness, PKY2")
    if _v not in (None, ''):
        parts.append("载荷 scalar = " + _one(_v))
    # KFy/FZNOM stiffness variation with camber, PKY3：要填值或数据，取实例值或占位符
    _v = _get(values, "KFy/FZNOM stiffness variation with camber, PKY3")
    if _v not in (None, ''):
        parts.append("刚度变化 scalar = " + _one(_v))
    # KFy curvature, PKY4：要填值或数据，取实例值或占位符
    _v = _get(values, "KFy curvature, PKY4")
    if _v not in (None, ''):
        parts.append("横向力刚度曲率 scalar = " + _one(_v))
    # Variation of peak stiffness with squared camber, PKY5：要填值或数据，取实例值或占位符
    _v = _get(values, "Variation of peak stiffness with squared camber, PKY5")
    if _v not in (None, ''):
        parts.append("刚度变化 scalar = " + _one(_v))
    # Fy camber stiffness factor, PKY6：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy camber stiffness factor, PKY6")
    if _v not in (None, ''):
        parts.append("横向力外倾刚度因子 scalar = " + _one(_v))
    # Camber stiffness vertical load dependency, PKY7：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber stiffness vertical load dependency, PKY7")
    if _v not in (None, ''):
        parts.append("刚度 scalar = " + _one(_v))
    # SHY horizontal shift at FZNOM, PHY1：要填值或数据，取实例值或占位符
    _v = _get(values, "SHY horizontal shift at FZNOM, PHY1")
    if _v not in (None, ''):
        parts.append("额定力下的水平偏移 scalar = " + _one(_v))
    # SHY variation with load, PHY2：要填值或数据，取实例值或占位符
    _v = _get(values, "SHY variation with load, PHY2")
    if _v not in (None, ''):
        parts.append("水平偏移变化 scalar = " + _one(_v))
    # Svy/Fz vertical shift at FZNOM, PVY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Svy/Fz vertical shift at FZNOM, PVY1")
    if _v not in (None, ''):
        parts.append("额定力下的垂直偏移 scalar = " + _one(_v))
    # Svy/Fz variation with load, PVY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Svy/Fz variation with load, PVY2")
    if _v not in (None, ''):
        parts.append("垂直偏移随载荷的变化 scalar = " + _one(_v))
    # Svy/Fz variation with camber, PVY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Svy/Fz variation with camber, PVY3")
    if _v not in (None, ''):
        parts.append("垂直偏移随外倾角的变化 scalar = " + _one(_v))
    # Svy/Fz variation with load and camber, PVY4：要填值或数据，取实例值或占位符
    _v = _get(values, "Svy/Fz variation with load and camber, PVY4")
    if _v not in (None, ''):
        parts.append("垂直偏移随载荷和外倾角的变化 scalar = " + _one(_v))
    # Cornering stiffness variation with inflation pressure, PPY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Cornering stiffness variation with inflation pressure, PPY1")
    if _v not in (None, ''):
        parts.append("刚度随压力的变化 scalar = " + _one(_v))
    # Cornering stiffness variation with inflation pressure induced nominal load dependency, PPY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Cornering stiffness variation with inflation pressure induced nominal load dependency, PPY2")
    if _v not in (None, ''):
        parts.append("刚度随压力的变化 scalar = " + _one(_v))
    # Linear inflation pressure on peak lateral friction, PPY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear inflation pressure on peak lateral friction, PPY3")
    if _v not in (None, ''):
        parts.append("压力 scalar = " + _one(_v))
    # Quadratic inflation pressure on peak lateral friction, PPY4：要填值或数据，取实例值或占位符
    _v = _get(values, "Quadratic inflation pressure on peak lateral friction, PPY4")
    if _v not in (None, ''):
        parts.append("压力 scalar = " + _one(_v))
    # Inflation pressure effect on camber stiffness, PPY5：要填值或数据，取实例值或占位符
    _v = _get(values, "Inflation pressure effect on camber stiffness, PPY5")
    if _v not in (None, ''):
        parts.append("压力 scalar = " + _one(_v))
    # Combined Fy reduction slope factor, RBY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Combined Fy reduction slope factor, RBY1")
    if _v not in (None, ''):
        parts.append("组合横向力降低斜率因子 scalar = " + _one(_v))
    # Fy slope reduction with slip angle, RBY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy slope reduction with slip angle, RBY2")
    if _v not in (None, ''):
        parts.append("横向力斜率随侧偏角的降低 scalar = " + _one(_v))
    # Fy shift reduction with slip angle, RBY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy shift reduction with slip angle, RBY3")
    if _v not in (None, ''):
        parts.append("横向力偏移随侧偏角的降低 scalar = " + _one(_v))
    # Fy combined stiffness variation from camber, RBY4：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy combined stiffness variation from camber, RBY4")
    if _v not in (None, ''):
        parts.append("横向力组合刚度随外倾角的变化 scalar = " + _one(_v))
    # Fy combined reduction shape factor, RCY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy combined reduction shape factor, RCY1")
    if _v not in (None, ''):
        parts.append("侧向力组合折减形状因子 scalar = " + _one(_v))
    # Fy combined curvature factor, REY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy combined curvature factor, REY1")
    if _v not in (None, ''):
        parts.append("侧向力组合曲率因子 scalar = " + _one(_v))
    # Fy combined curvature factor with load, REY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy combined curvature factor with load, REY2")
    if _v not in (None, ''):
        parts.append("带载荷的侧向力组合曲率因子 scalar = " + _one(_v))
    # Fy combined reduction shift factor, RHY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy combined reduction shift factor, RHY1")
    if _v not in (None, ''):
        parts.append("侧向力组合折减偏移因子 scalar = " + _one(_v))
    # Fy combined reduction shift factor with load, RHY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy combined reduction shift factor with load, RHY2")
    if _v not in (None, ''):
        parts.append("带载荷的侧向力组合折减偏移因子 scalar = " + _one(_v))
    # Slip ratio side force Svyk/Muy*Fz at FZNOM, RVY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Slip ratio side force Svyk/Muy*Fz at FZNOM, RVY1")
    if _v not in (None, ''):
        parts.append("额定力下的滑移率侧向力 scalar = " + _one(_v))
    # Side force Svyk/Muy*Fz variation with load, RVY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Side force Svyk/Muy*Fz variation with load, RVY2")
    if _v not in (None, ''):
        parts.append("侧向力随载荷的变化 scalar = " + _one(_v))
    # Side force Svyk/Muy*Fz variation with camber, RVY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Side force Svyk/Muy*Fz variation with camber, RVY3")
    if _v not in (None, ''):
        parts.append("侧向力随外倾角的变化 scalar = " + _one(_v))
    # Side force Svyk/Muy*Fz variation with slip angle, RVY4：要填值或数据，取实例值或占位符
    _v = _get(values, "Side force Svyk/Muy*Fz variation with slip angle, RVY4")
    if _v not in (None, ''):
        parts.append("侧向力随侧偏角的变化 scalar = " + _one(_v))
    # Side force Svyk/Muy*Fz variation with slip ratio, RVY5：要填值或数据，取实例值或占位符
    _v = _get(values, "Side force Svyk/Muy*Fz variation with slip ratio, RVY5")
    if _v not in (None, ''):
        parts.append("侧向力随滑移率的变化 scalar = " + _one(_v))
    # Side force Svyk/Muy*Fz variation with slip ratio arctangent, RVY6：要填值或数据，取实例值或占位符
    _v = _get(values, "Side force Svyk/Muy*Fz variation with slip ratio arctangent, RVY6")
    if _v not in (None, ''):
        parts.append("侧向力随滑移率反正切的变化 scalar = " + _one(_v))
    # Torque resistance coefficient, QSY1：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance coefficient, QSY1")
    if _v not in (None, ''):
        parts.append("阻力矩 scalar = " + _one(_v))
    # Torque resistance due to Fx, QSY2：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance due to Fx, QSY2")
    if _v not in (None, ''):
        parts.append("由纵向力引起的阻力矩 scalar = " + _one(_v))
    # Torque resistance due to speed, QSY3：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance due to speed, QSY3")
    if _v not in (None, ''):
        parts.append("由速度引起的阻力矩 scalar = " + _one(_v))
    # Torque resistance due to speed^4, QSY4：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance due to speed^4, QSY4")
    if _v not in (None, ''):
        parts.append("由速度引起的阻力矩 scalar = " + _one(_v))
    # Torque resistance due to square of camber, QSY5：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance due to square of camber, QSY5")
    if _v not in (None, ''):
        parts.append("由外倾角引起的阻力矩 scalar = " + _one(_v))
    # Torque resistance due to square of camber and load, QSY6：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance due to square of camber and load, QSY6")
    if _v not in (None, ''):
        parts.append("由外倾角和载荷引起的阻力矩 scalar = " + _one(_v))
    # Torque resistance due to load, QSY7：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance due to load, QSY7")
    if _v not in (None, ''):
        parts.append("由载荷引起的阻力矩 scalar = " + _one(_v))
    # Torque resistance due to pressure, QSY8：要填值或数据，取实例值或占位符
    _v = _get(values, "Torque resistance due to pressure, QSY8")
    if _v not in (None, ''):
        parts.append("由压力引起的阻力矩 scalar = " + _one(_v))
    # Trail slope factor for trail Bpt at FZNOM, QBZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Trail slope factor for trail Bpt at FZNOM, QBZ1")
    if _v not in (None, ''):
        parts.append("额定力下的拖距斜率因子 scalar = " + _one(_v))
    # Bpt slope variation with load, QBZ2：要填值或数据，取实例值或占位符
    _v = _get(values, "Bpt slope variation with load, QBZ2")
    if _v not in (None, ''):
        parts.append("斜率随载荷的变化 scalar = " + _one(_v))
    # Bpt slope variation with square of load, QBZ3：要填值或数据，取实例值或占位符
    _v = _get(values, "Bpt slope variation with square of load, QBZ3")
    if _v in (None, ''):
        parts.append("斜率随载荷的变化 = 0")
    else:
        parts.append("斜率随载荷的变化 = " + _one(_v))
    # Bpt slope variation with camber, QBZ4：要填值或数据，取实例值或占位符
    _v = _get(values, "Bpt slope variation with camber, QBZ4")
    if _v not in (None, ''):
        parts.append("斜率随外倾角的变化 scalar = " + _one(_v))
    # Bpt slope variation with absolute value of camber, QBZ5：要填值或数据，取实例值或占位符
    _v = _get(values, "Bpt slope variation with absolute value of camber, QBZ5")
    if _v not in (None, ''):
        parts.append("斜率随外倾角的变化 scalar = " + _one(_v))
    # Bpt slope variation with square of camber, QBZ6：要填值或数据，取实例值或占位符
    _v = _get(values, "Bpt slope variation with square of camber, QBZ6")
    if _v not in (None, ''):
        parts.append("斜率随外倾角的变化 scalar = " + _one(_v))
    # Br of Mzr slope scaling factor, QBZ9：要填值或数据，取实例值或占位符
    _v = _get(values, "Br of Mzr slope scaling factor, QBZ9")
    if _v not in (None, ''):
        parts.append("斜率缩放因子 scalar = " + _one(_v))
    # Br of Mzr cornering stiffness factor, QBZ10：要填值或数据，取实例值或占位符
    _v = _get(values, "Br of Mzr cornering stiffness factor, QBZ10")
    if _v not in (None, ''):
        parts.append("侧偏刚度因子 scalar = " + _one(_v))
    # Cpt pneumatic trail shape factor, QCZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Cpt pneumatic trail shape factor, QCZ1")
    if _v not in (None, ''):
        parts.append("气胎拖距形状因子 scalar = " + _one(_v))
    # Dpt peak trail, QDZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Dpt peak trail, QDZ1")
    if _v not in (None, ''):
        parts.append("峰值拖距 scalar = " + _one(_v))
    # Dpt peak trail variation with load, QDZ2：要填值或数据，取实例值或占位符
    _v = _get(values, "Dpt peak trail variation with load, QDZ2")
    if _v not in (None, ''):
        parts.append("峰值拖距随载荷的变化 scalar = " + _one(_v))
    # Dpt peak trail variation with camber, QDZ3：要填值或数据，取实例值或占位符
    _v = _get(values, "Dpt peak trail variation with camber, QDZ3")
    if _v not in (None, ''):
        parts.append("峰值拖距随外倾角的变化 scalar = " + _one(_v))
    # Dpt peak trail variation with square of camber, QDZ4：要填值或数据，取实例值或占位符
    _v = _get(values, "Dpt peak trail variation with square of camber, QDZ4")
    if _v not in (None, ''):
        parts.append("峰值拖距随外倾角的变化 scalar = " + _one(_v))
    # Dmr peak residual torque, QDZ6：要填值或数据，取实例值或占位符
    _v = _get(values, "Dmr peak residual torque, QDZ6")
    if _v not in (None, ''):
        parts.append("峰值残余扭矩 scalar = " + _one(_v))
    # Dmr peak residual torque variation with load, QDZ7：要填值或数据，取实例值或占位符
    _v = _get(values, "Dmr peak residual torque variation with load, QDZ7")
    if _v not in (None, ''):
        parts.append("峰值残余扭矩随载荷的变化 scalar = " + _one(_v))
    # Dmr peak residual torque variation with camber, QDZ8：要填值或数据，取实例值或占位符
    _v = _get(values, "Dmr peak residual torque variation with camber, QDZ8")
    if _v not in (None, ''):
        parts.append("峰值残余扭矩随外倾角的变化 scalar = " + _one(_v))
    # Dmr peak residual torque variation with camber and load, QDZ9：要填值或数据，取实例值或占位符
    _v = _get(values, "Dmr peak residual torque variation with camber and load, QDZ9")
    if _v not in (None, ''):
        parts.append("峰值残余扭矩随外倾角和载荷的变化 scalar = " + _one(_v))
    # Dmr peak residual torque variation with square of camber, QDZ10：要填值或数据，取实例值或占位符
    _v = _get(values, "Dmr peak residual torque variation with square of camber, QDZ10")
    if _v not in (None, ''):
        parts.append("峰值残余扭矩随外倾角的变化 scalar = " + _one(_v))
    # Dmr peak residual torque variation with square of load, QDZ11：要填值或数据，取实例值或占位符
    _v = _get(values, "Dmr peak residual torque variation with square of load, QDZ11")
    if _v not in (None, ''):
        parts.append("峰值残余扭矩随载荷的变化 scalar = " + _one(_v))
    # Ept trail curvature at FZNOM, QEZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Ept trail curvature at FZNOM, QEZ1")
    if _v not in (None, ''):
        parts.append("额定力下的拖距曲率 scalar = " + _one(_v))
    # Ept variation with load, QEZ2：要填值或数据，取实例值或占位符
    _v = _get(values, "Ept variation with load, QEZ2")
    if _v not in (None, ''):
        parts.append("拖距曲率随载荷的变化 scalar = " + _one(_v))
    # Ept variation with square of load, QEZ3：要填值或数据，取实例值或占位符
    _v = _get(values, "Ept variation with square of load, QEZ3")
    if _v not in (None, ''):
        parts.append("拖距曲率随载荷的变化 scalar = " + _one(_v))
    # Ept variation with sign of alpha-t, QEZ4：要填值或数据，取实例值或占位符
    _v = _get(values, "Ept variation with sign of alpha-t, QEZ4")
    if _v not in (None, ''):
        parts.append("拖距曲率变化 scalar = " + _one(_v))
    # Ept variation with sign of alpha-t and camber, QEZ5：要填值或数据，取实例值或占位符
    _v = _get(values, "Ept variation with sign of alpha-t and camber, QEZ5")
    if _v not in (None, ''):
        parts.append("变化 scalar = " + _one(_v))
    # Sht horizontal trail shift at FZNOM, QHZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Sht horizontal trail shift at FZNOM, QHZ1")
    if _v not in (None, ''):
        parts.append("额定载荷下的水平拖距偏移 scalar = " + _one(_v))
    # Sht variation with load, QHZ2：要填值或数据，取实例值或占位符
    _v = _get(values, "Sht variation with load, QHZ2")
    if _v not in (None, ''):
        parts.append("水平拖距偏移随载荷的变化 scalar = " + _one(_v))
    # Sht variation with camber, QHZ3：要填值或数据，取实例值或占位符
    _v = _get(values, "Sht variation with camber, QHZ3")
    if _v not in (None, ''):
        parts.append("水平拖距偏移随外倾角的变化 scalar = " + _one(_v))
    # Sht variation with load and camber, QHZ4：要填值或数据，取实例值或占位符
    _v = _get(values, "Sht variation with load and camber, QHZ4")
    if _v not in (None, ''):
        parts.append("水平拖距偏移随载荷和外倾角的变化 scalar = " + _one(_v))
    # Inflation pressure influence on trail length, PPZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Inflation pressure influence on trail length, PPZ1")
    if _v not in (None, ''):
        parts.append("压力对拖距长度的影响 scalar = " + _one(_v))
    # Inflation pressure influence on residual aligning torque, PPZ2：要填值或数据，取实例值或占位符
    _v = _get(values, "Inflation pressure influence on residual aligning torque, PPZ2")
    if _v not in (None, ''):
        parts.append("压力对回正力矩的影响 scalar = " + _one(_v))
    # Nominal value of s/R0: effect of Fx on Mz, SSZ1：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal value of s/R0: effect of Fx on Mz, SSZ1")
    if _v not in (None, ''):
        parts.append("纵向力对回正力矩的影响 scalar = " + _one(_v))
    # s/R0 variation with lateral to nominal force ratio, SSZ2：要填值或数据，取实例值或占位符
    _v = _get(values, "s/R0 variation with lateral to nominal force ratio, SSZ2")
    if _v not in (None, ''):
        parts.append("随侧向力与标称力之比的变化 scalar = " + _one(_v))
    # s/R0 variation with camber, SSZ3：要填值或数据，取实例值或占位符
    _v = _get(values, "s/R0 variation with camber, SSZ3")
    if _v not in (None, ''):
        parts.append("随外倾角的变化 scalar = " + _one(_v))
    # s/R0 variation with camber and load, SSZ4：要填值或数据，取实例值或占位符
    _v = _get(values, "s/R0 variation with camber and load, SSZ4")
    if _v not in (None, ''):
        parts.append("随外倾角和载荷的变化 scalar = " + _one(_v))
    # Fx peak reduction due to spin, PDXP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Fx peak reduction due to spin, PDXP1")
    if _v not in (None, ''):
        parts.append("因自旋导致的纵向力峰值降低 scalar = " + _one(_v))
    # Fx peak reduction due to spin with varying load, PDXP2：要填值或数据，取实例值或占位符
    _v = _get(values, "Fx peak reduction due to spin with varying load, PDXP2")
    if _v not in (None, ''):
        parts.append("因自旋导致的纵向力峰值降低 scalar = " + _one(_v))
    # Fx peak reduction due to spin with slip ratio, PDXP3：要填值或数据，取实例值或占位符
    _v = _get(values, "Fx peak reduction due to spin with slip ratio, PDXP3")
    if _v not in (None, ''):
        parts.append("因自旋导致的纵向力峰值降低 scalar = " + _one(_v))
    # Cornering stiffness reduction due to spin, PKYP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Cornering stiffness reduction due to spin, PKYP1")
    if _v not in (None, ''):
        parts.append("因自旋导致的刚度降低 scalar = " + _one(_v))
    # Fy peak reduction due to spin, PDYP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy peak reduction due to spin, PDYP1")
    if _v not in (None, ''):
        parts.append("因自旋导致的侧向力峰值降低 scalar = " + _one(_v))
    # Fy peak reduction due to spin with varying load, PDYP2：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy peak reduction due to spin with varying load, PDYP2")
    if _v not in (None, ''):
        parts.append("因自旋导致的侧向力峰值降低 scalar = " + _one(_v))
    # Fy peak reduction due to spin with slip angle, PDYP3：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy peak reduction due to spin with slip angle, PDYP3")
    if _v not in (None, ''):
        parts.append("因自旋导致的侧向力峰值降低 scalar = " + _one(_v))
    # Fy peak reduction due to square root of spin, PDYP4：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy peak reduction due to square root of spin, PDYP4")
    if _v not in (None, ''):
        parts.append("因自旋导致的侧向力峰值降低 scalar = " + _one(_v))
    # Fy vs. slip angle response lateral shift limit, PHYP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy vs. slip angle response lateral shift limit, PHYP1")
    if _v not in (None, ''):
        parts.append("侧向力随侧偏角的响应 scalar = " + _one(_v))
    # Fy vs. slip angle response max lateral shift limit, PHYP2：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy vs. slip angle response max lateral shift limit, PHYP2")
    if _v not in (None, ''):
        parts.append("侧向力随侧偏角的响应 scalar = " + _one(_v))
    # Fy vs. slip angle response max lateral shift limit with load, PHYP3：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy vs. slip angle response max lateral shift limit with load, PHYP3")
    if _v not in (None, ''):
        parts.append("侧向力随侧偏角的响应 scalar = " + _one(_v))
    # Fy vs. slip angle response lateral shift curvature factor, PHYP4：要填值或数据，取实例值或占位符
    _v = _get(values, "Fy vs. slip angle response lateral shift curvature factor, PHYP4")
    if _v not in (None, ''):
        parts.append("侧向力随侧偏角的响应 scalar = " + _one(_v))
    # Camber stiffness reduction due to spin, PECP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber stiffness reduction due to spin, PECP1")
    if _v not in (None, ''):
        parts.append("外倾刚度降低 scalar = " + _one(_v))
    # Camber stiffness reduction due to spin with load, PECP2：要填值或数据，取实例值或占位符
    _v = _get(values, "Camber stiffness reduction due to spin with load, PECP2")
    if _v not in (None, ''):
        parts.append("外倾刚度降低 scalar = " + _one(_v))
    # Turn slip pneumatic trail reduction factor, QDTP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Turn slip pneumatic trail reduction factor, QDTP1")
    if _v not in (None, ''):
        parts.append("转向滑移的轮胎拖距降低因子 scalar = " + _one(_v))
    # Turn moment for constant turning and zero longitudinal speed, QCRP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Turn moment for constant turning and zero longitudinal speed, QCRP1")
    if _v not in (None, ''):
        parts.append("恒定转向时的转向力矩 scalar = " + _one(_v))
    # Turn slip moment increase with spin at 90deg slip angle, QCRP2：要填值或数据，取实例值或占位符
    _v = _get(values, "Turn slip moment increase with spin at 90deg slip angle, QCRP2")
    if _v not in (None, ''):
        parts.append("转向滑移力矩 scalar = " + _one(_v))
    # Residual spin torque reduction from side slip, QBRP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Residual spin torque reduction from side slip, QBRP1")
    if _v not in (None, ''):
        parts.append("残余自旋扭矩降低 scalar = " + _one(_v))
    # Turn slip moment peak magnitude, QDRP1：要填值或数据，取实例值或占位符
    _v = _get(values, "Turn slip moment peak magnitude, QDRP1")
    if _v not in (None, ''):
        parts.append("转向滑移力矩峰值幅度 scalar = " + _one(_v))
    # Turn slip moment curvature, QDRP2：要填值或数据，取实例值或占位符
    _v = _get(values, "Turn slip moment curvature, QDRP2")
    if _v not in (None, ''):
        parts.append("转向滑移力矩曲率 scalar = " + _one(_v))

