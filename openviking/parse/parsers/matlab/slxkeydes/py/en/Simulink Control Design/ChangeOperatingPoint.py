# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Simulink Control Design/Autotuning/Change_Operating_Points.md
"""块描述：ChangeOperatingPoint（Simulink Control Design，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "ChangeOperatingPoint"
TITLE = "Change Operating Points"
TOOLBOX = "Simulink Control Design"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Simulink Control Design/Autotuning/Change_Operating_Points.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "tSwitch between operating points during simulation"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Change Operating Points block lets you manage and switch operating points during simulation. You can use the block in one of these configurations: Import predefined operating data from workspace and switch between operating。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("systeminputs_in", "input", "System inputs array"),
    ("enable/disable", "input", "Enable and disable changing operating points scalar"),
    ("autotuning times", "input", "Time vector to start autotuning vector"),
    ("next OP", "input", "Next operating point scalar"),
    ("y", "input", "Plant output scalar | vector"),
    ("enable autotuning", "input", "Enable or disable autotuning scalar"),
    ("snapshot trigger", "input", "Snapshot trigger vector"),
    ("systeminputs_out", "output", "Operating point output bus"),
    ("start_stop", "output", "Signal to start and stop the autotuning scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Operating mode", "Operating mode", "Mode for operating point data", "choice", "Import operating points"),
    ("Input method", "Input method", "Input method for operating point data", "choice", "Manually edit table"),
    ("Number of inputs", "Number of inputs", "Number of model inputs", "value", "3"),
    ("Workspace", "Workspace", "Workspace to import operating point data", "choice", "Base workspace"),
    ("Data dictionary name", "Data dictionary name", "Data dictionary name", "choice", "myDataDictionary.sldd"),
    ("Operating point variable", "Operating point variable", "Name of operating point variable", "choice", "myOperatingPoint"),
    ("Snapshot mode", "Snapshot mode", "Operating point snapshot mode", "choice", "Time-based"),
    ("Snapshot times (sec)", "Snapshot times (sec)", "Simulation snapshot times", "value", "[0 1 2]"),
    ("Use external source", "Use external source", "Use input port for snapshot times", "toggle", "off"),
    ("Sample time (-1 for inherited)", "Sample time (-1 for inherited)", "Sample time", "value", "-1"),
    ("Operating point definitions", "Operating point definitions", "Operating point data multiple table entries", "value", None),
    ("Bus name", "Bus name", "Name of bus object", "choice", "scdPlantOPsBusObject"),
    ("Specify bus name", "Specify bus name", "Specify bus name", "toggle", "off"),
    ("Data Type", "Data Type", "Floating point precision", "choice", "Double"),
    ("Use block for autotuning", "Use block for autotuning", "Use block for PID autotuning workflow", "toggle", "on"),
    ("Method for starting autotuning", "Method for starting autotuning", "Method for starting autotuning", "value", None),
    ("Add enable/disable port for autotuning", "Add enable/disable port for autotuning", "Add enable/disable port for autotuning", "toggle", "off"),
    ("Autotuning time span (sec)", "Autotuning time span (sec)", "Autotuning experiment duration", "value", "10"),
    ("Number of samples to start autotuning after reaching steady-state", "Number of samples to start autotuning after reaching steady-state", "Delay to start autotuning", "value", "2"),
    ("Transition method", "Transition method", "Operating point transition method Internal time vector", "choice", "(from operating point table)"),
    ("Change operating point algorithm", "Change operating point algorithm", "Operating point transition algorithm", "choice", "Step"),
    ("Rising slew rate (/sec)", "Rising slew rate (/sec)", "Limit of derivative for increasing input", "value", "1"),
    ("Falling slew rate (/sec)", "Falling slew rate (/sec)", "Limit of derivative for decreasing input", "value", "-1"),
    ("Number of samples to transition after reaching steady-state", "Number of samples to transition after reaching steady-state", "Delay to transition operating points", "value", "2"),
    ("Number of samples to transition after completing autotuning", "Number of samples to transition after completing autotuning", "Delay to transition operating points", "value", "2"),
    ("Settling time upper bounds", "Settling time upper bounds", "Upper bound for settling time", "value", "[1.1 2.1 3.1]"),
    ("Settling time lower bounds", "Settling time lower bounds", "Lower bound for settling time", "value", "[0.9 1.9 2.9]"),
    ("Settling time interval", "Settling time interval", "Settling time interval", "value", "5"),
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
    # Operating mode：选择量，按文档取值分支
    _v = _get(values, "Operating mode")
    if _v is None:
        parts.append("Mode for operating point data = Import operating points")
    elif _same(_v, "Import operating points"):
        parts.append("Mode for operating point data = Import operating points")
    elif _same(_v, "Snapshot operating points"):
        parts.append("Mode for operating point data = Snapshot operating points")
    else:
        parts.append("Mode for operating point data = " + _one(_v))
    # Input method：选择量，按文档取值分支
    _v = _get(values, "Input method")
    if _v is None:
        parts.append("Input method for operating point data = Manually edit table")
    elif _same(_v, "Manually edit table"):
        parts.append("Input method for operating point data = Manually edit table")
    elif _same(_v, "Automatically fill Table"):
        parts.append("Input method for operating point data = Automatically fill Table")
    else:
        parts.append("Input method for operating point data = " + _one(_v))
    # Number of inputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of inputs")
    if _v in (None, ''):
        parts.append("Number of model inputs = 3")
    else:
        parts.append("Number of model inputs = " + _one(_v))
    # Workspace：选择量，按文档取值分支
    _v = _get(values, "Workspace")
    if _v is None:
        parts.append("Workspace to import operating point data = Base workspace")
    elif _same(_v, "Base workspace"):
        parts.append("Workspace to import operating point data = Base workspace")
    elif _same(_v, "Model workspace"):
        parts.append("Workspace to import operating point data = Model workspace")
    elif _same(_v, "Data dictionary"):
        parts.append("Workspace to import operating point data = Data dictionary")
    else:
        parts.append("Workspace to import operating point data = " + _one(_v))
    # Data dictionary name：选择量，按文档取值分支
    _v = _get(values, "Data dictionary name")
    if _v is None:
        parts.append("Data dictionary name = myDataDictionary.sldd")
    elif _same(_v, "myDataDictionary.sldd"):
        parts.append("Data dictionary name = myDataDictionary.sldd")
    elif _same(_v, "string"):
        parts.append("Data dictionary name = string")
    else:
        parts.append("Data dictionary name = " + _one(_v))
    # Operating point variable：选择量，按文档取值分支
    _v = _get(values, "Operating point variable")
    if _v is None:
        parts.append("Name of operating point variable = myOperatingPoint")
    elif _same(_v, "myOperatingPoint"):
        parts.append("Name of operating point variable = myOperatingPoint")
    elif _same(_v, "string"):
        parts.append("Name of operating point variable = string")
    else:
        parts.append("Name of operating point variable = " + _one(_v))
    # Snapshot mode：选择量，按文档取值分支
    _v = _get(values, "Snapshot mode")
    if _v is None:
        parts.append("Operating point snapshot mode = Time-based")
    elif _same(_v, "Time-based"):
        parts.append("Operating point snapshot mode = Time-based")
    elif _same(_v, "Event-based"):
        parts.append("Operating point snapshot mode = Event-based")
    else:
        parts.append("Operating point snapshot mode = " + _one(_v))
    # Snapshot times (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Snapshot times (sec)")
    if _v in (None, ''):
        parts.append("Simulation snapshot times = [0 1 2]")
    else:
        parts.append("Simulation snapshot times = " + _one(_v))
    # Use external source：开关量，if/else 分支
    _v = _get(values, "Use external source")
    if _v is None:
        parts.append("Use input port for snapshot times = off")
    elif _on(_v):
        parts.append("Use input port for snapshot times = on")
    else:
        parts.append("Use input port for snapshot times = off")
    # Sample time (-1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (-1 for inherited)")
    if _v in (None, ''):
        parts.append("Sample time = -1")
    else:
        parts.append("Sample time = " + _one(_v))
    # Operating point definitions：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating point definitions")
    if _v not in (None, ''):
        parts.append("Operating point data multiple table entries = " + _one(_v))
    # Bus name：选择量，按文档取值分支
    _v = _get(values, "Bus name")
    if _v is None:
        parts.append("Name of bus object = scdPlantOPsBusObject")
    elif _same(_v, "scdPlantOPsBusObject"):
        parts.append("Name of bus object = scdPlantOPsBusObject")
    elif _same(_v, "string"):
        parts.append("Name of bus object = string")
    else:
        parts.append("Name of bus object = " + _one(_v))
    # Specify bus name：开关量，if/else 分支
    _v = _get(values, "Specify bus name")
    if _v is None:
        parts.append("Specify bus name = off")
    elif _on(_v):
        parts.append("Specify bus name = on")
    else:
        parts.append("Specify bus name = off")
    # Data Type：选择量，按文档取值分支
    _v = _get(values, "Data Type")
    if _v is None:
        parts.append("Floating point precision = Double")
    elif _same(_v, "Double"):
        parts.append("Floating point precision = Double")
    elif _same(_v, "Single"):
        parts.append("Floating point precision = Single")
    else:
        parts.append("Floating point precision = " + _one(_v))
    # Use block for autotuning：开关量，if/else 分支
    _v = _get(values, "Use block for autotuning")
    if _v is None:
        parts.append("Use block for PID autotuning workflow = on")
    elif _on(_v):
        parts.append("Use block for PID autotuning workflow = on")
    else:
        parts.append("Use block for PID autotuning workflow = off")
    # Method for starting autotuning：要填值或数据，取实例值或占位符
    _v = _get(values, "Method for starting autotuning")
    if _v not in (None, ''):
        parts.append("Method for starting autotuning = " + _one(_v))
    # Add enable/disable port for autotuning：开关量，if/else 分支
    _v = _get(values, "Add enable/disable port for autotuning")
    if _v is None:
        parts.append("Add enable/disable port for autotuning = off")
    elif _on(_v):
        parts.append("Add enable/disable port for autotuning = on")
    else:
        parts.append("Add enable/disable port for autotuning = off")
    # Autotuning time span (sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Autotuning time span (sec)")
    if _v in (None, ''):
        parts.append("Autotuning experiment duration = 10")
    else:
        parts.append("Autotuning experiment duration = " + _one(_v))
    # Number of samples to start autotuning after reaching steady-state：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples to start autotuning after reaching steady-state")
    if _v in (None, ''):
        parts.append("Delay to start autotuning = 2")
    else:
        parts.append("Delay to start autotuning = " + _one(_v))
    # Transition method：选择量，按文档取值分支
    _v = _get(values, "Transition method")
    if _v is None:
        parts.append("Operating point transition method Internal time vector = (from operating point table)")
    elif _same(_v, "(from operating point table)"):
        parts.append("Operating point transition method Internal time vector = (from operating point table)")
    elif _same(_v, "Time after reaching steady-state"):
        parts.append("Operating point transition method Internal time vector = Time after reaching steady-state")
    elif _same(_v, "Time after completing autotuning"):
        parts.append("Operating point transition method Internal time vector = Time after completing autotuning")
    elif _same(_v, "External trigger"):
        parts.append("Operating point transition method Internal time vector = External trigger")
    else:
        parts.append("Operating point transition method Internal time vector = " + _one(_v))
    # Change operating point algorithm：选择量，按文档取值分支
    _v = _get(values, "Change operating point algorithm")
    if _v is None:
        parts.append("Operating point transition algorithm = Step")
    elif _same(_v, "Step"):
        parts.append("Operating point transition algorithm = Step")
    elif _same(_v, "Ramp"):
        parts.append("Operating point transition algorithm = Ramp")
    else:
        parts.append("Operating point transition algorithm = " + _one(_v))
    # Rising slew rate (/sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rising slew rate (/sec)")
    if _v in (None, ''):
        parts.append("Limit of derivative for increasing input = 1")
    else:
        parts.append("Limit of derivative for increasing input = " + _one(_v))
    # Falling slew rate (/sec)：要填值或数据，取实例值或占位符
    _v = _get(values, "Falling slew rate (/sec)")
    if _v in (None, ''):
        parts.append("Limit of derivative for decreasing input = -1")
    else:
        parts.append("Limit of derivative for decreasing input = " + _one(_v))
    # Number of samples to transition after reaching steady-state：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples to transition after reaching steady-state")
    if _v in (None, ''):
        parts.append("Delay to transition operating points = 2")
    else:
        parts.append("Delay to transition operating points = " + _one(_v))
    # Number of samples to transition after completing autotuning：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples to transition after completing autotuning")
    if _v in (None, ''):
        parts.append("Delay to transition operating points = 2")
    else:
        parts.append("Delay to transition operating points = " + _one(_v))
    # Settling time upper bounds：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time upper bounds")
    if _v in (None, ''):
        parts.append("Upper bound for settling time = [1.1 2.1 3.1]")
    else:
        parts.append("Upper bound for settling time = " + _one(_v))
    # Settling time lower bounds：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time lower bounds")
    if _v in (None, ''):
        parts.append("Lower bound for settling time = [0.9 1.9 2.9]")
    else:
        parts.append("Lower bound for settling time = " + _one(_v))
    # Settling time interval：要填值或数据，取实例值或占位符
    _v = _get(values, "Settling time interval")
    if _v in (None, ''):
        parts.append("Settling time interval = 5")
    else:
        parts.append("Settling time interval = " + _one(_v))

