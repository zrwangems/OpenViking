# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Motor Control Blockset/Sensor Decoders/Hall_Speed_and_Position.md
"""块描述：Hall Speed and Position（Motor Control Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Hall Speed and Position"
TITLE = "Hall Speed and Position"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Motor Control Blockset/Sensor Decoders/Hall_Speed_and_Position.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Compute speed and estimate position of rotor by using Hall sensors"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Hall Speed and Position block computes the mechanical speed of the rotor by tracking changes in the Hall state."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("HallVal", "input", "Current Hall sensor output state scalar"),
    ("Cnt", "input", "External counter value scalar"),
    ("SpdCnt", "input", "Count at Hall state change scalar"),
    ("Dir", "input", "Rotor spin direction during current Hall state scalar"),
    ("SpdVal", "input", "Validity of current and previous Hall states and speed calculation scalar"),
    ("HallChng", "input", "Value of Hall state change flag scalar"),
    ("θ e", "output", "Electrical position of rotor scalar"),
    ("⍵ m", "output", "Mechanical speed of rotor scalar"),
    ("HallChngRst", "output", "Resets Hall state change flag to zero scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Block output", "Block output", "Select output ports", "choice", "Speed and position"),
    ("Counter size", "Counter size", "Size of external counter register 32", "choice", "bits"),
    ("Counter clock frequency (Hz)", "Counter clock frequency (Hz)", "Clock frequency of external counter", "value", "90e6"),
    ("Discrete step size (s)", "Discrete step size (s)", "Sample time after which block executes again", "value", "50e-6"),
    ("Number of pole pairs", "Number of pole pairs", "Number of pole pairs available in motor", "value", "8"),
    ("Minimum detectable speed (RPM)", "Minimum detectable speed (RPM)", "Minimum speed that block can detect", "value", "20"),
    ("Speed measurement interval", "Speed measurement interval", "Interval over which block measures speed Every 180", "choice", "Degrees"),
    ("Speed unit", "Speed unit", "Unit of rotor angular speed output", "choice", "Radians/sec"),
    ("Speed datatype", "Speed datatype", "Data type of rotor angular speed output", "choice", "single"),
    ("Expected hall sequence in positive direction", "Expected hall sequence in positive direction", "Sequence indicating positive direction", "choice", "ABC"),
    ("Sequence", "Sequence", "Custom sequence indicating positive direction", "value", "[5,4,6,2,3,1]"),
    ("Order of extrapolation of position", "Order of extrapolation of position", "Indicates precision in position computation 1st", "choice", "Order"),
    ("Position unit", "Position unit", "Unit of angular position output", "choice", "Radians"),
    ("Position datatype", "Position datatype", "Data type of angular position output", "choice", "single"),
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
    # Block output：选择量，按文档取值分支
    _v = _get(values, "Block output")
    if _v is None:
        parts.append("Select output ports = Speed and position")
    elif _same(_v, "Speed and position"):
        parts.append("Select output ports = Speed and position")
    elif _same(_v, "Speed"):
        parts.append("Select output ports = Speed")
    elif _same(_v, "Position"):
        parts.append("Select output ports = Position")
    else:
        parts.append("Select output ports = " + _one(_v))
    # Counter size：选择量，按文档取值分支
    _v = _get(values, "Counter size")
    if _v is None:
        parts.append("Size of external counter register 32 = bits")
    elif _same(_v, "bits"):
        parts.append("Size of external counter register 32 = bits")
    elif _same(_v, "8 bits"):
        parts.append("Size of external counter register 32 = 8 bits")
    elif _same(_v, "16 bits"):
        parts.append("Size of external counter register 32 = 16 bits")
    else:
        parts.append("Size of external counter register 32 = " + _one(_v))
    # Counter clock frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Counter clock frequency (Hz)")
    if _v in (None, ''):
        parts.append("Clock frequency of external counter = 90e6")
    else:
        parts.append("Clock frequency of external counter = " + _one(_v))
    # Discrete step size (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discrete step size (s)")
    if _v in (None, ''):
        parts.append("Sample time after which block executes again = 50e-6")
    else:
        parts.append("Sample time after which block executes again = " + _one(_v))
    # Number of pole pairs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pole pairs")
    if _v in (None, ''):
        parts.append("Number of pole pairs available in motor = 8")
    else:
        parts.append("Number of pole pairs available in motor = " + _one(_v))
    # Minimum detectable speed (RPM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum detectable speed (RPM)")
    if _v in (None, ''):
        parts.append("Minimum speed that block can detect = 20")
    else:
        parts.append("Minimum speed that block can detect = " + _one(_v))
    # Speed measurement interval：选择量，按文档取值分支
    _v = _get(values, "Speed measurement interval")
    if _v is None:
        parts.append("Interval over which block measures speed Every 180 = Degrees")
    elif _same(_v, "Degrees"):
        parts.append("Interval over which block measures speed Every 180 = Degrees")
    elif _same(_v, "Every 60 Degrees"):
        parts.append("Interval over which block measures speed Every 180 = Every 60 Degrees")
    else:
        parts.append("Interval over which block measures speed Every 180 = " + _one(_v))
    # Speed unit：选择量，按文档取值分支
    _v = _get(values, "Speed unit")
    if _v is None:
        parts.append("Unit of rotor angular speed output = Radians/sec")
    elif _same(_v, "Radians/sec"):
        parts.append("Unit of rotor angular speed output = Radians/sec")
    elif _same(_v, "Degrees/sec"):
        parts.append("Unit of rotor angular speed output = Degrees/sec")
    elif _same(_v, "RPM"):
        parts.append("Unit of rotor angular speed output = RPM")
    elif _same(_v, "Per unit"):
        parts.append("Unit of rotor angular speed output = Per unit")
    else:
        parts.append("Unit of rotor angular speed output = " + _one(_v))
    # Speed datatype：选择量，按文档取值分支
    _v = _get(values, "Speed datatype")
    if _v is None:
        parts.append("Data type of rotor angular speed output = single")
    elif _same(_v, "single"):
        parts.append("Data type of rotor angular speed output = single")
    elif _same(_v, "double"):
        parts.append("Data type of rotor angular speed output = double")
    elif _same(_v, "fixed point"):
        parts.append("Data type of rotor angular speed output = fixed point")
    else:
        parts.append("Data type of rotor angular speed output = " + _one(_v))
    # Expected hall sequence in positive direction：选择量，按文档取值分支
    _v = _get(values, "Expected hall sequence in positive direction")
    if _v is None:
        parts.append("Sequence indicating positive direction = ABC")
    elif _same(_v, "ABC"):
        parts.append("Sequence indicating positive direction = ABC")
    elif _same(_v, "CBA"):
        parts.append("Sequence indicating positive direction = CBA")
    elif _same(_v, "Custom sequence"):
        parts.append("Sequence indicating positive direction = Custom sequence")
    else:
        parts.append("Sequence indicating positive direction = " + _one(_v))
    # Sequence：要填值或数据，取实例值或占位符
    _v = _get(values, "Sequence")
    if _v in (None, ''):
        parts.append("Custom sequence indicating positive direction = [5,4,6,2,3,1]")
    else:
        parts.append("Custom sequence indicating positive direction = " + _one(_v))
    # Order of extrapolation of position：选择量，按文档取值分支
    _v = _get(values, "Order of extrapolation of position")
    if _v is None:
        parts.append("Indicates precision in position computation 1st = Order")
    elif _same(_v, "Order"):
        parts.append("Indicates precision in position computation 1st = Order")
    elif _same(_v, "2nd Order"):
        parts.append("Indicates precision in position computation 1st = 2nd Order")
    else:
        parts.append("Indicates precision in position computation 1st = " + _one(_v))
    # Position unit：选择量，按文档取值分支
    _v = _get(values, "Position unit")
    if _v is None:
        parts.append("Unit of angular position output = Radians")
    elif _same(_v, "Radians"):
        parts.append("Unit of angular position output = Radians")
    elif _same(_v, "Degrees"):
        parts.append("Unit of angular position output = Degrees")
    elif _same(_v, "Per unit"):
        parts.append("Unit of angular position output = Per unit")
    else:
        parts.append("Unit of angular position output = " + _one(_v))
    # Position datatype：选择量，按文档取值分支
    _v = _get(values, "Position datatype")
    if _v is None:
        parts.append("Data type of angular position output = single")
    elif _same(_v, "single"):
        parts.append("Data type of angular position output = single")
    elif _same(_v, "double"):
        parts.append("Data type of angular position output = double")
    elif _same(_v, "fixed point"):
        parts.append("Data type of angular position output = fixed point")
    else:
        parts.append("Data type of angular position output = " + _one(_v))

