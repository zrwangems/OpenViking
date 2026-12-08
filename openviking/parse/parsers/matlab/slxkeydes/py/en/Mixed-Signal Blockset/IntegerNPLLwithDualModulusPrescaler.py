# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Mixed-Signal Blockset/PLL/Architectures/Integer_N_PLL_with_Dual_Modulus_Prescaler.md
"""块描述：IntegerNPLLwithDualModulusPrescaler（Mixed-Signal Blockset，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "IntegerNPLLwithDualModulusPrescaler"
TITLE = "Integer N PLL with Dual Modulus Prescaler"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/PLL/Architectures/Integer_N_PLL_with_Dual_Modulus_Prescaler.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Frequency synthesizer with dual modulus prescaler based integer N PLL architecture"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Integer N PLL with Dual Modulus Prescaler reference architecture uses a Dual Modulus Prescaler block as the frequency divider in a PLL system."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("clk in", "input", "Input clock signal scalar"),
    ("clk out", "output", "Output clock signal scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Edit System", "Edit System", "Break library block links and replace internal variables by appropriate values button", "action", None),
    ("Enable increased buffer size", "Enable increased buffer size", "Enable increased buffer size button", "action", None),
    ("Buffer size for loop filter", "Buffer size for loop filter", "Buffer size for loop filter", "value", "1000"),
    ("Buffer size for PFD, charge pump, VCO, prescaler", "Buffer size for PFD, charge pump, VCO, prescaler", "Buffer size for PFD, charge pump", "value", "VCO, and prescaler 10"),
    ("Deadband compensation (s)", "Deadband compensation (s)", "Delay added for active output near zero phase offset", "value", "40e-12"),
    ("Enable impairments", "Enable impairments", "Add circuit impairments to simulation", "toggle", "off"),
    ("Output step size calculation", "Output step size calculation", "Determine how output step size is calculated", "choice", "Default"),
    ("Maximum frequency of interest (Hz)", "Maximum frequency of interest (Hz)", "Maximum frequency of interest at output", "value", "10e9"),
    ("Rise/fall time (s)", "Rise/fall time (s)", "20% – 80% rise/fall time for up output port of", "value", "PFD 3e-11"),
    ("Propagation Delay (s)", "Propagation Delay (s)", "Delay from input port to output port of", "value", "PFD 50e-12"),
    ("Output current (A)", "Output current (A)", "Design output current", "value", "1e-3"),
    ("Input threshold (V)", "Input threshold (V)", "Logic switching threshold at input ports", "value", "0.5"),
    ("Enable current impairments", "Enable current impairments", "Add current impairments to simulation", "toggle", "off"),
    ("Current imbalance (A)", "Current imbalance (A)", "Difference between full scale positive and negative current", "value", "1e-7"),
    ("Leakage current (A)", "Leakage current (A)", "Output current without any input", "value", "1e-8"),
    ("Enable timing impairments", "Enable timing impairments", "Add timing impairments to simulation", "toggle", "off"),
    ("Propagation delay (s)", "Propagation delay (s)", "Total propagation delay from up input port to output port of charge pump", "value", "6e-9"),
    ("Rise/fall time", "Rise/fall time", "20% – 80% rise/fall time for down input port", "value", "2e-9"),
    ("Specify using", "Specify using", "Define how VCO output frequency is specified", "choice", "Voltage sensitivity"),
    ("Voltage sensitivity (Hz/V)", "Voltage sensitivity (Hz/V)", "Measure of change in output frequency of", "value", "VCO 100e6"),
    ("Free running frequency (Hz)", "Free running frequency (Hz)", "VCO output frequency without control voltage", "value", "1.8e9"),
    ("Control voltage (V)", "Control voltage (V)", "Control voltage values", "value", "[-5 0 5]"),
    ("Output frequency (Hz)", "Output frequency (Hz)", "VCO output frequency values", "value", "[2e9 2.5e9 3e9]"),
    ("Output amplitude", "Output amplitude", "Maximum amplitude of", "value", "VCO output voltage 1"),
    ("Add phase noise", "Add phase noise", "Add phase noise as function of frequency", "toggle", "off"),
    ("Phase noise frequency offset (Hz)", "Phase noise frequency offset (Hz)", "Frequency offsets of phase noise from carrier frequency", "value", "[10e3 100e3 1e6 3e6 10e6]"),
    ("Phase noise level (dBc/Hz)", "Phase noise level (dBc/Hz)", "Phase noise power at specified frequency offsets relative to the carrier", "value", "[-77 -108 -134 -145 -154]"),
    ("Estimate phase noise parameters", "Estimate phase noise parameters", "Automatically estimate phase noise parameters", "toggle", "on"),
    ("Period jitter (S)", "Period jitter (S)", "Standard deviation of period jitter", "value", "2.6794e-15"),
    ("Flicker corner frequency (Hz)", "Flicker corner frequency (Hz)", "Corner frequency of flicker noise", "value", "517103.8168"),
    ("Plot fit", "Plot fit", "Plot specified and expected VCO output phase noise density button", "action", None),
    ("Program counter value, P", "Program counter value, P", "Value of the program counter inside dual modulus prescaler", "value", "18"),
    ("Prescaler divider value, N", "Prescaler divider value, N", "Value of the prescaler divider inside dual modulus prescaler", "value", "5"),
    ("Swallow counter value, S", "Swallow counter value, S", "Value of the swallow counter inside dual modulus prescaler", "value", "10"),
    ("Min clock divider value", "Min clock divider value", "Minimum value by which clock divider can divide input frequency", "value", "100"),
    ("Filter component values", "Filter component values", "Determines how filter components are computed", "choice", "Automatic"),
    ("Loop bandwidth (Hz)", "Loop bandwidth (Hz)", "Frequency at which magnitude of open loop transfer function becomes 1", "value", "1e6"),
    ("Phase margin (degrees)", "Phase margin (degrees)", "Phase of open loop transfer function at loop bandwidth subtracted from 180°", "value", "45"),
    ("Loop filter type", "Loop filter type", "Order of the loop filter 3rd Order", "choice", "Passive"),
    ("C1 (F)", "C1 (F)", "Capacitance 1", "value", "5.24e-12"),
    ("C2 (F)", "C2 (F)", "Capacitance 2", "value", "5.77e-11"),
    ("C3 (F)", "C3 (F)", "Capacitance 3", "value", "3.76e-13"),
    ("C4 (F)", "C4 (F)", "Capacitance 4", "value", "1e-12"),
    ("R2 (ohms)", "R2 (ohms)", "Resistance 2", "value", "6.66e+03"),
    ("R3 (ohms)", "R3 (ohms)", "Resistance 3", "value", "8.51e+04"),
    ("R4 (ohms)", "R4 (ohms)", "Resistance 4", "value", "12e3"),
    ("Operating temperature (℃)", "Operating temperature (℃)", "Temperature to determine the level of thermal noise", "value", "30"),
    ("Export Loop Filter Component Values", "Export Loop Filter Component Values", "Export loop filter component values button", "action", None),
    ("PFD up and PFD down (pfd_up and pfd_down)", "PFD up and PFD down (pfd_up and pfd_down)", "Select to probe PFD outputs", "toggle", "off"),
    ("Charge pump output (cp_out)", "Charge pump output (cp_out)", "Select to probe charge pump output", "toggle", "off"),
    ("Loop filter output (lf_out)", "Loop filter output (lf_out)", "Select to probe loop filter output", "toggle", "off"),
    ("Prescaler output (ps_out)", "Prescaler output (ps_out)", "Select to probe prescaler output", "toggle", "off"),
    ("Open Loop Analysis", "Open Loop Analysis", "Plot the presimulation open loop analysis", "toggle", "on"),
    ("Closed Loop Analysis", "Closed Loop Analysis", "Plot the presimulation closed loop analysis", "toggle", "off"),
    ("Plot Loop Dynamics", "Plot Loop Dynamics", "Plot loop dynamics of PLL system button", "action", None),
    ("Estimate phase noise", "Estimate phase noise", "Estimate phase noise from input clock", "toggle", "off"),
    ("Reference frequency (Hz)", "Reference frequency (Hz)", "Reference frequency of input clock", "value", "10e6"),
    ("Resolution bandwidth (Hz)", "Resolution bandwidth (Hz)", "Smallest positive frequency that can be resolved", "value", "10e3"),
    ("Frequency offset vector (Hz)", "Frequency offset vector (Hz)", "Frequency points relative to fundamental frequency where phase noise is calculated", "value", "[10e3 100e3 1e6 3e6 10e6]"),
    ("Target phase-noise levels (dBc/Hz)", "Target phase-noise levels (dBc/Hz)", "Target phase noise profile for given frequency offset vector", "value", "-inf"),
    ("Plot estimated phase noise", "Plot estimated phase noise", "Plot estimated input clock phase noise button", "action", None),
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
    # Edit System：按钮型，只有帮助说明
    parts.append("Break library block links and replace internal variables by appropriate values")
    # Enable increased buffer size：按钮型，只有帮助说明
    parts.append("Enable increased buffer size")
    # Buffer size for loop filter：要填值或数据，取实例值或占位符
    _v = _get(values, "Buffer size for loop filter")
    if _v in (None, ''):
        parts.append("Buffer size for loop filter = 1000")
    else:
        parts.append("Buffer size for loop filter = " + _one(_v))
    # Buffer size for PFD, charge pump, VCO, prescaler：要填值或数据，取实例值或占位符
    _v = _get(values, "Buffer size for PFD, charge pump, VCO, prescaler")
    if _v in (None, ''):
        parts.append("Buffer size for PFD, charge pump = VCO, and prescaler 10")
    else:
        parts.append("Buffer size for PFD, charge pump = " + _one(_v))
    # Deadband compensation (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Deadband compensation (s)")
    if _v in (None, ''):
        parts.append("Delay added for active output near zero phase offset = 40e-12")
    else:
        parts.append("Delay added for active output near zero phase offset = " + _one(_v))
    # Enable impairments：开关量，if/else 分支
    _v = _get(values, "Enable impairments")
    if _v is None:
        parts.append("Add circuit impairments to simulation = off")
    elif _on(_v):
        parts.append("Add circuit impairments to simulation = on")
    else:
        parts.append("Add circuit impairments to simulation = off")
    # Output step size calculation：选择量，按文档取值分支
    _v = _get(values, "Output step size calculation")
    if _v is None:
        parts.append("Determine how output step size is calculated = Default")
    elif _same(_v, "Default"):
        parts.append("Determine how output step size is calculated = Default")
    elif _same(_v, "Advanced"):
        parts.append("Determine how output step size is calculated = Advanced")
    else:
        parts.append("Determine how output step size is calculated = " + _one(_v))
    # Maximum frequency of interest (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum frequency of interest (Hz)")
    if _v in (None, ''):
        parts.append("Maximum frequency of interest at output = 10e9")
    else:
        parts.append("Maximum frequency of interest at output = " + _one(_v))
    # Rise/fall time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rise/fall time (s)")
    if _v in (None, ''):
        parts.append("20% – 80% rise/fall time for up output port of = PFD 3e-11")
    else:
        parts.append("20% – 80% rise/fall time for up output port of = " + _one(_v))
    # Propagation Delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Propagation Delay (s)")
    if _v in (None, ''):
        parts.append("Delay from input port to output port of = PFD 50e-12")
    else:
        parts.append("Delay from input port to output port of = " + _one(_v))
    # Output current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output current (A)")
    if _v in (None, ''):
        parts.append("Design output current = 1e-3")
    else:
        parts.append("Design output current = " + _one(_v))
    # Input threshold (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input threshold (V)")
    if _v in (None, ''):
        parts.append("Logic switching threshold at input ports = 0.5")
    else:
        parts.append("Logic switching threshold at input ports = " + _one(_v))
    # Enable current impairments：开关量，if/else 分支
    _v = _get(values, "Enable current impairments")
    if _v is None:
        parts.append("Add current impairments to simulation = off")
    elif _on(_v):
        parts.append("Add current impairments to simulation = on")
    else:
        parts.append("Add current impairments to simulation = off")
    # Current imbalance (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Current imbalance (A)")
    if _v in (None, ''):
        parts.append("Difference between full scale positive and negative current = 1e-7")
    else:
        parts.append("Difference between full scale positive and negative current = " + _one(_v))
    # Leakage current (A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Leakage current (A)")
    if _v in (None, ''):
        parts.append("Output current without any input = 1e-8")
    else:
        parts.append("Output current without any input = " + _one(_v))
    # Enable timing impairments：开关量，if/else 分支
    _v = _get(values, "Enable timing impairments")
    if _v is None:
        parts.append("Add timing impairments to simulation = off")
    elif _on(_v):
        parts.append("Add timing impairments to simulation = on")
    else:
        parts.append("Add timing impairments to simulation = off")
    # Propagation delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Propagation delay (s)")
    if _v in (None, ''):
        parts.append("Total propagation delay from up input port to output port of charge pump = 6e-9")
    else:
        parts.append("Total propagation delay from up input port to output port of charge pump = " + _one(_v))
    # Rise/fall time：要填值或数据，取实例值或占位符
    _v = _get(values, "Rise/fall time")
    if _v in (None, ''):
        parts.append("20% – 80% rise/fall time for down input port = 2e-9")
    else:
        parts.append("20% – 80% rise/fall time for down input port = " + _one(_v))
    # Specify using：选择量，按文档取值分支
    _v = _get(values, "Specify using")
    if _v is None:
        parts.append("Define how VCO output frequency is specified = Voltage sensitivity")
    elif _same(_v, "Voltage sensitivity"):
        parts.append("Define how VCO output frequency is specified = Voltage sensitivity")
    elif _same(_v, "Output frequency vs. control voltage"):
        parts.append("Define how VCO output frequency is specified = Output frequency vs. control voltage")
    else:
        parts.append("Define how VCO output frequency is specified = " + _one(_v))
    # Voltage sensitivity (Hz/V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage sensitivity (Hz/V)")
    if _v in (None, ''):
        parts.append("Measure of change in output frequency of = VCO 100e6")
    else:
        parts.append("Measure of change in output frequency of = " + _one(_v))
    # Free running frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Free running frequency (Hz)")
    if _v in (None, ''):
        parts.append("VCO output frequency without control voltage = 1.8e9")
    else:
        parts.append("VCO output frequency without control voltage = " + _one(_v))
    # Control voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Control voltage (V)")
    if _v in (None, ''):
        parts.append("Control voltage values = [-5 0 5]")
    else:
        parts.append("Control voltage values = " + _one(_v))
    # Output frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output frequency (Hz)")
    if _v in (None, ''):
        parts.append("VCO output frequency values = [2e9 2.5e9 3e9]")
    else:
        parts.append("VCO output frequency values = " + _one(_v))
    # Output amplitude：要填值或数据，取实例值或占位符
    _v = _get(values, "Output amplitude")
    if _v in (None, ''):
        parts.append("Maximum amplitude of = VCO output voltage 1")
    else:
        parts.append("Maximum amplitude of = " + _one(_v))
    # Add phase noise：开关量，if/else 分支
    _v = _get(values, "Add phase noise")
    if _v is None:
        parts.append("Add phase noise as function of frequency = off")
    elif _on(_v):
        parts.append("Add phase noise as function of frequency = on")
    else:
        parts.append("Add phase noise as function of frequency = off")
    # Phase noise frequency offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise frequency offset (Hz)")
    if _v in (None, ''):
        parts.append("Frequency offsets of phase noise from carrier frequency = [10e3 100e3 1e6 3e6 10e6]")
    else:
        parts.append("Frequency offsets of phase noise from carrier frequency = " + _one(_v))
    # Phase noise level (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise level (dBc/Hz)")
    if _v in (None, ''):
        parts.append("Phase noise power at specified frequency offsets relative to the carrier = [-77 -108 -134 -145 -154]")
    else:
        parts.append("Phase noise power at specified frequency offsets relative to the carrier = " + _one(_v))
    # Estimate phase noise parameters：开关量，if/else 分支
    _v = _get(values, "Estimate phase noise parameters")
    if _v is None:
        parts.append("Automatically estimate phase noise parameters = on")
    elif _on(_v):
        parts.append("Automatically estimate phase noise parameters = on")
    else:
        parts.append("Automatically estimate phase noise parameters = off")
    # Period jitter (S)：要填值或数据，取实例值或占位符
    _v = _get(values, "Period jitter (S)")
    if _v in (None, ''):
        parts.append("Standard deviation of period jitter = 2.6794e-15")
    else:
        parts.append("Standard deviation of period jitter = " + _one(_v))
    # Flicker corner frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Flicker corner frequency (Hz)")
    if _v in (None, ''):
        parts.append("Corner frequency of flicker noise = 517103.8168")
    else:
        parts.append("Corner frequency of flicker noise = " + _one(_v))
    # Plot fit：按钮型，只有帮助说明
    parts.append("Plot specified and expected VCO output phase noise density")
    # Program counter value, P：要填值或数据，取实例值或占位符
    _v = _get(values, "Program counter value, P")
    if _v in (None, ''):
        parts.append("Value of the program counter inside dual modulus prescaler = 18")
    else:
        parts.append("Value of the program counter inside dual modulus prescaler = " + _one(_v))
    # Prescaler divider value, N：要填值或数据，取实例值或占位符
    _v = _get(values, "Prescaler divider value, N")
    if _v in (None, ''):
        parts.append("Value of the prescaler divider inside dual modulus prescaler = 5")
    else:
        parts.append("Value of the prescaler divider inside dual modulus prescaler = " + _one(_v))
    # Swallow counter value, S：要填值或数据，取实例值或占位符
    _v = _get(values, "Swallow counter value, S")
    if _v in (None, ''):
        parts.append("Value of the swallow counter inside dual modulus prescaler = 10")
    else:
        parts.append("Value of the swallow counter inside dual modulus prescaler = " + _one(_v))
    # Min clock divider value：要填值或数据，取实例值或占位符
    _v = _get(values, "Min clock divider value")
    if _v in (None, ''):
        parts.append("Minimum value by which clock divider can divide input frequency = 100")
    else:
        parts.append("Minimum value by which clock divider can divide input frequency = " + _one(_v))
    # Filter component values：选择量，按文档取值分支
    _v = _get(values, "Filter component values")
    if _v is None:
        parts.append("Determines how filter components are computed = Automatic")
    elif _same(_v, "Automatic"):
        parts.append("Determines how filter components are computed = Automatic")
    elif _same(_v, "Manual"):
        parts.append("Determines how filter components are computed = Manual")
    else:
        parts.append("Determines how filter components are computed = " + _one(_v))
    # Loop bandwidth (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Loop bandwidth (Hz)")
    if _v in (None, ''):
        parts.append("Frequency at which magnitude of open loop transfer function becomes 1 = 1e6")
    else:
        parts.append("Frequency at which magnitude of open loop transfer function becomes 1 = " + _one(_v))
    # Phase margin (degrees)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase margin (degrees)")
    if _v in (None, ''):
        parts.append("Phase of open loop transfer function at loop bandwidth subtracted from 180° = 45")
    else:
        parts.append("Phase of open loop transfer function at loop bandwidth subtracted from 180° = " + _one(_v))
    # Loop filter type：选择量，按文档取值分支
    _v = _get(values, "Loop filter type")
    if _v is None:
        parts.append("Order of the loop filter 3rd Order = Passive")
    elif _same(_v, "Passive"):
        parts.append("Order of the loop filter 3rd Order = Passive")
    elif _same(_v, "2nd Order Passive"):
        parts.append("Order of the loop filter 3rd Order = 2nd Order Passive")
    elif _same(_v, "4th Order Passive"):
        parts.append("Order of the loop filter 3rd Order = 4th Order Passive")
    else:
        parts.append("Order of the loop filter 3rd Order = " + _one(_v))
    # C1 (F)：要填值或数据，取实例值或占位符
    _v = _get(values, "C1 (F)")
    if _v in (None, ''):
        parts.append("Capacitance 1 = 5.24e-12")
    else:
        parts.append("Capacitance 1 = " + _one(_v))
    # C2 (F)：要填值或数据，取实例值或占位符
    _v = _get(values, "C2 (F)")
    if _v in (None, ''):
        parts.append("Capacitance 2 = 5.77e-11")
    else:
        parts.append("Capacitance 2 = " + _one(_v))
    # C3 (F)：要填值或数据，取实例值或占位符
    _v = _get(values, "C3 (F)")
    if _v in (None, ''):
        parts.append("Capacitance 3 = 3.76e-13")
    else:
        parts.append("Capacitance 3 = " + _one(_v))
    # C4 (F)：要填值或数据，取实例值或占位符
    _v = _get(values, "C4 (F)")
    if _v in (None, ''):
        parts.append("Capacitance 4 = 1e-12")
    else:
        parts.append("Capacitance 4 = " + _one(_v))
    # R2 (ohms)：要填值或数据，取实例值或占位符
    _v = _get(values, "R2 (ohms)")
    if _v in (None, ''):
        parts.append("Resistance 2 = 6.66e+03")
    else:
        parts.append("Resistance 2 = " + _one(_v))
    # R3 (ohms)：要填值或数据，取实例值或占位符
    _v = _get(values, "R3 (ohms)")
    if _v in (None, ''):
        parts.append("Resistance 3 = 8.51e+04")
    else:
        parts.append("Resistance 3 = " + _one(_v))
    # R4 (ohms)：要填值或数据，取实例值或占位符
    _v = _get(values, "R4 (ohms)")
    if _v in (None, ''):
        parts.append("Resistance 4 = 12e3")
    else:
        parts.append("Resistance 4 = " + _one(_v))
    # Operating temperature (℃)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating temperature (℃)")
    if _v in (None, ''):
        parts.append("Temperature to determine the level of thermal noise = 30")
    else:
        parts.append("Temperature to determine the level of thermal noise = " + _one(_v))
    # Export Loop Filter Component Values：按钮型，只有帮助说明
    parts.append("Export loop filter component values")
    # PFD up and PFD down (pfd_up and pfd_down)：开关量，if/else 分支
    _v = _get(values, "PFD up and PFD down (pfd_up and pfd_down)")
    if _v is None:
        parts.append("Select to probe PFD outputs = off")
    elif _on(_v):
        parts.append("Select to probe PFD outputs = on")
    else:
        parts.append("Select to probe PFD outputs = off")
    # Charge pump output (cp_out)：开关量，if/else 分支
    _v = _get(values, "Charge pump output (cp_out)")
    if _v is None:
        parts.append("Select to probe charge pump output = off")
    elif _on(_v):
        parts.append("Select to probe charge pump output = on")
    else:
        parts.append("Select to probe charge pump output = off")
    # Loop filter output (lf_out)：开关量，if/else 分支
    _v = _get(values, "Loop filter output (lf_out)")
    if _v is None:
        parts.append("Select to probe loop filter output = off")
    elif _on(_v):
        parts.append("Select to probe loop filter output = on")
    else:
        parts.append("Select to probe loop filter output = off")
    # Prescaler output (ps_out)：开关量，if/else 分支
    _v = _get(values, "Prescaler output (ps_out)")
    if _v is None:
        parts.append("Select to probe prescaler output = off")
    elif _on(_v):
        parts.append("Select to probe prescaler output = on")
    else:
        parts.append("Select to probe prescaler output = off")
    # Open Loop Analysis：开关量，if/else 分支
    _v = _get(values, "Open Loop Analysis")
    if _v is None:
        parts.append("Plot the presimulation open loop analysis = on")
    elif _on(_v):
        parts.append("Plot the presimulation open loop analysis = on")
    else:
        parts.append("Plot the presimulation open loop analysis = off")
    # Closed Loop Analysis：开关量，if/else 分支
    _v = _get(values, "Closed Loop Analysis")
    if _v is None:
        parts.append("Plot the presimulation closed loop analysis = off")
    elif _on(_v):
        parts.append("Plot the presimulation closed loop analysis = on")
    else:
        parts.append("Plot the presimulation closed loop analysis = off")
    # Plot Loop Dynamics：按钮型，只有帮助说明
    parts.append("Plot loop dynamics of PLL system")
    # Estimate phase noise：开关量，if/else 分支
    _v = _get(values, "Estimate phase noise")
    if _v is None:
        parts.append("Estimate phase noise from input clock = off")
    elif _on(_v):
        parts.append("Estimate phase noise from input clock = on")
    else:
        parts.append("Estimate phase noise from input clock = off")
    # Reference frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Reference frequency (Hz)")
    if _v in (None, ''):
        parts.append("Reference frequency of input clock = 10e6")
    else:
        parts.append("Reference frequency of input clock = " + _one(_v))
    # Resolution bandwidth (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Resolution bandwidth (Hz)")
    if _v in (None, ''):
        parts.append("Smallest positive frequency that can be resolved = 10e3")
    else:
        parts.append("Smallest positive frequency that can be resolved = " + _one(_v))
    # Frequency offset vector (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency offset vector (Hz)")
    if _v in (None, ''):
        parts.append("Frequency points relative to fundamental frequency where phase noise is calculated = [10e3 100e3 1e6 3e6 10e6]")
    else:
        parts.append("Frequency points relative to fundamental frequency where phase noise is calculated = " + _one(_v))
    # Target phase-noise levels (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Target phase-noise levels (dBc/Hz)")
    if _v in (None, ''):
        parts.append("Target phase noise profile for given frequency offset vector = -inf")
    else:
        parts.append("Target phase noise profile for given frequency offset vector = " + _one(_v))
    # Plot estimated phase noise：按钮型，只有帮助说明
    parts.append("Plot estimated input clock phase noise")

