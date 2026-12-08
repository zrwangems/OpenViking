# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/RF Blockset/Idealized Baseband/Amplifier.md
"""块描述：rf.Amplifier（RF Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "rf.Amplifier"
TITLE = "Amplifier"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "RF Blockset/Idealized Baseband/Amplifier.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Complex baseband model of amplifier with noise and nonlinearities"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Amplifier block generates a complex baseband model of an amplifier with thermal noise. This block provides four nonlinearity models and three options to specify noise representation."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "Input baseband signal real scalar | real column | complex scalar | complex column"),
    ("Port_1", "output", "Output baseband signal real scalar | real column | complex scalar | complex column"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Model", "Model", "Amplifier nonlinearity model", "choice", "cubic"),
    ("Linear power gain (dB)", "Linear power gain (dB)", "Linear gain of amplifier", "value", "0"),
    ("Type of Non-Linearity", "Type of Non-Linearity", "Third - order nonlinearity type", "choice", "OIP3"),
    ("IIP3 (dBm)", "IIP3 (dBm)", "Input third-order intercept point", "value", "Inf"),
    ("OIP3 (dBm)", "OIP3 (dBm)", "Output third-order intercept point", "value", "Inf"),
    ("IP1dB (dBm)", "IP1dB (dBm)", "Input 1 dB compression point", "value", "Inf"),
    ("OP1dB (dBm)", "OP1dB (dBm)", "Output 1 dB compression point", "value", "Inf"),
    ("IPsat (dBm)", "IPsat (dBm)", "Input saturation point", "value", "Inf"),
    ("OPsat (dBm)", "OPsat (dBm)", "Output saturation point", "value", "Inf"),
    ("Simulate using", "Simulate using", "Specify type of simulation to run", "choice", "Code generation"),
    ("Plot power characteristics", "Plot power characteristics", "Plot power characteristics button", "action", None),
    ("Lookup table (Pin(dBm), Pout(dBm), deg)", "Lookup table (Pin(dBm), Pout(dBm), deg)", "Lookup table", "value", "[ -25, 5, -1; -10, 20, -2; 0, 27, 5; 5, 28, 12 ]"),
    ("Output saturation level (V)", "Output saturation level (V)", "Output saturation level", "value", "1"),
    ("Magnitude smoothness factor", "Magnitude smoothness factor", "Magnitude smoothness factor", "value", "2"),
    ("Phase gain (rad)", "Phase gain (rad)", "Phase gain", "value", "-0.45"),
    ("Phase saturation", "Phase saturation", "Phase saturation", "value", "0.88"),
    ("Phase smoothness factor", "Phase smoothness factor", "Phase smoothness factor", "value", "[3.43, 3.43]"),
    ("Input scaling (dB)", "Input scaling (dB)", "Scaling factor for input signal level", "value", "0"),
    ("AM / AM parameters [alpha beta]", "AM / AM parameters [alpha beta]", "AM/AM conversion parameters", "value", "[ 2.1587, 1.1517 ]"),
    ("AM / PM parameters [alpha beta]", "AM / PM parameters [alpha beta]", "AM/PM conversion parameters", "value", "[ 4.0033, 9.1040 ]"),
    ("Output scaling (dB)", "Output scaling (dB)", "Scaling factor for output signal level", "value", "0"),
    ("Include Noise", "Include Noise", "Add noise to system", "toggle", "off"),
    ("Specify noise type", "Specify noise type", "Noise representation", "choice", "NF"),
    ("Noise temperature (K)", "Noise temperature (K)", "Noise temperature to model noises in amplifier", "value", "290"),
    ("Noise figure (dB)", "Noise figure (dB)", "Noise figure to model noise in amplifier 10 * log10( 2", "value", ")"),
    ("Noise factor", "Noise factor", "Noise factor to model noise in amplifier", "value", "2"),
    ("Seed source", "Seed source", "Source of initial seed", "choice", "auto"),
    ("Seed", "Seed", "Seed for random number generator", "value", "67987"),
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
    # Model：选择量，按文档取值分支
    _v = _get(values, "Model")
    if _v is None:
        parts.append("Amplifier nonlinearity model = cubic")
    elif _same(_v, "cubic"):
        parts.append("Amplifier nonlinearity model = cubic")
    elif _same(_v, "ampm"):
        parts.append("Amplifier nonlinearity model = ampm")
    elif _same(_v, "modified-rapp"):
        parts.append("Amplifier nonlinearity model = modified-rapp")
    elif _same(_v, "saleh"):
        parts.append("Amplifier nonlinearity model = saleh")
    else:
        parts.append("Amplifier nonlinearity model = " + _one(_v))
    # Linear power gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear power gain (dB)")
    if _v in (None, ''):
        parts.append("Linear gain of amplifier = 0")
    else:
        parts.append("Linear gain of amplifier = " + _one(_v))
    # Type of Non-Linearity：选择量，按文档取值分支
    _v = _get(values, "Type of Non-Linearity")
    if _v is None:
        parts.append("Third - order nonlinearity type = OIP3")
    elif _same(_v, "OIP3"):
        parts.append("Third - order nonlinearity type = OIP3")
    elif _same(_v, "IIP3"):
        parts.append("Third - order nonlinearity type = IIP3")
    elif _same(_v, "IP1dB"):
        parts.append("Third - order nonlinearity type = IP1dB")
    elif _same(_v, "OP1dB"):
        parts.append("Third - order nonlinearity type = OP1dB")
    elif _same(_v, "IPsat"):
        parts.append("Third - order nonlinearity type = IPsat")
    elif _same(_v, "OPsat"):
        parts.append("Third - order nonlinearity type = OPsat")
    else:
        parts.append("Third - order nonlinearity type = " + _one(_v))
    # IIP3 (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "IIP3 (dBm)")
    if _v in (None, ''):
        parts.append("Input third-order intercept point = Inf")
    else:
        parts.append("Input third-order intercept point = " + _one(_v))
    # OIP3 (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "OIP3 (dBm)")
    if _v in (None, ''):
        parts.append("Output third-order intercept point = Inf")
    else:
        parts.append("Output third-order intercept point = " + _one(_v))
    # IP1dB (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "IP1dB (dBm)")
    if _v in (None, ''):
        parts.append("Input 1 dB compression point = Inf")
    else:
        parts.append("Input 1 dB compression point = " + _one(_v))
    # OP1dB (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "OP1dB (dBm)")
    if _v in (None, ''):
        parts.append("Output 1 dB compression point = Inf")
    else:
        parts.append("Output 1 dB compression point = " + _one(_v))
    # IPsat (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "IPsat (dBm)")
    if _v in (None, ''):
        parts.append("Input saturation point = Inf")
    else:
        parts.append("Input saturation point = " + _one(_v))
    # OPsat (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "OPsat (dBm)")
    if _v in (None, ''):
        parts.append("Output saturation point = Inf")
    else:
        parts.append("Output saturation point = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Specify type of simulation to run = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("Specify type of simulation to run = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("Specify type of simulation to run = Interpreted execution")
    else:
        parts.append("Specify type of simulation to run = " + _one(_v))
    # Plot power characteristics：按钮型，只有帮助说明
    parts.append("Plot power characteristics")
    # Lookup table (Pin(dBm), Pout(dBm), deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lookup table (Pin(dBm), Pout(dBm), deg)")
    if _v in (None, ''):
        parts.append("Lookup table = [ -25, 5, -1; -10, 20, -2; 0, 27, 5; 5, 28, 12 ]")
    else:
        parts.append("Lookup table = " + _one(_v))
    # Output saturation level (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output saturation level (V)")
    if _v in (None, ''):
        parts.append("Output saturation level = 1")
    else:
        parts.append("Output saturation level = " + _one(_v))
    # Magnitude smoothness factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnitude smoothness factor")
    if _v in (None, ''):
        parts.append("Magnitude smoothness factor = 2")
    else:
        parts.append("Magnitude smoothness factor = " + _one(_v))
    # Phase gain (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase gain (rad)")
    if _v in (None, ''):
        parts.append("Phase gain = -0.45")
    else:
        parts.append("Phase gain = " + _one(_v))
    # Phase saturation：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase saturation")
    if _v in (None, ''):
        parts.append("Phase saturation = 0.88")
    else:
        parts.append("Phase saturation = " + _one(_v))
    # Phase smoothness factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase smoothness factor")
    if _v in (None, ''):
        parts.append("Phase smoothness factor = [3.43, 3.43]")
    else:
        parts.append("Phase smoothness factor = " + _one(_v))
    # Input scaling (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input scaling (dB)")
    if _v in (None, ''):
        parts.append("Scaling factor for input signal level = 0")
    else:
        parts.append("Scaling factor for input signal level = " + _one(_v))
    # AM / AM parameters [alpha beta]：要填值或数据，取实例值或占位符
    _v = _get(values, "AM / AM parameters [alpha beta]")
    if _v in (None, ''):
        parts.append("AM/AM conversion parameters = [ 2.1587, 1.1517 ]")
    else:
        parts.append("AM/AM conversion parameters = " + _one(_v))
    # AM / PM parameters [alpha beta]：要填值或数据，取实例值或占位符
    _v = _get(values, "AM / PM parameters [alpha beta]")
    if _v in (None, ''):
        parts.append("AM/PM conversion parameters = [ 4.0033, 9.1040 ]")
    else:
        parts.append("AM/PM conversion parameters = " + _one(_v))
    # Output scaling (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output scaling (dB)")
    if _v in (None, ''):
        parts.append("Scaling factor for output signal level = 0")
    else:
        parts.append("Scaling factor for output signal level = " + _one(_v))
    # Include Noise：开关量，if/else 分支
    _v = _get(values, "Include Noise")
    if _v is None:
        parts.append("Add noise to system = off")
    elif _on(_v):
        parts.append("Add noise to system = on")
    else:
        parts.append("Add noise to system = off")
    # Specify noise type：选择量，按文档取值分支
    _v = _get(values, "Specify noise type")
    if _v is None:
        parts.append("Noise representation = NF")
    elif _same(_v, "NF"):
        parts.append("Noise representation = NF")
    elif _same(_v, "noise-temperature"):
        parts.append("Noise representation = noise-temperature")
    elif _same(_v, "noise-factor"):
        parts.append("Noise representation = noise-factor")
    else:
        parts.append("Noise representation = " + _one(_v))
    # Noise temperature (K)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise temperature (K)")
    if _v in (None, ''):
        parts.append("Noise temperature to model noises in amplifier = 290")
    else:
        parts.append("Noise temperature to model noises in amplifier = " + _one(_v))
    # Noise figure (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise figure (dB)")
    if _v in (None, ''):
        parts.append("Noise figure to model noise in amplifier 10 * log10( 2 = )")
    else:
        parts.append("Noise figure to model noise in amplifier 10 * log10( 2 = " + _one(_v))
    # Noise factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise factor")
    if _v in (None, ''):
        parts.append("Noise factor to model noise in amplifier = 2")
    else:
        parts.append("Noise factor to model noise in amplifier = " + _one(_v))
    # Seed source：选择量，按文档取值分支
    _v = _get(values, "Seed source")
    if _v is None:
        parts.append("Source of initial seed = auto")
    elif _same(_v, "auto"):
        parts.append("Source of initial seed = auto")
    elif _same(_v, "user"):
        parts.append("Source of initial seed = user")
    else:
        parts.append("Source of initial seed = " + _one(_v))
    # Seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Seed")
    if _v in (None, ''):
        parts.append("Seed for random number generator = 67987")
    else:
        parts.append("Seed for random number generator = " + _one(_v))

