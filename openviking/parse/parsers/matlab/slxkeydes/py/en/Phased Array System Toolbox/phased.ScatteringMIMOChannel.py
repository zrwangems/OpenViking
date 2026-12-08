# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/en/Phased Array System Toolbox/Environment and Target/Scattering_MIMO_Channel.md
"""块描述：phased.ScatteringMIMOChannel（Phased Array System Toolbox，英文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.ScatteringMIMOChannel"
TITLE = "Scattering MIMO Channel"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "en"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Environment and Target/Scattering_MIMO_Channel.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "Scattering MIMO propagation channel"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "The Scattering MIMO Channel models a 3-D multipath propagation channel in which radiated signals from a transmitting array are reflected from multiple scatters back towards a receiving array."

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "Transmitted narrowband signal M -by- N t complex-valued matrix"),
    ("XH", "input", "Transmitted narrowband H-polarization signal M -by- N t complex-valued matrix"),
    ("XV", "input", "Transmitted narrowband V-polarization signal M -by- N t complex-valued matrix"),
    ("TxPos", "input", "Position of transmitting antenna array 3-by-1 real-valued column vector"),
    ("TxVel", "input", "Velocity of transmitting antenna array 3-by-1 real-valued column vector"),
    ("TxAxes", "input", "Axes orientation of transmitting antenna array 3-by-3 real orthonormal matrix"),
    ("RxPos", "input", "Position of receiving antenna array 3-by-1 real-valued column vector"),
    ("RxVel", "input", "Velocity of receiving antenna array 3-by-1 real-valued column vector"),
    ("RxAxes", "input", "Axes orientation of receiving antenna array 3-by-3 real orthonormal matrix"),
    ("ScatPos", "input", "Positions of scatterers 3-by- N s real-valued matrix"),
    ("ScatVel", "input", "Velocities of scatterers 3-by- N s real-valued matrix"),
    ("ScatCoef", "input", "Scattering coefficients 1-by- N s complex-valued row vector"),
    ("Y", "output", "Received narrowband signal M -by- N r complex-valued matrix"),
    ("YH", "output", "Received narrowband H-polarization signal complex-valued M -by- N r matrix"),
    ("YV", "output", "Received narrowband V-polarization signal complex-valued M -by- N r matrix"),
    ("CS", "output", "Channel response N t -by- N r -by- N s complex-valued MATLAB ® array"),
    ("Tau", "output", "Path delays 1-by- N s real-valued vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Propagation speed (m/s)", "Propagation speed (m/s)", "Signal propagation speed", "value", "physconst('LightSpeed')"),
    ("Signal carrier frequency (Hz)", "Signal carrier frequency (Hz)", "Signal carrier frequency", "value", "3e8"),
    ("Polarization configuration", "Polarization configuration", "Polarization configuration", "choice", "None"),
    ("Specify atmospheric parameters", "Specify atmospheric parameters", "Enable atmospheric attenuation model", "toggle", "off"),
    ("Temperature (degrees Celsius)", "Temperature (degrees Celsius)", "Ambient temperature", "value", "15"),
    ("Dry air pressure (Pa)", "Dry air pressure (Pa)", "Atmospheric dry air pressure", "value", "101.325e3"),
    ("Water vapour density (g/m^3)", "Water vapour density (g/m^3)", "Atmospheric water vapor density", "value", "7.5"),
    ("Liquid water density (g/m^3)", "Liquid water density (g/m^3)", "Liquid water density", "value", "0.0"),
    ("Rain rate (mm/hr)", "Rain rate (mm/hr)", "Rainfall rate", "value", "0.0"),
    ("Inherit sample rate", "Inherit sample rate", "Inherit sample rate from upstream blocks", "toggle", "on"),
    ("Sample rate (Hz)", "Sample rate (Hz)", "Sampling rate of signal", "value", "1e6"),
    ("Simulate direct path propagation", "Simulate direct path propagation", "Enable propagation along direct path", "toggle", "off"),
    ("Maximum delay (s)", "Maximum delay (s)", "Maximum signal delay", "value", "10e-6"),
    ("Output channel response", "Output channel response", "Enable output of channel response", "toggle", "off"),
    ("Simulate using", "Simulate using", "Block simulation method Interpreted", "choice", "Execution"),
    ("Specify sensor array as", "Specify sensor array as", "Method to specify array Array", "value", "(no subarrays)"),
    ("Expression", "Expression", "MATLAB expression used to create an array Phased Array System Toolbox™ array System object", "value", None),
    ("Element type", "Element type", "Array element types Isotropic", "choice", "Antenna"),
    ("Operating frequency range (Hz)", "Operating frequency range (Hz)", "Operating frequency range of the antenna or microphone element", "value", "[0,1e20]"),
    ("Operating frequency vector (Hz)", "Operating frequency vector (Hz)", "Operating frequency range of custom antenna or microphone elements", "value", "[0,1e20]"),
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
    ("Source of transmit array motion", "Source of transmit array motion", "Specify the source of the transmitting array motion parameters", "choice", "Property"),
    ("Position of the transmit array (m)", "Position of the transmit array (m)", "Position of transmitting array", "value", "[0;0;0]"),
    ("Orientation of the transmit array", "Orientation of the transmit array", "Set the orientation of transmitting array axes", "value", "eye(3,3)"),
    ("Source of receive array motion", "Source of receive array motion", "Specify the source of the receiving array motion parameters", "choice", "Property"),
    ("Position of the receive array (m)", "Position of the receive array (m)", "Position of receiving array", "value", "[physconst('LightSpeed' )/1e5; 0;0]"),
    ("Orientation of the receive array", "Orientation of the receive array", "Set the orientation of receiving array axes", "value", "eye(3,3)"),
    ("Scatterer specification", "Scatterer specification", "Specify source of scatterer parameters", "choice", "Auto"),
    ("Number of scatterers", "Number of scatterers", "Number of scatterers", "value", "1"),
    ("Boundary of scatterer positions", "Boundary of scatterer positions", "Constrain scatterer positions within a boundary", "value", "[0,1000]"),
    ("Positions of scatterers (m)", "Positions of scatterers (m)", "Positions of scatterers", "value", "[physconst('LightSpeed' )*5e-6;0;0]"),
    ("ScattererCoefficient", "ScattererCoefficient", "Scattering coefficients", "value", "1"),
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
    # Propagation speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Propagation speed (m/s)")
    if _v in (None, ''):
        parts.append("Signal propagation speed = physconst('LightSpeed')")
    else:
        parts.append("Signal propagation speed = " + _one(_v))
    # Signal carrier frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal carrier frequency (Hz)")
    if _v in (None, ''):
        parts.append("Signal carrier frequency = 3e8")
    else:
        parts.append("Signal carrier frequency = " + _one(_v))
    # Polarization configuration：选择量，按文档取值分支
    _v = _get(values, "Polarization configuration")
    if _v is None:
        parts.append("Polarization configuration = None")
    elif _same(_v, "None"):
        parts.append("Polarization configuration = None")
    elif _same(_v, "Combined"):
        parts.append("Polarization configuration = Combined")
    elif _same(_v, "Dual"):
        parts.append("Polarization configuration = Dual")
    else:
        parts.append("Polarization configuration = " + _one(_v))
    # Specify atmospheric parameters：开关量，if/else 分支
    _v = _get(values, "Specify atmospheric parameters")
    if _v is None:
        parts.append("Enable atmospheric attenuation model = off")
    elif _on(_v):
        parts.append("Enable atmospheric attenuation model = on")
    else:
        parts.append("Enable atmospheric attenuation model = off")
    # Temperature (degrees Celsius)：要填值或数据，取实例值或占位符
    _v = _get(values, "Temperature (degrees Celsius)")
    if _v in (None, ''):
        parts.append("Ambient temperature = 15")
    else:
        parts.append("Ambient temperature = " + _one(_v))
    # Dry air pressure (Pa)：要填值或数据，取实例值或占位符
    _v = _get(values, "Dry air pressure (Pa)")
    if _v in (None, ''):
        parts.append("Atmospheric dry air pressure = 101.325e3")
    else:
        parts.append("Atmospheric dry air pressure = " + _one(_v))
    # Water vapour density (g/m^3)：要填值或数据，取实例值或占位符
    _v = _get(values, "Water vapour density (g/m^3)")
    if _v in (None, ''):
        parts.append("Atmospheric water vapor density = 7.5")
    else:
        parts.append("Atmospheric water vapor density = " + _one(_v))
    # Liquid water density (g/m^3)：要填值或数据，取实例值或占位符
    _v = _get(values, "Liquid water density (g/m^3)")
    if _v in (None, ''):
        parts.append("Liquid water density = 0.0")
    else:
        parts.append("Liquid water density = " + _one(_v))
    # Rain rate (mm/hr)：要填值或数据，取实例值或占位符
    _v = _get(values, "Rain rate (mm/hr)")
    if _v in (None, ''):
        parts.append("Rainfall rate = 0.0")
    else:
        parts.append("Rainfall rate = " + _one(_v))
    # Inherit sample rate：开关量，if/else 分支
    _v = _get(values, "Inherit sample rate")
    if _v is None:
        parts.append("Inherit sample rate from upstream blocks = on")
    elif _on(_v):
        parts.append("Inherit sample rate from upstream blocks = on")
    else:
        parts.append("Inherit sample rate from upstream blocks = off")
    # Sample rate (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample rate (Hz)")
    if _v in (None, ''):
        parts.append("Sampling rate of signal = 1e6")
    else:
        parts.append("Sampling rate of signal = " + _one(_v))
    # Simulate direct path propagation：开关量，if/else 分支
    _v = _get(values, "Simulate direct path propagation")
    if _v is None:
        parts.append("Enable propagation along direct path = off")
    elif _on(_v):
        parts.append("Enable propagation along direct path = on")
    else:
        parts.append("Enable propagation along direct path = off")
    # Maximum delay (s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum delay (s)")
    if _v in (None, ''):
        parts.append("Maximum signal delay = 10e-6")
    else:
        parts.append("Maximum signal delay = " + _one(_v))
    # Output channel response：开关量，if/else 分支
    _v = _get(values, "Output channel response")
    if _v is None:
        parts.append("Enable output of channel response = off")
    elif _on(_v):
        parts.append("Enable output of channel response = on")
    else:
        parts.append("Enable output of channel response = off")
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
        parts.append("Operating frequency range of the antenna or microphone element = [0,1e20]")
    else:
        parts.append("Operating frequency range of the antenna or microphone element = " + _one(_v))
    # Operating frequency vector (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating frequency vector (Hz)")
    if _v in (None, ''):
        parts.append("Operating frequency range of custom antenna or microphone elements = [0,1e20]")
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
    # Source of transmit array motion：选择量，按文档取值分支
    _v = _get(values, "Source of transmit array motion")
    if _v is None:
        parts.append("Specify the source of the transmitting array motion parameters = Property")
    elif _same(_v, "Property"):
        parts.append("Specify the source of the transmitting array motion parameters = Property")
    elif _same(_v, "Input port"):
        parts.append("Specify the source of the transmitting array motion parameters = Input port")
    else:
        parts.append("Specify the source of the transmitting array motion parameters = " + _one(_v))
    # Position of the transmit array (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Position of the transmit array (m)")
    if _v in (None, ''):
        parts.append("Position of transmitting array = [0;0;0]")
    else:
        parts.append("Position of transmitting array = " + _one(_v))
    # Orientation of the transmit array：要填值或数据，取实例值或占位符
    _v = _get(values, "Orientation of the transmit array")
    if _v in (None, ''):
        parts.append("Set the orientation of transmitting array axes = eye(3,3)")
    else:
        parts.append("Set the orientation of transmitting array axes = " + _one(_v))
    # Source of receive array motion：选择量，按文档取值分支
    _v = _get(values, "Source of receive array motion")
    if _v is None:
        parts.append("Specify the source of the receiving array motion parameters = Property")
    elif _same(_v, "Property"):
        parts.append("Specify the source of the receiving array motion parameters = Property")
    elif _same(_v, "Input port"):
        parts.append("Specify the source of the receiving array motion parameters = Input port")
    else:
        parts.append("Specify the source of the receiving array motion parameters = " + _one(_v))
    # Position of the receive array (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Position of the receive array (m)")
    if _v in (None, ''):
        parts.append("Position of receiving array = [physconst('LightSpeed' )/1e5; 0;0]")
    else:
        parts.append("Position of receiving array = " + _one(_v))
    # Orientation of the receive array：要填值或数据，取实例值或占位符
    _v = _get(values, "Orientation of the receive array")
    if _v in (None, ''):
        parts.append("Set the orientation of receiving array axes = eye(3,3)")
    else:
        parts.append("Set the orientation of receiving array axes = " + _one(_v))
    # Scatterer specification：选择量，按文档取值分支
    _v = _get(values, "Scatterer specification")
    if _v is None:
        parts.append("Specify source of scatterer parameters = Auto")
    elif _same(_v, "Auto"):
        parts.append("Specify source of scatterer parameters = Auto")
    elif _same(_v, "Property"):
        parts.append("Specify source of scatterer parameters = Property")
    elif _same(_v, "Input port"):
        parts.append("Specify source of scatterer parameters = Input port")
    else:
        parts.append("Specify source of scatterer parameters = " + _one(_v))
    # Number of scatterers：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of scatterers")
    if _v in (None, ''):
        parts.append("Number of scatterers = 1")
    else:
        parts.append("Number of scatterers = " + _one(_v))
    # Boundary of scatterer positions：要填值或数据，取实例值或占位符
    _v = _get(values, "Boundary of scatterer positions")
    if _v in (None, ''):
        parts.append("Constrain scatterer positions within a boundary = [0,1000]")
    else:
        parts.append("Constrain scatterer positions within a boundary = " + _one(_v))
    # Positions of scatterers (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Positions of scatterers (m)")
    if _v in (None, ''):
        parts.append("Positions of scatterers = [physconst('LightSpeed' )*5e-6;0;0]")
    else:
        parts.append("Positions of scatterers = " + _one(_v))
    # ScattererCoefficient：要填值或数据，取实例值或占位符
    _v = _get(values, "ScattererCoefficient")
    if _v in (None, ''):
        parts.append("Scattering coefficients = 1")
    else:
        parts.append("Scattering coefficients = " + _one(_v))

