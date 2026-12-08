# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Controls/Controllers/Sensorless_Six_Step_Commutation.md
"""块描述：Sensorless Six-Step Commutation（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Sensorless Six-Step Commutation"
TITLE = "Sensorless Six-Step Commutation"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Controls/Controllers/Sensorless_Six_Step_Commutation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用六步换相通过无传感器控制运行 BLDC 电机或 PMSM"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Sensorless Six-Step Commutation 模块使用六步换相，通过无传感器控制来运行无刷直流 (BLDC) 电机或永磁同步电机 (PMSM)。 该模块使用 VabcMeas（测得的端子电压）和 VdcMeas（直流母线电压）输入，为逆变器的六个开关生成占空比。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("StartDir", "input", "电机旋转方向 +1 | -1"),
    ("Vabc Meas", "input", "测得的电机端子电压 vector"),
    ("Vdc Meas", "input", "测得的直流母线电压 vector"),
    ("Duty Ref", "input", "参考占空比输入 scalar | [0,1]"),
    ("[T f,T d ]", "input", "滤波器时间延迟和退磁时间延迟 vector"),
    ("Enable", "input", "启用或禁用该模块 scalar"),
    ("Duty", "output", "使用六步换相模式的六个开关的占空比 scalar"),
    ("ω m", "output", "基于 BEMF（反电动势）过零检测检测到的角速度 scalar"),
    ("Info", "output", "用于测试或调试的信号信息 bus"),
    ("ComStatus", "output", "指示模块正从开环切换到受控六步换相 logical"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Alignment", "Alignment", "通过检查转子对齐来确定初始转子位置", "toggle", "off"),
    ("Alignment -> Open-loop run", "Alignment -> Open-loop run", "通过以开环方式启动电机来确定转子位置", "toggle", "off"),
    ("Alignment -> Open-loop run -> Controlled commutation", "Alignment -> Open-loop run -> Controlled commutation", "通过以闭环方式运行电机来确定转子位置", "choice", "on"),
    ("Number of motor pole pairs", "Number of motor pole pairs", "电机极对数", "value", "4"),
    ("Discrete step size (s)", "Discrete step size (s)", "模块再次执行所经过的采样时间", "value", "50e-6"),
    ("Alignment duty cycle", "Alignment duty cycle", "要施加在 A 相和", "value", "B 0.3"),
    ("Alignment time", "Alignment time", "在 A 相和", "value", "B 0.5"),
    ("Open-loop duty cycle (range: [0,1])", "Open-loop duty cycle (range: [0,1])", "要施加到全部三相的电压占空比", "value", "0.4"),
    ("Target open-loop speed (RPM)", "Target open-loop speed (RPM)", "开环运行期间为生成足够反电动势而要达到的目标速度（RPM）", "value", "(RPM) to be achieved to generate a sufficient back-EMF during open-loop run 800"),
    ("Ramp up time to reach target open-loop speed (s)", "Ramp up time to reach target open-loop speed (s)", "达到 Target open-loop speed 指定", "value", "(s) to achieve the RPM value specified for Target open-loop speed 0.7"),
    ("Open-loop speed to initiate transition to controlled commutation (RPM)", "Open-loop speed to initiate transition to controlled commutation (RPM)", "开环阶段中算法启动电机相电压采集过程时的速度", "value", "500"),
    ("Speed samples required to complete transition to controlled commutation", "Speed samples required to complete transition to controlled commutation", "切换到受控换相阶段之前要考虑的最小速度样本数", "value", "10"),
    ("Compensation for filter delay (Tf) and demagnetization time (Td)", "Compensation for filter delay (Tf) and demagnetization time (Td)", "指定用于定义 T f 和 T d 补偿的两种方法之一", "choice", "Specify via dialog"),
    ("Time delay due to voltage sense filter, Tf (s)", "Time delay due to voltage sense filter, Tf (s)", "用于补偿由电压测量所用硬件或软件滤波器引起的延迟的时间延迟", "value", "450e-6"),
    ("Demagnetization time, Td (s)", "Demagnetization time, Td (s)", "绕组正在进行退磁且无需采集电压信号的时间", "value", "175e-6"),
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
    # Alignment：开关量，if/else 分支
    _v = _get(values, "Alignment")
    if _v is None:
        parts.append("通过检查转子对齐来确定初始转子位置 = 关")
    elif _on(_v):
        parts.append("通过检查转子对齐来确定初始转子位置 = 开")
    else:
        parts.append("通过检查转子对齐来确定初始转子位置 = 关")
    # Alignment -> Open-loop run：开关量，if/else 分支
    _v = _get(values, "Alignment -> Open-loop run")
    if _v is None:
        parts.append("通过以开环方式启动电机来确定转子位置 = 关")
    elif _on(_v):
        parts.append("通过以开环方式启动电机来确定转子位置 = 开")
    else:
        parts.append("通过以开环方式启动电机来确定转子位置 = 关")
    # Alignment -> Open-loop run -> Controlled commutation：选择量，按文档取值分支
    _v = _get(values, "Alignment -> Open-loop run -> Controlled commutation")
    if _v is None:
        parts.append("通过以闭环方式运行电机来确定转子位置 = on")
    elif _same(_v, "on"):
        parts.append("通过以闭环方式运行电机来确定转子位置 = on")
    elif _same(_v, "of"):
        parts.append("通过以闭环方式运行电机来确定转子位置 = of")
    else:
        parts.append("通过以闭环方式运行电机来确定转子位置 = " + _one(_v))
    # Number of motor pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of motor pole pairs")
    if _v in (None, ''):
        parts.append("电机极对数 = 4")
    else:
        parts.append("电机极对数 = " + _one(_v))
    # Discrete step size (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("模块再次执行所经过的采样时间 = 50e-6")
    else:
        parts.append("模块再次执行所经过的采样时间 = " + _one(_v))
    # Alignment duty cycle：要填值或数据，取实例值或占位符
    _v = _get(values, "Alignment duty cycle")
    if _v in (None, ''):
        parts.append("要施加在 A 相和 = B 相之间的电压占空比 0.3")
    else:
        parts.append("要施加在 A 相和 = " + _one(_v))
    # Alignment time：要填值或数据，取实例值或占位符
    _v = _get(values, "Alignment time")
    if _v in (None, ''):
        parts.append("在 A 相和 = B 相之间施加电压的持续时间 0.5")
    else:
        parts.append("在 A 相和 = " + _one(_v))
    # Open-loop duty cycle (range: [0,1])：要填值或数据，取实例值或占位符
    _v = _get(values, "Open-loop duty cycle (range: [0,1])")
    if _v in (None, ''):
        parts.append("要施加到全部三相的电压占空比 = 0.4")
    else:
        parts.append("要施加到全部三相的电压占空比 = " + _one(_v))
    # Target open-loop speed (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target open-loop speed (RPM)")
    if _v in (None, ''):
        parts.append("开环运行期间为生成足够反电动势而要达到的目标速度（RPM） = 800")
    else:
        parts.append("开环运行期间为生成足够反电动势而要达到的目标速度（RPM） = " + _one(_v))
    # Ramp up time to reach target open-loop speed (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Ramp up time to reach target open-loop speed (s)")
    if _v in (None, ''):
        parts.append("达到 Target open-loop speed 指定 = RPM 值所需的斜坡上升时间（s） 0.7")
    else:
        parts.append("达到 Target open-loop speed 指定 = " + _one(_v))
    # Open-loop speed to initiate transition to controlled commutation (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Open-loop speed to initiate transition to controlled commutation (RPM)")
    if _v in (None, ''):
        parts.append("开环阶段中算法启动电机相电压采集过程时的速度 = 500")
    else:
        parts.append("开环阶段中算法启动电机相电压采集过程时的速度 = " + _one(_v))
    # Speed samples required to complete transition to controlled commutation：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed samples required to complete transition to controlled commutation")
    if _v in (None, ''):
        parts.append("切换到受控换相阶段之前要考虑的最小速度样本数 = 10")
    else:
        parts.append("切换到受控换相阶段之前要考虑的最小速度样本数 = " + _one(_v))
    # Compensation for filter delay (Tf) and demagnetization time (Td)：选择量，按文档取值分支
    _v = _get(values, "Compensation for filter delay (Tf) and demagnetization time (Td)")
    if _v is None:
        parts.append("指定用于定义 T f 和 T d 补偿的两种方法之一 = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("指定用于定义 T f 和 T d 补偿的两种方法之一 = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("指定用于定义 T f 和 T d 补偿的两种方法之一 = Input port")
    else:
        parts.append("指定用于定义 T f 和 T d 补偿的两种方法之一 = " + _one(_v))
    # Time delay due to voltage sense filter, Tf (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time delay due to voltage sense filter, Tf (s)")
    if _v in (None, ''):
        parts.append("用于补偿由电压测量所用硬件或软件滤波器引起的延迟的时间延迟 = 450e-6")
    else:
        parts.append("用于补偿由电压测量所用硬件或软件滤波器引起的延迟的时间延迟 = " + _one(_v))
    # Demagnetization time, Td (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Demagnetization time, Td (s)")
    if _v in (None, ''):
        parts.append("绕组正在进行退磁且无需采集电压信号的时间 = 175e-6")
    else:
        parts.append("绕组正在进行退磁且无需采集电压信号的时间 = " + _one(_v))

