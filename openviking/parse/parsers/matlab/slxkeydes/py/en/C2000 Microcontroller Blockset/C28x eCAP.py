# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/C2000 Microcontroller Blockset/C2802x/eCAP.md
"""块描述：C28x eCAP（C2000 Microcontroller Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "C28x eCAP"
TITLE = "eCAP"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/C2802x/eCAP.md",
    "C2000 Microcontroller Blockset/C2803x/eCAP.md",
    "C2000 Microcontroller Blockset/C2805x/eCAP.md",
    "C2000 Microcontroller Blockset/C2806x/eCAP.md",
    "C2000 Microcontroller Blockset/C280x/eCAP.md",
    "C2000 Microcontroller Blockset/C2833x/eCAP.md",
    "C2000 Microcontroller Blockset/C2834x/eCAP.md",
    "C2000 Microcontroller Blockset/F280013x/eCAP.md",
    "C2000 Microcontroller Blockset/F280015x/eCAP.md",
    "C2000 Microcontroller Blockset/F28002x/eCAP.md",
    "C2000 Microcontroller Blockset/F28003x/eCAP.md",
    "C2000 Microcontroller Blockset/F28004x/eCAP.md",
    "C2000 Microcontroller Blockset/F2807x/eCAP.md",
    "C2000 Microcontroller Blockset/F2837xD/eCAP.md",
    "C2000 Microcontroller Blockset/F2837xS/eCAP.md",
    "C2000 Microcontroller Blockset/F28p55x/eCAP.md",
    "C2000 Microcontroller Blockset/F28p65x/eCAP.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/eCAP.md",
    "C2000 Microcontroller Blockset/F28M35x/C28x/eCAP.md",
    "C2000 Microcontroller Blockset/F28M36x/C28x/eCAP.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Receive and log transitions on capture input pin or configure auxiliary pulse width modulator"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The eCAP block captures the timing of important external events, such as Hall sensor signals in speed measurements of rotating machinery."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("SI", "input", "Synchronization input from software scalar"),
    ("RA", "input", "One-Shot capture sequence scalar"),
    ("T", "input", "APWM period scalar"),
    ("W", "input", "APWM width scalar"),
    ("TS", "output", "Output timestamps of capture events vector"),
    ("CF", "output", "Status of capture event vector"),
    ("OF", "output", "Status of overflow scalar"),
    ("Scale factor", "output", "Scale factor of HRCLK cycles scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Operating mode", "Operating mode", "Select eCAP or", "choice", "APWM mode eCAP"),
    ("eCAPx pin", "eCAPx pin", "Select capture unit pin", "value", "eCAP1"),
    ("Counter phase offset value (0 ~ 4294967295)", "Counter phase offset value (0 ~ 4294967295)", "Time base for event captures", "value", "0"),
    ("Enable counter Sync-In mode", "Enable counter Sync-In mode", "Enable TSCTR counter to load from CTRPHS register", "toggle", "off"),
    ("Enable software-forced counter synchronizing input", "Enable software-forced counter synchronizing input", "Synchronize one or more eCAP time bases", "toggle", "off"),
    ("Sync output selection", "Sync output selection", "Synchronize eCAP counter with other eCAP counters", "choice", "Disabled"),
    ("Sample time", "Sample time", "Frequency at which block reads input pin value 0.001", "value", None),
    ("Event prescaler (integer from 0 to 31)", "Event prescaler (integer from 0 to 31)", "Prescales input signal in multiples of 2", "value", "0"),
    ("Enable high resolution capture", "Enable high resolution capture", "Select to enable high resolution capture or HRCAP mode", "toggle", "off"),
    ("Enable continuous calibration mode", "Enable continuous calibration mode", "Select to enable continuous calibration mode", "toggle", "off"),
    ("Calibration period in seconds", "Calibration period in seconds", "Specify calibration period", "choice", "0.0016"),
    ("Select mode control", "Select mode control", "Mode of capture", "choice", "Continuous"),
    ("Enable One-Shot rearming control via input port", "Enable One-Shot rearming control via input port", "Re-arms a One-Shot capture sequence", "toggle", "off"),
    ("Stop value after", "Stop value after", "Number of capture events after which capture stops Capture", "choice", "Event 1"),
    ("Enable reset counter after capture event # time-stamp", "Enable reset counter after capture event # time-stamp", "Resets counter after capture event", "toggle", "off"),
    ("Select capture event # polarity", "Select capture event # polarity", "Start capture event on rising edge or falling edge Rising", "choice", "Edge"),
    ("Output type", "Output type", "Select output type for eCAP", "choice", "HRCLK/SYSCLK cycles"),
    ("Time-Stamp counter data type", "Time-Stamp counter data type", "Data type of counter", "value", "uint32"),
    ("Enable capture event status flag output", "Enable capture event status flag output", "Output capture event status", "toggle", "off"),
    ("Capture flag data type", "Capture flag data type", "Data type of output port", "value", "CF uint32"),
    ("Enable overflow status flag output", "Enable overflow status flag output", "Output status of elements of FIFO buffer", "toggle", "off"),
    ("Overflow flag data type", "Overflow flag data type", "Data type of output port", "value", "OF uint32"),
    ("Waveform period units", "Waveform period units", "Units for measuring waveform period", "choice", "Seconds"),
    ("Waveform period source", "Waveform period source", "Source from which waveform period value is obtained", "choice", "Specify via dialog"),
    ("Waveform period", "Waveform period", "Period of PWM waveform 0.001", "value", None),
    ("Duty cycle units", "Duty cycle units", "Units for measuring duty cycle", "choice", "Percentages"),
    ("Duty cycle source", "Duty cycle source", "Source from which duty cycle for PWM waveform is obtained", "choice", "Specify via dialog"),
    ("Duty cycle", "Duty cycle", "Ratio of PWM waveform pulse duration to PWM waveform period 50", "value", None),
    ("Output polarity select", "Output polarity select", "Set active level for output Active", "choice", "High"),
    ("Post interrupt on capture event #", "Post interrupt on capture event #", "Set interrupt source to capture event", "toggle", "off"),
    ("Post interrupt on counter overflow", "Post interrupt on counter overflow", "Trigger interrupt on counter overflow", "toggle", "off"),
    ("Post interrupt on counter equal period match", "Post interrupt on counter equal period match", "Post interrupt when counter equals period register", "toggle", "off"),
    ("Post interrupt on counter equal compare match", "Post interrupt on counter equal compare match", "Post interrupt when counter equals compare register", "toggle", "off"),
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
        parts.append("Select eCAP or = APWM mode eCAP")
    elif _same(_v, "APWM mode eCAP"):
        parts.append("Select eCAP or = APWM mode eCAP")
    elif _same(_v, "APWM"):
        parts.append("Select eCAP or = APWM")
    else:
        parts.append("Select eCAP or = " + _one(_v))
    # eCAPx pin：要填值或数据，取实例值或占位符
    _v = _get(values, "eCAPx pin")
    if _v in (None, ''):
        parts.append("Select capture unit pin = eCAP1")
    else:
        parts.append("Select capture unit pin = " + _one(_v))
    # Counter phase offset value (0 ~ 4294967295)：要填值或数据，取实例值或占位符
    _v = _get(values, "Counter phase offset value (0 ~ 4294967295)")
    if _v in (None, ''):
        parts.append("Time base for event captures = 0")
    else:
        parts.append("Time base for event captures = " + _one(_v))
    # Enable counter Sync-In mode：开关量，if/else 分支
    _v = _get(values, "Enable counter Sync-In mode")
    if _v is None:
        parts.append("Enable TSCTR counter to load from CTRPHS register = off")
    elif _on(_v):
        parts.append("Enable TSCTR counter to load from CTRPHS register = on")
    else:
        parts.append("Enable TSCTR counter to load from CTRPHS register = off")
    # Enable software-forced counter synchronizing input：开关量，if/else 分支
    _v = _get(values, "Enable software-forced counter synchronizing input")
    if _v is None:
        parts.append("Synchronize one or more eCAP time bases = off")
    elif _on(_v):
        parts.append("Synchronize one or more eCAP time bases = on")
    else:
        parts.append("Synchronize one or more eCAP time bases = off")
    # Sync output selection：选择量，按文档取值分支
    _v = _get(values, "Sync output selection")
    if _v is None:
        parts.append("Synchronize eCAP counter with other eCAP counters = Disabled")
    elif _same(_v, "Disabled"):
        parts.append("Synchronize eCAP counter with other eCAP counters = Disabled")
    elif _same(_v, "Pass through"):
        parts.append("Synchronize eCAP counter with other eCAP counters = Pass through")
    elif _same(_v, "CTR=PRD"):
        parts.append("Synchronize eCAP counter with other eCAP counters = CTR=PRD")
    else:
        parts.append("Synchronize eCAP counter with other eCAP counters = " + _one(_v))
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v not in (None, ''):
        parts.append("Frequency at which block reads input pin value 0.001 = " + _one(_v))
    # Event prescaler (integer from 0 to 31)：要填值或数据，取实例值或占位符
    _v = _get(values, "Event prescaler (integer from 0 to 31)")
    if _v in (None, ''):
        parts.append("Prescales input signal in multiples of 2 = 0")
    else:
        parts.append("Prescales input signal in multiples of 2 = " + _one(_v))
    # Enable high resolution capture：开关量，if/else 分支
    _v = _get(values, "Enable high resolution capture")
    if _v is None:
        parts.append("Select to enable high resolution capture or HRCAP mode = off")
    elif _on(_v):
        parts.append("Select to enable high resolution capture or HRCAP mode = on")
    else:
        parts.append("Select to enable high resolution capture or HRCAP mode = off")
    # Enable continuous calibration mode：开关量，if/else 分支
    _v = _get(values, "Enable continuous calibration mode")
    if _v is None:
        parts.append("Select to enable continuous calibration mode = off")
    elif _on(_v):
        parts.append("Select to enable continuous calibration mode = on")
    else:
        parts.append("Select to enable continuous calibration mode = off")
    # Calibration period in seconds：选择量，按文档取值分支
    _v = _get(values, "Calibration period in seconds")
    if _v is None:
        parts.append("Specify calibration period = 0.0016")
    elif _same(_v, "0.0016"):
        parts.append("Specify calibration period = 0.0016")
    elif _same(_v, "on"):
        parts.append("Specify calibration period = on")
    else:
        parts.append("Specify calibration period = " + _one(_v))
    # Select mode control：选择量，按文档取值分支
    _v = _get(values, "Select mode control")
    if _v is None:
        parts.append("Mode of capture = Continuous")
    elif _same(_v, "Continuous"):
        parts.append("Mode of capture = Continuous")
    elif _same(_v, "One-Shot"):
        parts.append("Mode of capture = One-Shot")
    else:
        parts.append("Mode of capture = " + _one(_v))
    # Enable One-Shot rearming control via input port：开关量，if/else 分支
    _v = _get(values, "Enable One-Shot rearming control via input port")
    if _v is None:
        parts.append("Re-arms a One-Shot capture sequence = off")
    elif _on(_v):
        parts.append("Re-arms a One-Shot capture sequence = on")
    else:
        parts.append("Re-arms a One-Shot capture sequence = off")
    # Stop value after：选择量，按文档取值分支
    _v = _get(values, "Stop value after")
    if _v is None:
        parts.append("Number of capture events after which capture stops Capture = Event 1")
    elif _same(_v, "Event 1"):
        parts.append("Number of capture events after which capture stops Capture = Event 1")
    elif _same(_v, "Capture Event 2"):
        parts.append("Number of capture events after which capture stops Capture = Capture Event 2")
    elif _same(_v, "Capture Event 3"):
        parts.append("Number of capture events after which capture stops Capture = Capture Event 3")
    elif _same(_v, "Capture Event 4"):
        parts.append("Number of capture events after which capture stops Capture = Capture Event 4")
    else:
        parts.append("Number of capture events after which capture stops Capture = " + _one(_v))
    # Enable reset counter after capture event # time-stamp：开关量，if/else 分支
    _v = _get(values, "Enable reset counter after capture event # time-stamp")
    if _v is None:
        parts.append("Resets counter after capture event = off")
    elif _on(_v):
        parts.append("Resets counter after capture event = on")
    else:
        parts.append("Resets counter after capture event = off")
    # Select capture event # polarity：选择量，按文档取值分支
    _v = _get(values, "Select capture event # polarity")
    if _v is None:
        parts.append("Start capture event on rising edge or falling edge Rising = Edge")
    elif _same(_v, "Edge"):
        parts.append("Start capture event on rising edge or falling edge Rising = Edge")
    elif _same(_v, "Falling Edge"):
        parts.append("Start capture event on rising edge or falling edge Rising = Falling Edge")
    else:
        parts.append("Start capture event on rising edge or falling edge Rising = " + _one(_v))
    # Output type：选择量，按文档取值分支
    _v = _get(values, "Output type")
    if _v is None:
        parts.append("Select output type for eCAP = HRCLK/SYSCLK cycles")
    elif _same(_v, "HRCLK/SYSCLK cycles"):
        parts.append("Select output type for eCAP = HRCLK/SYSCLK cycles")
    elif _same(_v, "Microseconds"):
        parts.append("Select output type for eCAP = Microseconds")
    else:
        parts.append("Select output type for eCAP = " + _one(_v))
    # Time-Stamp counter data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Time-Stamp counter data type")
    if _v in (None, ''):
        parts.append("Data type of counter = uint32")
    else:
        parts.append("Data type of counter = " + _one(_v))
    # Enable capture event status flag output：开关量，if/else 分支
    _v = _get(values, "Enable capture event status flag output")
    if _v is None:
        parts.append("Output capture event status = off")
    elif _on(_v):
        parts.append("Output capture event status = on")
    else:
        parts.append("Output capture event status = off")
    # Capture flag data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Capture flag data type")
    if _v in (None, ''):
        parts.append("Data type of output port = CF uint32")
    else:
        parts.append("Data type of output port = " + _one(_v))
    # Enable overflow status flag output：开关量，if/else 分支
    _v = _get(values, "Enable overflow status flag output")
    if _v is None:
        parts.append("Output status of elements of FIFO buffer = off")
    elif _on(_v):
        parts.append("Output status of elements of FIFO buffer = on")
    else:
        parts.append("Output status of elements of FIFO buffer = off")
    # Overflow flag data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Overflow flag data type")
    if _v in (None, ''):
        parts.append("Data type of output port = OF uint32")
    else:
        parts.append("Data type of output port = " + _one(_v))
    # Waveform period units：选择量，按文档取值分支
    _v = _get(values, "Waveform period units")
    if _v is None:
        parts.append("Units for measuring waveform period = Seconds")
    elif _same(_v, "Seconds"):
        parts.append("Units for measuring waveform period = Seconds")
    elif _same(_v, "Clock cycles"):
        parts.append("Units for measuring waveform period = Clock cycles")
    else:
        parts.append("Units for measuring waveform period = " + _one(_v))
    # Waveform period source：选择量，按文档取值分支
    _v = _get(values, "Waveform period source")
    if _v is None:
        parts.append("Source from which waveform period value is obtained = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Source from which waveform period value is obtained = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Source from which waveform period value is obtained = Input port")
    else:
        parts.append("Source from which waveform period value is obtained = " + _one(_v))
    # Waveform period：要填值或数据，取实例值或占位符
    _v = _get(values, "Waveform period")
    if _v not in (None, ''):
        parts.append("Period of PWM waveform 0.001 = " + _one(_v))
    # Duty cycle units：选择量，按文档取值分支
    _v = _get(values, "Duty cycle units")
    if _v is None:
        parts.append("Units for measuring duty cycle = Percentages")
    elif _same(_v, "Percentages"):
        parts.append("Units for measuring duty cycle = Percentages")
    elif _same(_v, "Clock cycles"):
        parts.append("Units for measuring duty cycle = Clock cycles")
    else:
        parts.append("Units for measuring duty cycle = " + _one(_v))
    # Duty cycle source：选择量，按文档取值分支
    _v = _get(values, "Duty cycle source")
    if _v is None:
        parts.append("Source from which duty cycle for PWM waveform is obtained = Specify via dialog")
    elif _same(_v, "Specify via dialog"):
        parts.append("Source from which duty cycle for PWM waveform is obtained = Specify via dialog")
    elif _same(_v, "Input port"):
        parts.append("Source from which duty cycle for PWM waveform is obtained = Input port")
    else:
        parts.append("Source from which duty cycle for PWM waveform is obtained = " + _one(_v))
    # Duty cycle：要填值或数据，取实例值或占位符
    _v = _get(values, "Duty cycle")
    if _v not in (None, ''):
        parts.append("Ratio of PWM waveform pulse duration to PWM waveform period 50 = " + _one(_v))
    # Output polarity select：选择量，按文档取值分支
    _v = _get(values, "Output polarity select")
    if _v is None:
        parts.append("Set active level for output Active = High")
    elif _same(_v, "High"):
        parts.append("Set active level for output Active = High")
    elif _same(_v, "Active Low"):
        parts.append("Set active level for output Active = Active Low")
    else:
        parts.append("Set active level for output Active = " + _one(_v))
    # Post interrupt on capture event #：开关量，if/else 分支
    _v = _get(values, "Post interrupt on capture event #")
    if _v is None:
        parts.append("Set interrupt source to capture event = off")
    elif _on(_v):
        parts.append("Set interrupt source to capture event = on")
    else:
        parts.append("Set interrupt source to capture event = off")
    # Post interrupt on counter overflow：开关量，if/else 分支
    _v = _get(values, "Post interrupt on counter overflow")
    if _v is None:
        parts.append("Trigger interrupt on counter overflow = off")
    elif _on(_v):
        parts.append("Trigger interrupt on counter overflow = on")
    else:
        parts.append("Trigger interrupt on counter overflow = off")
    # Post interrupt on counter equal period match：开关量，if/else 分支
    _v = _get(values, "Post interrupt on counter equal period match")
    if _v is None:
        parts.append("Post interrupt when counter equals period register = off")
    elif _on(_v):
        parts.append("Post interrupt when counter equals period register = on")
    else:
        parts.append("Post interrupt when counter equals period register = off")
    # Post interrupt on counter equal compare match：开关量，if/else 分支
    _v = _get(values, "Post interrupt on counter equal compare match")
    if _v is None:
        parts.append("Post interrupt when counter equals compare register = off")
    elif _on(_v):
        parts.append("Post interrupt when counter equals compare register = on")
    else:
        parts.append("Post interrupt when counter equals compare register = off")

