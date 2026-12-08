# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset/Controls/Controllers/Sensorless_Six_Step_Commutation.md
"""块描述：Sensorless Six-Step Commutation（Motor Control Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Sensorless Six-Step Commutation"
TITLE = "Sensorless Six-Step Commutation"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset/Controls/Controllers/Sensorless_Six_Step_Commutation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Use six-step commutation to run a BLDC motor or PMSM using sensorless control"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Sensorless Six-Step Commutation block uses six-step commutation to run a Brushless DC Motor (BLDC) motor or Permanent Magnet Synchronous Motor (PMSM) using sensorless control."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("StartDir", "input", "Direction of motor rotation +1 | -1"),
    ("Vabc Meas", "input", "Measured motor terminal voltages vector"),
    ("Vdc Meas", "input", "Measured DC bus voltages vector"),
    ("Duty Ref", "input", "Reference duty cycle input scalar | [0,1]"),
    ("[T f,T d ]", "input", "Filter time delay and demagnetization time delay vector"),
    ("Enable", "input", "Enable or disable the block scalar"),
    ("Duty", "output", "Duty cycle for the six switches using six-step commutation pattern scalar"),
    ("ω m", "output", "Angular speed detected based on the BEMF (back EMF) zero cross detection scalar"),
    ("Info", "output", "Signal information for testing or debugging bus"),
    ("ComStatus", "output", "Indication that block is transitioning from open-loop to controlled six-step commutation logical"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Alignment", "Alignment", "Determine initial rotor position by checking rotor alignment", "toggle", "off"),
    ("Alignment -> Open-loop run", "Alignment -> Open-loop run", "Determine rotor position by starting the motor in open-loop", "toggle", "off"),
    ("Alignment -> Open-loop run -> Controlled commutation", "Alignment -> Open-loop run -> Controlled commutation", "Determine rotor position by running the motor in closed-loop", "choice", "on"),
    ("Number of motor pole pairs", "Number of motor pole pairs", "Number of motor pole pairs", "value", "4"),
    ("Discrete step size (s)", "Discrete step size (s)", "Sample time after which block executes again", "value", "50e-6"),
    ("Alignment duty cycle", "Alignment duty cycle", "Duty cycle of voltage to be applied between phases A and", "value", "B 0.3"),
    ("Alignment time", "Alignment time", "Duration to apply the voltage between phase A and", "value", "B 0.5"),
    ("Open-loop duty cycle (range: [0,1])", "Open-loop duty cycle (range: [0,1])", "Duty cycle of voltage to be applied to all three phases", "value", "0.4"),
    ("Target open-loop speed (RPM)", "Target open-loop speed (RPM)", "Target speed", "value", "(RPM) to be achieved to generate a sufficient back-EMF during open-loop run 800"),
    ("Ramp up time to reach target open-loop speed (s)", "Ramp up time to reach target open-loop speed (s)", "Ramp up time", "value", "(s) to achieve the RPM value specified for Target open-loop speed 0.7"),
    ("Open-loop speed to initiate transition to controlled commutation (RPM)", "Open-loop speed to initiate transition to controlled commutation (RPM)", "Speed at which the algorithm starts motor phase voltage acquisition process during open-loop phase", "value", "500"),
    ("Speed samples required to complete transition to controlled commutation", "Speed samples required to complete transition to controlled commutation", "Minimum number of speed samples to be considered before transitioning to controlled commutation phase", "value", "10"),
    ("Compensation for filter delay (Tf) and demagnetization time (Td)", "Compensation for filter delay (Tf) and demagnetization time (Td)", "Specify one of the two methods to define compensation for T f and T d", "choice", "Specify via dialog"),
    ("Time delay due to voltage sense filter, Tf (s)", "Time delay due to voltage sense filter, Tf (s)", "Time delay to compensate for delay due to a hardware or software filter used for voltage measurement", "value", "450e-6"),
    ("Demagnetization time, Td (s)", "Demagnetization time, Td (s)", "Time during which the demagnetization of winding is occurring and voltage signals need not be acquired", "value", "175e-6"),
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
        parts.append("Determine initial rotor position by checking rotor alignment = off")
    elif _on(_v):
        parts.append("Determine initial rotor position by checking rotor alignment = on")
    else:
        parts.append("Determine initial rotor position by checking rotor alignment = off")
    # Alignment -> Open-loop run：开关量，if/else 分支
    _v = _get(values, "Alignment -> Open-loop run")
    if _v is None:
        parts.append("Determine rotor position by starting the motor in open-loop = off")
    elif _on(_v):
        parts.append("Determine rotor position by starting the motor in open-loop = on")
    else:
        parts.append("Determine rotor position by starting the motor in open-loop = off")
    # Alignment -> Open-loop run -> Controlled commutation：选择量，按文档取值分支
    _v = _get(values, "Alignment -> Open-loop run -> Controlled commutation")
    if _v is None:
        parts.append("Determine rotor position by running the motor in closed-loop = on")
    elif _same(_v, "on"):
        parts.append("Determine rotor position by running the motor in closed-loop = on")
    elif _same(_v, "of"):
        parts.append("Determine rotor position by running the motor in closed-loop = of")
    else:
        parts.append("Determine rotor position by running the motor in closed-loop = " + _one(_v))
    # Number of motor pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of motor pole pairs")
    if _v in (None, ''):
        parts.append("Number of motor pole pairs = 4")
    else:
        parts.append("Number of motor pole pairs = " + _one(_v))
    # Discrete step size (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("Sample time after which block executes again = 50e-6")
    else:
        parts.append("Sample time after which block executes again = " + _one(_v))
    # Alignment duty cycle：要填值或数据，取实例值或占位符
    _v = _get(values, "Alignment duty cycle")
    if _v in (None, ''):
        parts.append("Duty cycle of voltage to be applied between phases A and = B 0.3")
    else:
        parts.append("Duty cycle of voltage to be applied between phases A and = " + _one(_v))
    # Alignment time：要填值或数据，取实例值或占位符
    _v = _get(values, "Alignment time")
    if _v in (None, ''):
        parts.append("Duration to apply the voltage between phase A and = B 0.5")
    else:
        parts.append("Duration to apply the voltage between phase A and = " + _one(_v))
    # Open-loop duty cycle (range: [0,1])：要填值或数据，取实例值或占位符
    _v = _get(values, "Open-loop duty cycle (range: [0,1])")
    if _v in (None, ''):
        parts.append("Duty cycle of voltage to be applied to all three phases = 0.4")
    else:
        parts.append("Duty cycle of voltage to be applied to all three phases = " + _one(_v))
    # Target open-loop speed (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target open-loop speed (RPM)")
    if _v in (None, ''):
        parts.append("Target speed = (RPM) to be achieved to generate a sufficient back-EMF during open-loop run 800")
    else:
        parts.append("Target speed = " + _one(_v))
    # Ramp up time to reach target open-loop speed (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Ramp up time to reach target open-loop speed (s)")
    if _v in (None, ''):
        parts.append("Ramp up time = (s) to achieve the RPM value specified for Target open-loop speed 0.7")
    else:
        parts.append("Ramp up time = " + _one(_v))
    # Open-loop speed to initiate transition to controlled commutation (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Open-loop speed to initiate transition to controlled commutation (RPM)")
    if _v in (None, ''):
        parts.append("Speed at which the algorithm starts motor phase voltage acquisition process during open-loop phase = 500")
    else:
        parts.append("Speed at which the algorithm starts motor phase voltage acquisition process during open-loop phase = " + _one(_v))
    # Speed samples required to complete transition to controlled commutation：要填值或数据，取实例值或占位符
    _v = _get(values, "Speed samples required to complete transition to controlled commutation")
    if _v in (None, ''):
        parts.append("Minimum number of speed samples to be considered before transitioning to controlled commutation phase = 10")
    else:
        parts.append("Minimum number of speed samples to be considered before transitioning to controlled commutation phase = " + _one(_v))
    # Compensation for filter delay (Tf) and demagnetization time (Td)：选择量，按文档取值分支
    _v = _get(values, "Compensation for filter delay (Tf) and demagnetization time (Td)")
    if _v is None:
        parts.append("Specify one of the two methods to define compensation for T f and T d = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Specify one of the two methods to define compensation for T f and T d = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Specify one of the two methods to define compensation for T f and T d = Input port")
    else:
        parts.append("Specify one of the two methods to define compensation for T f and T d = " + _one(_v))
    # Time delay due to voltage sense filter, Tf (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Time delay due to voltage sense filter, Tf (s)")
    if _v in (None, ''):
        parts.append("Time delay to compensate for delay due to a hardware or software filter used for voltage measurement = 450e-6")
    else:
        parts.append("Time delay to compensate for delay due to a hardware or software filter used for voltage measurement = " + _one(_v))
    # Demagnetization time, Td (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Demagnetization time, Td (s)")
    if _v in (None, ''):
        parts.append("Time during which the demagnetization of winding is occurring and voltage signals need not be acquired = 175e-6")
    else:
        parts.append("Time during which the demagnetization of winding is occurring and voltage signals need not be acquired = " + _one(_v))

