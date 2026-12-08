# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Radar Toolbox/Constant_Gamma_Clutter.md
"""块描述：radar.internal.SimulinkConstantGammaClutter（Radar Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "radar.internal.SimulinkConstantGammaClutter"
TITLE = "Constant Gamma Clutter"
TOOLBOX = "Radar Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Radar Toolbox/Constant_Gamma_Clutter.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Constant gamma clutter simulation"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Constant Gamma Clutter block generates constant gamma clutter reflected from homogeneous terrain for a monostatic radar transmitting a narrowband signal into free space."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("PRFIdx", "input", "PRF Index positive integer"),
    ("W", "input", "Element weights length- N complex-valued vector"),
    ("WS", "input", "Subarray element weights N E -by- N S complex-valued matrix"),
    ("Steer", "input", "Steering angle input scalar | 2-by-1 real-valued vector"),
    ("Out", "output", "Simulated clutter N -by- M complex-valued matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Terrain gamma value (dB)", "Terrain gamma value (dB)", "Clutter model parameter", "value", "0"),
    ("Earth model", "Earth model", "Earth shape", "choice", "Flat"),
    ("Minimum range of clutter region (m)", "Minimum range of clutter region (m)", "Minimum range of clutter region", "value", "0"),
    ("Maximum range of clutter region (m)", "Maximum range of clutter region (m)", "Maximum range of clutter region", "value", "5000"),
    ("Azimuth center of clutter region (deg)", "Azimuth center of clutter region (deg)", "Azimuth center of clutter region", "value", "0"),
    ("Azimuth span of clutter region (deg)", "Azimuth span of clutter region (deg)", "Azimuth span of clutter region", "value", "60"),
    ("Azimuth span of clutter patches (deg)", "Azimuth span of clutter patches (deg)", "Azimuth span of clutter patches", "value", "1"),
    ("Clutter coherence time (s)", "Clutter coherence time (s)", "Coherence time of clutter simulation", "value", "Inf"),
    ("Signal propagation speed (m/s)", "Signal propagation speed (m/s)", "Signal propagation speed", "value", "physconst('LightSpeed')"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "Clutter sample rate", "value", "1e6"),
    ("Pulse repetition frequency (Hz)", "Pulse repetition frequency (Hz)", "Pulse repetition frequency", "value", "1e4"),
    ("Enable PRF selection input", "Enable PRF selection input", "Select predefined PRF", "toggle", "off"),
    ("Source of simulation sample time", "Source of simulation sample time", "Source of simulation sample time", "choice", "Derive from waveform parameters"),
    ("Output signal format", "Output signal format", "Format of the output signal", "choice", "Pulses"),
    ("Number of samples in output", "Number of samples in output", "Number of samples in output", "value", "100"),
    ("Number of pulses in output", "Number of pulses in output", "Number of pulses in output", "value", "1"),
    ("Simulate using", "Simulate using", "Block simulation method Interpreted", "choice", "Execution"),
    ("Operating frequency (Hz)", "Operating frequency (Hz)", "System operating frequency", "value", "3.0e8"),
    ("Effective transmitted power (W)", "Effective transmitted power (W)", "radar system effective transmitted power", "value", "5000"),
    ("Radar height (m)", "Radar height (m)", "Height of radar above surface", "value", "0"),
    ("Radar speed (m/s)", "Radar speed (m/s)", "Radar platform speed", "value", "0"),
    ("Radar motion direction (deg)", "Radar motion direction (deg)", "Direction of motion of radar platform", "value", "[90;0]"),
    ("Sensor mounting angles sensor (deg)", "Sensor mounting angles sensor (deg)", "Sensor mounting angles", "value", "[0 0 0]"),
    ("Enable weights input", "Enable weights input", "Enable antenna element weights input port", "choice", "unchecked"),
    ("Specify sensor array as", "Specify sensor array as", "Method to specify array Array", "value", "(no subarrays)"),
    ("Expression", "Expression", "MATLAB expression used to create an array Phased Array System Toolbox™ array System object", "value", None),
    ("Element type", "Element type", "Array element types Isotropic", "choice", "Antenna"),
    ("Operating frequency range (Hz)", "Operating frequency range (Hz)", "Operating frequency range of the antenna or microphone element", "value", "[0,1.0e20]"),
    ("Operating frequency vector (Hz)", "Operating frequency vector (Hz)", "Operating frequency range of custom antenna or microphone elements", "value", "[0,1.0e20]"),
    ("Baffle the back of the element", "Baffle the back of the element", "Set back response of an Isotropic Antenna element or an Omni Microphone element to zero", "toggle", "off"),
    ("Exponent of cosine pattern", "Exponent of cosine pattern", "Exponents of azimuth and elevation cosine patterns", "value", "[1.5 1.5]"),
    ("Frequency responses (dB)", "Frequency responses (dB)", "Antenna and microphone frequency response", "value", "[0,0]"),
    ("Input Pattern Coordinate System", "Input Pattern Coordinate System", "Coordinate system of custom antenna pattern", "choice", "az-el"),
    ("Azimuth angles (deg)", "Azimuth angles (deg)", "Azimuth angles of antenna radiation pattern", "value", "[-180:180]"),
    ("Elevation angles (deg)", "Elevation angles (deg)", "Elevation angles of antenna radiation pattern", "value", "[-90:90]"),
    ("Phi Angles (deg)", "Phi Angles (deg)", "Phi angle coordinates of custom antenna radiation pattern", "value", "0:360"),
    ("Theta Angles (deg)", "Theta Angles (deg)", "Theta angle coordinates of custom antenna radiation pattern", "value", "0:180"),
    ("Magnitude pattern (dB)", "Magnitude pattern (dB)", "Magnitude of combined antenna radiation pattern", "value", "zeros(181,361)"),
    ("Phase pattern (deg)", "Phase pattern (deg)", "Custom antenna radiation phase pattern", "value", "zeros(181,361)"),
    ("MatchArrayNormal", "MatchArrayNormal", "Rotate antenna element to array normal", "toggle", "on"),
    ("Polar pattern frequencies (Hz)", "Polar pattern frequencies (Hz)", "Polar pattern microphone response frequencies", "value", "1e3"),
    ("Polar pattern angles (deg)", "Polar pattern angles (deg)", "Polar pattern response angles", "value", "[-180:180]"),
    ("Polar pattern (dB)", "Polar pattern (dB)", "Custom microphone polar response", "value", "zeros(1,361)"),
    ("Geometry", "Geometry", "Array geometry", "value", "ULA"),
    ("Number of elements", "Number of elements", "Number of array elements 2 for ULA arrays and 5 for", "value", "UCA arrays"),
    ("Element spacing (m)", "Element spacing (m)", "Spacing between array elements 0.5 for ULA arrays and", "value", "[0.5,0.5] for URA arrays"),
    ("Array axis", "Array axis", "Linear axis direction of", "choice", "ULA y"),
    ("Array size", "Array size", "Dimensions of URA array", "value", "[2,2]"),
    ("Element lattice", "Element lattice", "Lattice of URA element positions", "choice", "Rectangular"),
    ("Array normal", "Array normal", "Array normal direction x for URA arrays or z for", "choice", "UCA arrays"),
    ("Radius of UCA (m)", "Radius of UCA (m)", "UCA array radius", "value", "0.5"),
    ("Element positions (m)", "Element positions (m)", "Positions of conformal array elements", "value", "[0;0;0]"),
    ("Element normals (deg)", "Element normals (deg)", "Direction of conformal array element normal vectors", "value", "[0;0]"),
    ("Taper", "Taper", "Array element tapers", "value", "1"),
    ("Subarray definition matrix", "Subarray definition matrix", "Define elements belonging to subarrays logical matrix", "value", None),
    ("Subarray steering method", "Subarray steering method", "Specify subarray steering method", "choice", "None"),
    ("Phase shifter frequency (Hz)", "Phase shifter frequency (Hz)", "Subarray phase shifting frequency", "value", "3.0e8"),
    ("Number of bits in phase shifters", "Number of bits in phase shifters", "Subarray steering phase shift quantization bits", "value", "0"),
    ("Subarrays layout", "Subarrays layout", "Subarray position specification", "choice", "Rectangular"),
    ("Grid size", "Grid size", "Dimensions of rectangular subarray grid [1,2]", "value", None),
    ("Grid spacing (m)", "Grid spacing (m)", "Spacing between subarrays on rectangular grid", "value", "Auto"),
    ("Subarray positions (m)", "Subarray positions (m)", "Positions of subarrays", "value", "[0,0;0.5,0.5;0,0]"),
    ("Subarray normals", "Subarray normals", "Direction of subarray normal vectors", "value", "[0,0;0,0]"),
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
    # Terrain gamma value (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Terrain gamma value (dB)")
    if _v in (None, ''):
        parts.append("Clutter model parameter = 0")
    else:
        parts.append("Clutter model parameter = " + _one(_v))
    # Earth model：选择量，按文档取值分支
    _v = _get(values, "Earth model")
    if _v is None:
        parts.append("Earth shape = Flat")
    elif _same(_v, "Flat"):
        parts.append("Earth shape = Flat")
    elif _same(_v, "Curved"):
        parts.append("Earth shape = Curved")
    else:
        parts.append("Earth shape = " + _one(_v))
    # Minimum range of clutter region (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Minimum range of clutter region (m)")
    if _v in (None, ''):
        parts.append("Minimum range of clutter region = 0")
    else:
        parts.append("Minimum range of clutter region = " + _one(_v))
    # Maximum range of clutter region (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum range of clutter region (m)")
    if _v in (None, ''):
        parts.append("Maximum range of clutter region = 5000")
    else:
        parts.append("Maximum range of clutter region = " + _one(_v))
    # Azimuth center of clutter region (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth center of clutter region (deg)")
    if _v in (None, ''):
        parts.append("Azimuth center of clutter region = 0")
    else:
        parts.append("Azimuth center of clutter region = " + _one(_v))
    # Azimuth span of clutter region (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth span of clutter region (deg)")
    if _v in (None, ''):
        parts.append("Azimuth span of clutter region = 60")
    else:
        parts.append("Azimuth span of clutter region = " + _one(_v))
    # Azimuth span of clutter patches (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth span of clutter patches (deg)")
    if _v in (None, ''):
        parts.append("Azimuth span of clutter patches = 1")
    else:
        parts.append("Azimuth span of clutter patches = " + _one(_v))
    # Clutter coherence time (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Clutter coherence time (s)")
    if _v in (None, ''):
        parts.append("Coherence time of clutter simulation = Inf")
    else:
        parts.append("Coherence time of clutter simulation = " + _one(_v))
    # Signal propagation speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal propagation speed (m/s)")
    if _v in (None, ''):
        parts.append("Signal propagation speed = physconst('LightSpeed')")
    else:
        parts.append("Signal propagation speed = " + _one(_v))
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Clutter sample rate = 1e6")
    else:
        parts.append("Clutter sample rate = " + _one(_v))
    # Pulse repetition frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse repetition frequency (Hz)")
    if _v in (None, ''):
        parts.append("Pulse repetition frequency = 1e4")
    else:
        parts.append("Pulse repetition frequency = " + _one(_v))
    # Enable PRF selection input：开关量，if/else 分支
    _v = _get(values, "Enable PRF selection input")
    if _v is None:
        parts.append("Select predefined PRF = off")
    elif _on(_v):
        parts.append("Select predefined PRF = on")
    else:
        parts.append("Select predefined PRF = off")
    # Source of simulation sample time：选择量，按文档取值分支
    _v = _get(values, "Source of simulation sample time")
    if _v is None:
        parts.append("Source of simulation sample time = Derive from waveform parameters")
    elif _same(_v, "Derive from waveform parameters"):
        parts.append("Source of simulation sample time = Derive from waveform parameters")
    elif _same(_v, "Inherit from Simulink engine"):
        parts.append("Source of simulation sample time = Inherit from Simulink engine")
    else:
        parts.append("Source of simulation sample time = " + _one(_v))
    # Output signal format：选择量，按文档取值分支
    _v = _get(values, "Output signal format")
    if _v is None:
        parts.append("Format of the output signal = Pulses")
    elif _same(_v, "Pulses"):
        parts.append("Format of the output signal = Pulses")
    elif _same(_v, "Samples"):
        parts.append("Format of the output signal = Samples")
    else:
        parts.append("Format of the output signal = " + _one(_v))
    # Number of samples in output：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of samples in output")
    if _v in (None, ''):
        parts.append("Number of samples in output = 100")
    else:
        parts.append("Number of samples in output = " + _one(_v))
    # Number of pulses in output：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of pulses in output")
    if _v in (None, ''):
        parts.append("Number of pulses in output = 1")
    else:
        parts.append("Number of pulses in output = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("Block simulation method Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("Block simulation method Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("Block simulation method Interpreted = Code Generation")
    else:
        parts.append("Block simulation method Interpreted = " + _one(_v))
    # Operating frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating frequency (Hz)")
    if _v in (None, ''):
        parts.append("System operating frequency = 3.0e8")
    else:
        parts.append("System operating frequency = " + _one(_v))
    # Effective transmitted power (W)：要填值或数据，取实例值或占位符
    _v = _get(values, "Effective transmitted power (W)")
    if _v in (None, ''):
        parts.append("radar system effective transmitted power = 5000")
    else:
        parts.append("radar system effective transmitted power = " + _one(_v))
    # Radar height (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radar height (m)")
    if _v in (None, ''):
        parts.append("Height of radar above surface = 0")
    else:
        parts.append("Height of radar above surface = " + _one(_v))
    # Radar speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radar speed (m/s)")
    if _v in (None, ''):
        parts.append("Radar platform speed = 0")
    else:
        parts.append("Radar platform speed = " + _one(_v))
    # Radar motion direction (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radar motion direction (deg)")
    if _v in (None, ''):
        parts.append("Direction of motion of radar platform = [90;0]")
    else:
        parts.append("Direction of motion of radar platform = " + _one(_v))
    # Sensor mounting angles sensor (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sensor mounting angles sensor (deg)")
    if _v in (None, ''):
        parts.append("Sensor mounting angles = [0 0 0]")
    else:
        parts.append("Sensor mounting angles = " + _one(_v))
    # Enable weights input：选择量，按文档取值分支
    _v = _get(values, "Enable weights input")
    if _v is None:
        parts.append("Enable antenna element weights input port = unchecked")
    elif _same(_v, "unchecked"):
        parts.append("Enable antenna element weights input port = unchecked")
    elif _same(_v, "checked"):
        parts.append("Enable antenna element weights input port = checked")
    else:
        parts.append("Enable antenna element weights input port = " + _one(_v))
    # Specify sensor array as：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify sensor array as")
    if _v in (None, ''):
        parts.append("Method to specify array Array = (no subarrays)")
    else:
        parts.append("Method to specify array Array = " + _one(_v))
    # Expression：要填值或数据，取实例值或占位符
    _v = _get(values, "Expression")
    if _v not in (None, ''):
        parts.append("MATLAB expression used to create an array Phased Array System Toolbox™ array System object = " + _one(_v))
    # Element type：选择量，按文档取值分支
    _v = _get(values, "Element type")
    if _v is None:
        parts.append("Array element types Isotropic = Antenna")
    elif _same(_v, "Antenna"):
        parts.append("Array element types Isotropic = Antenna")
    elif _same(_v, "Cosine Antenna"):
        parts.append("Array element types Isotropic = Cosine Antenna")
    elif _same(_v, "Custom Antenna"):
        parts.append("Array element types Isotropic = Custom Antenna")
    elif _same(_v, "Omni Microphone"):
        parts.append("Array element types Isotropic = Omni Microphone")
    elif _same(_v, "Custom Microphone"):
        parts.append("Array element types Isotropic = Custom Microphone")
    else:
        parts.append("Array element types Isotropic = " + _one(_v))
    # Operating frequency range (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating frequency range (Hz)")
    if _v in (None, ''):
        parts.append("Operating frequency range of the antenna or microphone element = [0,1.0e20]")
    else:
        parts.append("Operating frequency range of the antenna or microphone element = " + _one(_v))
    # Operating frequency vector (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating frequency vector (Hz)")
    if _v in (None, ''):
        parts.append("Operating frequency range of custom antenna or microphone elements = [0,1.0e20]")
    else:
        parts.append("Operating frequency range of custom antenna or microphone elements = " + _one(_v))
    # Baffle the back of the element：开关量，if/else 分支
    _v = _get(values, "Baffle the back of the element")
    if _v is None:
        parts.append("Set back response of an Isotropic Antenna element or an Omni Microphone element to zero = off")
    elif _on(_v):
        parts.append("Set back response of an Isotropic Antenna element or an Omni Microphone element to zero = on")
    else:
        parts.append("Set back response of an Isotropic Antenna element or an Omni Microphone element to zero = off")
    # Exponent of cosine pattern：要填值或数据，取实例值或占位符
    _v = _get(values, "Exponent of cosine pattern")
    if _v in (None, ''):
        parts.append("Exponents of azimuth and elevation cosine patterns = [1.5 1.5]")
    else:
        parts.append("Exponents of azimuth and elevation cosine patterns = " + _one(_v))
    # Frequency responses (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency responses (dB)")
    if _v in (None, ''):
        parts.append("Antenna and microphone frequency response = [0,0]")
    else:
        parts.append("Antenna and microphone frequency response = " + _one(_v))
    # Input Pattern Coordinate System：选择量，按文档取值分支
    _v = _get(values, "Input Pattern Coordinate System")
    if _v is None:
        parts.append("Coordinate system of custom antenna pattern = az-el")
    elif _same(_v, "az-el"):
        parts.append("Coordinate system of custom antenna pattern = az-el")
    elif _same(_v, "phi-theta"):
        parts.append("Coordinate system of custom antenna pattern = phi-theta")
    else:
        parts.append("Coordinate system of custom antenna pattern = " + _one(_v))
    # Azimuth angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth angles (deg)")
    if _v in (None, ''):
        parts.append("Azimuth angles of antenna radiation pattern = [-180:180]")
    else:
        parts.append("Azimuth angles of antenna radiation pattern = " + _one(_v))
    # Elevation angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation angles (deg)")
    if _v in (None, ''):
        parts.append("Elevation angles of antenna radiation pattern = [-90:90]")
    else:
        parts.append("Elevation angles of antenna radiation pattern = " + _one(_v))
    # Phi Angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phi Angles (deg)")
    if _v in (None, ''):
        parts.append("Phi angle coordinates of custom antenna radiation pattern = 0:360")
    else:
        parts.append("Phi angle coordinates of custom antenna radiation pattern = " + _one(_v))
    # Theta Angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Theta Angles (deg)")
    if _v in (None, ''):
        parts.append("Theta angle coordinates of custom antenna radiation pattern = 0:180")
    else:
        parts.append("Theta angle coordinates of custom antenna radiation pattern = " + _one(_v))
    # Magnitude pattern (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnitude pattern (dB)")
    if _v in (None, ''):
        parts.append("Magnitude of combined antenna radiation pattern = zeros(181,361)")
    else:
        parts.append("Magnitude of combined antenna radiation pattern = " + _one(_v))
    # Phase pattern (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase pattern (deg)")
    if _v in (None, ''):
        parts.append("Custom antenna radiation phase pattern = zeros(181,361)")
    else:
        parts.append("Custom antenna radiation phase pattern = " + _one(_v))
    # MatchArrayNormal：开关量，if/else 分支
    _v = _get(values, "MatchArrayNormal")
    if _v is None:
        parts.append("Rotate antenna element to array normal = on")
    elif _on(_v):
        parts.append("Rotate antenna element to array normal = on")
    else:
        parts.append("Rotate antenna element to array normal = off")
    # Polar pattern frequencies (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Polar pattern frequencies (Hz)")
    if _v in (None, ''):
        parts.append("Polar pattern microphone response frequencies = 1e3")
    else:
        parts.append("Polar pattern microphone response frequencies = " + _one(_v))
    # Polar pattern angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Polar pattern angles (deg)")
    if _v in (None, ''):
        parts.append("Polar pattern response angles = [-180:180]")
    else:
        parts.append("Polar pattern response angles = " + _one(_v))
    # Polar pattern (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Polar pattern (dB)")
    if _v in (None, ''):
        parts.append("Custom microphone polar response = zeros(1,361)")
    else:
        parts.append("Custom microphone polar response = " + _one(_v))
    # Geometry：要填值或数据，取实例值或占位符
    _v = _get(values, "Geometry")
    if _v in (None, ''):
        parts.append("Array geometry = ULA")
    else:
        parts.append("Array geometry = " + _one(_v))
    # Number of elements：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of elements")
    if _v in (None, ''):
        parts.append("Number of array elements 2 for ULA arrays and 5 for = UCA arrays")
    else:
        parts.append("Number of array elements 2 for ULA arrays and 5 for = " + _one(_v))
    # Element spacing (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Element spacing (m)")
    if _v in (None, ''):
        parts.append("Spacing between array elements 0.5 for ULA arrays and = [0.5,0.5] for URA arrays")
    else:
        parts.append("Spacing between array elements 0.5 for ULA arrays and = " + _one(_v))
    # Array axis：选择量，按文档取值分支
    _v = _get(values, "Array axis")
    if _v is None:
        parts.append("Linear axis direction of = ULA y")
    elif _same(_v, "ULA y"):
        parts.append("Linear axis direction of = ULA y")
    elif _same(_v, "x"):
        parts.append("Linear axis direction of = x")
    elif _same(_v, "z"):
        parts.append("Linear axis direction of = z")
    else:
        parts.append("Linear axis direction of = " + _one(_v))
    # Array size：要填值或数据，取实例值或占位符
    _v = _get(values, "Array size")
    if _v in (None, ''):
        parts.append("Dimensions of URA array = [2,2]")
    else:
        parts.append("Dimensions of URA array = " + _one(_v))
    # Element lattice：选择量，按文档取值分支
    _v = _get(values, "Element lattice")
    if _v is None:
        parts.append("Lattice of URA element positions = Rectangular")
    elif _same(_v, "Rectangular"):
        parts.append("Lattice of URA element positions = Rectangular")
    elif _same(_v, "Triangular"):
        parts.append("Lattice of URA element positions = Triangular")
    else:
        parts.append("Lattice of URA element positions = " + _one(_v))
    # Array normal：选择量，按文档取值分支
    _v = _get(values, "Array normal")
    if _v is None:
        parts.append("Array normal direction x for URA arrays or z for = UCA arrays")
    elif _same(_v, "UCA arrays"):
        parts.append("Array normal direction x for URA arrays or z for = UCA arrays")
    elif _same(_v, "y"):
        parts.append("Array normal direction x for URA arrays or z for = y")
    else:
        parts.append("Array normal direction x for URA arrays or z for = " + _one(_v))
    # Radius of UCA (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radius of UCA (m)")
    if _v in (None, ''):
        parts.append("UCA array radius = 0.5")
    else:
        parts.append("UCA array radius = " + _one(_v))
    # Element positions (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Element positions (m)")
    if _v in (None, ''):
        parts.append("Positions of conformal array elements = [0;0;0]")
    else:
        parts.append("Positions of conformal array elements = " + _one(_v))
    # Element normals (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Element normals (deg)")
    if _v in (None, ''):
        parts.append("Direction of conformal array element normal vectors = [0;0]")
    else:
        parts.append("Direction of conformal array element normal vectors = " + _one(_v))
    # Taper：要填值或数据，取实例值或占位符
    _v = _get(values, "Taper")
    if _v in (None, ''):
        parts.append("Array element tapers = 1")
    else:
        parts.append("Array element tapers = " + _one(_v))
    # Subarray definition matrix：要填值或数据，取实例值或占位符
    _v = _get(values, "Subarray definition matrix")
    if _v not in (None, ''):
        parts.append("Define elements belonging to subarrays logical matrix = " + _one(_v))
    # Subarray steering method：选择量，按文档取值分支
    _v = _get(values, "Subarray steering method")
    if _v is None:
        parts.append("Specify subarray steering method = None")
    elif _same(_v, "None"):
        parts.append("Specify subarray steering method = None")
    elif _same(_v, "Phase"):
        parts.append("Specify subarray steering method = Phase")
    elif _same(_v, "Time"):
        parts.append("Specify subarray steering method = Time")
    else:
        parts.append("Specify subarray steering method = " + _one(_v))
    # Phase shifter frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase shifter frequency (Hz)")
    if _v in (None, ''):
        parts.append("Subarray phase shifting frequency = 3.0e8")
    else:
        parts.append("Subarray phase shifting frequency = " + _one(_v))
    # Number of bits in phase shifters：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bits in phase shifters")
    if _v in (None, ''):
        parts.append("Subarray steering phase shift quantization bits = 0")
    else:
        parts.append("Subarray steering phase shift quantization bits = " + _one(_v))
    # Subarrays layout：选择量，按文档取值分支
    _v = _get(values, "Subarrays layout")
    if _v is None:
        parts.append("Subarray position specification = Rectangular")
    elif _same(_v, "Rectangular"):
        parts.append("Subarray position specification = Rectangular")
    elif _same(_v, "Custom"):
        parts.append("Subarray position specification = Custom")
    else:
        parts.append("Subarray position specification = " + _one(_v))
    # Grid size：要填值或数据，取实例值或占位符
    _v = _get(values, "Grid size")
    if _v not in (None, ''):
        parts.append("Dimensions of rectangular subarray grid [1,2] = " + _one(_v))
    # Grid spacing (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Grid spacing (m)")
    if _v in (None, ''):
        parts.append("Spacing between subarrays on rectangular grid = Auto")
    else:
        parts.append("Spacing between subarrays on rectangular grid = " + _one(_v))
    # Subarray positions (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Subarray positions (m)")
    if _v in (None, ''):
        parts.append("Positions of subarrays = [0,0;0.5,0.5;0,0]")
    else:
        parts.append("Positions of subarrays = " + _one(_v))
    # Subarray normals：要填值或数据，取实例值或占位符
    _v = _get(values, "Subarray normals")
    if _v in (None, ''):
        parts.append("Direction of subarray normal vectors = [0,0;0,0]")
    else:
        parts.append("Direction of subarray normal vectors = " + _one(_v))

