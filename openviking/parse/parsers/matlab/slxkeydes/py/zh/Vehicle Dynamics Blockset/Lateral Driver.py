# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Vehicle Dynamics Blockset/Vehicle Scenarios/Driver/Lateral_Driver.md
"""块描述：Lateral Driver（Vehicle Dynamics Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Lateral Driver"
TITLE = "Lateral Driver"
TOOLBOX = "Vehicle Dynamics Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Vehicle Dynamics Blockset/Vehicle Scenarios/Driver/Lateral_Driver.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "横向路径跟踪控制器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Lateral Driver 模块实现一个控制模型，用于生成跟踪横向参考位移的归一化转向指令。归一化转向指令可在 -1 到 1 之间变化。为对动力学建模，该模块使用线性单轨（自行车）模型。使用 Lateral Driver 模块可以： 在预定义路径与实际车辆运动之间闭合回路、生成跟踪预定义路径的转向指令。可将 Lateral Driver 模块输出连接到转向模块输入。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("LongRef", "input", "纵向位移参考 scalar"),
    ("LatRef", "input", "横向位移参考 scalar"),
    ("EnblSteerOvr", "input", "启用转向命令覆盖 scalar"),
    ("SteerOvrCmd", "input", "转向覆盖命令 scalar"),
    ("SteerHld", "input", "转向保持 scalar"),
    ("SteerZero", "input", "禁用转向命令 scalar"),
    ("YawRef", "input", "横摆角参考 scalar"),
    ("RefPose", "input", "参考位姿 [ x, y, Θ ] vector"),
    ("VelFdbk", "input", "车辆纵向速度 scalar"),
    ("CurrPose", "input", "当前位姿 [ x, y, Θ ] vector"),
    ("LatFdbk", "input", "横向位移 scalar"),
    ("LatVelFdbk", "input", "车辆横向速度 scalar"),
    ("YawFdbk", "input", "车辆横摆角 scalar"),
    ("YawVelFdbk", "input", "偏航角速率 scalar"),
    ("Info", "output", "总线信号 bus"),
    ("SteerCmd", "output", "转向角指令 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Steering override", "Steering override", "覆盖转向指令", "toggle", "off"),
    ("Steering hold", "Steering hold", "保持转向指令", "toggle", "off"),
    ("Steering disable", "Steering disable", "禁用转向命令", "toggle", "off"),
    ("Output handwheel angle", "Output handwheel angle", "转向端口单位采用 rad", "toggle", "off"),
    ("Lateral control type, controlTypeLat", "Lateral control type, controlTypeLat", "控制器", "choice", "Predictive"),
    ("Angular units, angUnits", "Angular units, angUnits", "输入和输出端口角度单位", "choice", "rad"),
    ("Driver response time, tau", "Driver response time, tau", "响应时间", "value", "0.1"),
    ("Preview distance, L", "Preview distance, L", "距离", "value", "3"),
    ("Vector input for poses", "Vector input for poses", "选择以创建 RefPose 和 CurrPose 输入端口", "toggle", "off"),
    ("Include dynamics", "Include dynamics", "选择以包含动力学", "toggle", "off"),
    ("Position gain of forward motion, PositionGainF", "Position gain of forward motion, PositionGainF", "车辆前向运动时的位置增益", "value", "2.5"),
    ("Position gain of reverse motion, PositionGainR", "Position gain of reverse motion, PositionGainR", "车辆倒车运动时的位置增益", "value", "2.5"),
    ("Yaw rate feedback gain, YawRateGain", "Yaw rate feedback gain, YawRateGain", "横摆角速度反馈增益", "value", ".2"),
    ("Steering angle feedback gain, DelayGain", "Steering angle feedback gain, DelayGain", "转向角反馈增益", "value", ".2"),
    ("Forward location of tire, a", "Forward location of tire, a", "沿车辆纵轴", "value", "1.41"),
    ("Rearward location of tire, b", "Rearward location of tire, b", "沿车辆纵轴", "value", "1.41"),
    ("Vehicle mass, m", "Vehicle mass, m", "质量", "value", "2016"),
    ("Front tire cornering coefficient, Cy_f", "Front tire cornering coefficient, Cy_f", "系数", "value", "25266"),
    ("Rear tire cornering coefficient, Cy_r", "Rear tire cornering coefficient, Cy_r", "系数", "value", "70933"),
    ("Vehicle rotational inertia, I", "Vehicle rotational inertia, I", "绕横摆轴的转动惯量", "value", "4013"),
    ("Nominal steering ratio, Ksteer", "Nominal steering ratio, Ksteer", "转向比", "value", "18"),
    ("Tire wheel angle limit, theta", "Tire wheel angle limit, theta", "角度限制", "value", "45*pi/180"),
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
    # Steering override：开关量，if/else 分支
    _v = _get(values, "Steering override")
    if _v is None:
        parts.append("覆盖转向指令 = 关")
    elif _on(_v):
        parts.append("覆盖转向指令 = 开")
    else:
        parts.append("覆盖转向指令 = 关")
    # Steering hold：开关量，if/else 分支
    _v = _get(values, "Steering hold")
    if _v is None:
        parts.append("保持转向指令 = 关")
    elif _on(_v):
        parts.append("保持转向指令 = 开")
    else:
        parts.append("保持转向指令 = 关")
    # Steering disable：开关量，if/else 分支
    _v = _get(values, "Steering disable")
    if _v is None:
        parts.append("禁用转向命令 = 关")
    elif _on(_v):
        parts.append("禁用转向命令 = 开")
    else:
        parts.append("禁用转向命令 = 关")
    # Output handwheel angle：开关量，if/else 分支
    _v = _get(values, "Output handwheel angle")
    if _v is None:
        parts.append("转向端口单位采用 rad = 关")
    elif _on(_v):
        parts.append("转向端口单位采用 rad = 开")
    else:
        parts.append("转向端口单位采用 rad = 关")
    # Lateral control type, controlTypeLat：选择量，按文档取值分支
    _v = _get(values, "Lateral control type, controlTypeLat")
    if _v is None:
        parts.append("控制器 = Predictive")
    elif _same(_v, "Predictive"):
        parts.append("控制器 = Predictive")
    elif _same(_v, "Stanley"):
        parts.append("控制器 = Stanley")
    else:
        parts.append("控制器 = " + _one(_v))
    # Angular units, angUnits：选择量，按文档取值分支
    _v = _get(values, "Angular units, angUnits")
    if _v is None:
        parts.append("输入和输出端口角度单位 = rad")
    elif _same(_v, "rad"):
        parts.append("输入和输出端口角度单位 = rad")
    elif _same(_v, "deg"):
        parts.append("输入和输出端口角度单位 = deg")
    else:
        parts.append("输入和输出端口角度单位 = " + _one(_v))
    # Driver response time, tau：要填值或数据，取实例值或占位符
    _v = _get(values, "Driver response time, tau")
    if _v in (None, ''):
        parts.append("响应时间 = 0.1")
    else:
        parts.append("响应时间 = " + _one(_v))
    # Preview distance, L：要填值或数据，取实例值或占位符
    _v = _get(values, "Preview distance, L")
    if _v in (None, ''):
        parts.append("距离 = 3")
    else:
        parts.append("距离 = " + _one(_v))
    # Vector input for poses：开关量，if/else 分支
    _v = _get(values, "Vector input for poses")
    if _v is None:
        parts.append("选择以创建 RefPose 和 CurrPose 输入端口 = 关")
    elif _on(_v):
        parts.append("选择以创建 RefPose 和 CurrPose 输入端口 = 开")
    else:
        parts.append("选择以创建 RefPose 和 CurrPose 输入端口 = 关")
    # Include dynamics：开关量，if/else 分支
    _v = _get(values, "Include dynamics")
    if _v is None:
        parts.append("选择以包含动力学 = 关")
    elif _on(_v):
        parts.append("选择以包含动力学 = 开")
    else:
        parts.append("选择以包含动力学 = 关")
    # Position gain of forward motion, PositionGainF：要填值或数据，取实例值或占位符
    _v = _get(values, "Position gain of forward motion, PositionGainF")
    if _v in (None, ''):
        parts.append("车辆前向运动时的位置增益 = 2.5")
    else:
        parts.append("车辆前向运动时的位置增益 = " + _one(_v))
    # Position gain of reverse motion, PositionGainR：要填值或数据，取实例值或占位符
    _v = _get(values, "Position gain of reverse motion, PositionGainR")
    if _v in (None, ''):
        parts.append("车辆倒车运动时的位置增益 = 2.5")
    else:
        parts.append("车辆倒车运动时的位置增益 = " + _one(_v))
    # Yaw rate feedback gain, YawRateGain：要填值或数据，取实例值或占位符
    _v = _get(values, "Yaw rate feedback gain, YawRateGain")
    if _v in (None, ''):
        parts.append("横摆角速度反馈增益 = .2")
    else:
        parts.append("横摆角速度反馈增益 = " + _one(_v))
    # Steering angle feedback gain, DelayGain：要填值或数据，取实例值或占位符
    _v = _get(values, "Steering angle feedback gain, DelayGain")
    if _v in (None, ''):
        parts.append("转向角反馈增益 = .2")
    else:
        parts.append("转向角反馈增益 = " + _one(_v))
    # Forward location of tire, a：要填值或数据，取实例值或占位符
    _v = _get(values, "Forward location of tire, a")
    if _v in (None, ''):
        parts.append("沿车辆纵轴 = 1.41")
    else:
        parts.append("沿车辆纵轴 = " + _one(_v))
    # Rearward location of tire, b：要填值或数据，取实例值或占位符
    _v = _get(values, "Rearward location of tire, b")
    if _v in (None, ''):
        parts.append("沿车辆纵轴 = 1.41")
    else:
        parts.append("沿车辆纵轴 = " + _one(_v))
    # Vehicle mass, m：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle mass, m")
    if _v in (None, ''):
        parts.append("质量 = 2016")
    else:
        parts.append("质量 = " + _one(_v))
    # Front tire cornering coefficient, Cy_f：要填值或数据，取实例值或占位符
    _v = _get(values, "Front tire cornering coefficient, Cy_f")
    if _v in (None, ''):
        parts.append("系数 = 25266")
    else:
        parts.append("系数 = " + _one(_v))
    # Rear tire cornering coefficient, Cy_r：要填值或数据，取实例值或占位符
    _v = _get(values, "Rear tire cornering coefficient, Cy_r")
    if _v in (None, ''):
        parts.append("系数 = 70933")
    else:
        parts.append("系数 = " + _one(_v))
    # Vehicle rotational inertia, I：要填值或数据，取实例值或占位符
    _v = _get(values, "Vehicle rotational inertia, I")
    if _v in (None, ''):
        parts.append("绕横摆轴的转动惯量 = 4013")
    else:
        parts.append("绕横摆轴的转动惯量 = " + _one(_v))
    # Nominal steering ratio, Ksteer：要填值或数据，取实例值或占位符
    _v = _get(values, "Nominal steering ratio, Ksteer")
    if _v in (None, ''):
        parts.append("转向比 = 18")
    else:
        parts.append("转向比 = " + _one(_v))
    # Tire wheel angle limit, theta：要填值或数据，取实例值或占位符
    _v = _get(values, "Tire wheel angle limit, theta")
    if _v in (None, ''):
        parts.append("角度限制 = 45*pi/180")
    else:
        parts.append("角度限制 = " + _one(_v))

