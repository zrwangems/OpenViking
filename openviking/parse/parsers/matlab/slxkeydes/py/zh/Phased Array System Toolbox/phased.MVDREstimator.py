# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Phased Array System Toolbox/Direction of Arrival/ULA_MVDR_Spectrum.md
"""块描述：phased.MVDREstimator（Phased Array System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.MVDREstimator"
TITLE = "ULA MVDR Spectrum"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Direction of Arrival/ULA_MVDR_Spectrum.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "最小方差无失真响应 (MVDR) 空间谱估计器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "窄带 MVDR Spectrum 模块使用 MVDR 常规波束形成器扫描一定范围的方位角和俯仰角，以估计入射窄带信号的空间谱。该模块还可通过估计频谱峰值，选择性地计算指定数量信号的到达方向。此估计器也称为 Capon 估计器。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In", "input", "输入数据 complex-valued matrix"),
    ("Y", "output", "二维空间谱 real-valued matrix"),
    ("Ang", "output", "估计的到达方向 two-row real-valued matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Signal propagation speed (m/s)", "Signal propagation speed (m/s)", "信号传播速度", "value", "physconst('LightSpeed')"),
    ("Operating frequency (Hz)", "Operating frequency (Hz)", "系统工作频率", "value", "3e8"),
    ("Number of bits in phase shifters", "Number of bits in phase shifters", "相移量化位数", "value", "0"),
    ("Forward-backward averaging", "Forward-backward averaging", "启用前向-后向平均", "toggle", "off"),
    ("Azimuth scan angles (deg)", "Azimuth scan angles (deg)", "方位扫描角度 -90:90", "value", None),
    ("Elevation scan angles (deg)", "Elevation scan angles (deg)", "俯仰扫描角度 0", "value", None),
    ("Enable DOA output", "Enable DOA output", "通过输出端口输出到达方向", "toggle", "off"),
    ("Number of signals", "Number of signals", "预期到达信号数", "value", "1"),
    ("Simulate using", "Simulate using", "模块仿真方法 Interpreted", "choice", "Execution"),
    ("Expression", "Expression", "用于创建阵列的 MATLAB 表达式 Phased Array System Toolbox™ array System object", "value", None),
    ("Specify sensor array as", "Specify sensor array as", "指定阵列的方法 Array", "value", "(no subarrays)"),
    ("Element type", "Element type", "阵列阵元类型 Isotropic", "value", "Antenna"),
    ("Operating frequency range (Hz)", "Operating frequency range (Hz)", "天线或麦克风阵元的工作频率范围", "value", "[0,1e20]"),
    ("Baffle the back of the element", "Baffle the back of the element", "将 Isotropic Antenna 阵元或 Omni Microphone 阵元的后向响应设置为零", "toggle", "off"),
    ("Null axis direction", "Null axis direction", "零轴方向", "choice", "-x"),
    ("Exponent of cosine pattern", "Exponent of cosine pattern", "方位角和俯仰角余弦方向图的指数", "value", "[1.5 1.5]"),
    ("Operating frequency vector (Hz)", "Operating frequency vector (Hz)", "自定义天线或麦克风阵元的工作频率范围", "value", "[0,1e20]"),
    ("Frequency responses (dB)", "Frequency responses (dB)", "天线和麦克风频率响应", "value", "[0,0]"),
    ("Input Pattern Coordinate System", "Input Pattern Coordinate System", "自定义天线方向图的坐标系", "choice", "az-el"),
    ("Azimuth angles (deg)", "Azimuth angles (deg)", "天线辐射方向图的方位角", "value", "[-180:180]"),
    ("Elevation angles (deg)", "Elevation angles (deg)", "天线辐射方向图的俯仰角", "value", "[-90:90]"),
    ("Phi Angles (deg)", "Phi Angles (deg)", "自定义天线辐射方向图的", "value", "0:360"),
    ("Theta Angles (deg)", "Theta Angles (deg)", "自定义天线辐射方向图的", "value", "0:180"),
    ("Magnitude pattern (dB)", "Magnitude pattern (dB)", "组合天线辐射方向图的幅值", "value", "zeros(181,361)"),
    ("Phase pattern (deg)", "Phase pattern (deg)", "自定义天线辐射相位方向图", "value", "zeros(181,361)"),
    ("Align element normal with array normal", "Align element normal with array normal", "将阵元法线与阵列法线对齐", "toggle", "on"),
    ("Radiation pattern beamwidth (deg)", "Radiation pattern beamwidth (deg)", "辐射方向图波束宽度 [10,10]", "value", None),
    ("Polar pattern frequencies (Hz)", "Polar pattern frequencies (Hz)", "极性图麦克风响应频率", "value", "1e3"),
    ("Polar pattern angles (deg)", "Polar pattern angles (deg)", "极性图响应角度", "value", "[-180:180]"),
    ("Polar pattern (dB)", "Polar pattern (dB)", "自定义麦克风极性响应", "value", "zeros(1,361)"),
    ("Geometry", "Geometry", "阵列几何结构", "value", "ULA"),
    ("Number of elements", "Number of elements", "阵列阵元数 2 for ULA arrays and 5 for", "value", "UCA arrays"),
    ("Element spacing (m)", "Element spacing (m)", "阵列阵元间距 0.5 for ULA arrays and", "value", "[0.5,0.5] for URA arrays"),
    ("Array axis", "Array axis", "ULA 的线性轴方向", "choice", "ULA y"),
    ("Array size", "Array size", "URA 阵列的维度", "value", "[2,2]"),
    ("Element lattice", "Element lattice", "URA 阵元位置的格点", "choice", "Rectangular"),
    ("Array normal", "Array normal", "阵列法线方向 x for URA arrays or z for", "choice", "UCA arrays"),
    ("Radius of UCA (m)", "Radius of UCA (m)", "UCA 阵列半径", "value", "0.5"),
    ("Element positions (m)", "Element positions (m)", "共形阵列阵元的位置", "value", "[0;0;0]"),
    ("Element normals (deg)", "Element normals (deg)", "共形阵列阵元法向量方向", "value", "[0;0]"),
    ("Taper", "Taper", "阵列阵元渐削", "value", "1"),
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
    # Signal propagation speed (m/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Signal propagation speed (m/s)")
    if _v in (None, ''):
        parts.append("信号传播速度 = physconst('LightSpeed')")
    else:
        parts.append("信号传播速度 = " + _one(_v))
    # Operating frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating frequency (Hz)")
    if _v in (None, ''):
        parts.append("系统工作频率 = 3e8")
    else:
        parts.append("系统工作频率 = " + _one(_v))
    # Number of bits in phase shifters：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bits in phase shifters")
    if _v in (None, ''):
        parts.append("相移量化位数 = 0")
    else:
        parts.append("相移量化位数 = " + _one(_v))
    # Forward-backward averaging：开关量，if/else 分支
    _v = _get(values, "Forward-backward averaging")
    if _v is None:
        parts.append("启用前向-后向平均 = 关")
    elif _on(_v):
        parts.append("启用前向-后向平均 = 开")
    else:
        parts.append("启用前向-后向平均 = 关")
    # Azimuth scan angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth scan angles (deg)")
    if _v not in (None, ''):
        parts.append("方位扫描角度 -90:90 = " + _one(_v))
    # Elevation scan angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation scan angles (deg)")
    if _v not in (None, ''):
        parts.append("俯仰扫描角度 0 = " + _one(_v))
    # Enable DOA output：开关量，if/else 分支
    _v = _get(values, "Enable DOA output")
    if _v is None:
        parts.append("通过输出端口输出到达方向 = 关")
    elif _on(_v):
        parts.append("通过输出端口输出到达方向 = 开")
    else:
        parts.append("通过输出端口输出到达方向 = 关")
    # Number of signals：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of signals")
    if _v in (None, ''):
        parts.append("预期到达信号数 = 1")
    else:
        parts.append("预期到达信号数 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("模块仿真方法 Interpreted = Execution")
    elif _same(_v, "Execution"):
        parts.append("模块仿真方法 Interpreted = Execution")
    elif _same(_v, "Code Generation"):
        parts.append("模块仿真方法 Interpreted = Code Generation")
    else:
        parts.append("模块仿真方法 Interpreted = " + _one(_v))
    # Expression：要填值或数据，取实例值或占位符
    _v = _get(values, "Expression")
    if _v not in (None, ''):
        parts.append("用于创建阵列的 MATLAB 表达式 Phased Array System Toolbox™ array System object = " + _one(_v))
    # Specify sensor array as：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify sensor array as")
    if _v in (None, ''):
        parts.append("指定阵列的方法 Array = (no subarrays)")
    else:
        parts.append("指定阵列的方法 Array = " + _one(_v))
    # Element type：要填值或数据，取实例值或占位符
    _v = _get(values, "Element type")
    if _v in (None, ''):
        parts.append("阵列阵元类型 Isotropic = Antenna")
    else:
        parts.append("阵列阵元类型 Isotropic = " + _one(_v))
    # Operating frequency range (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating frequency range (Hz)")
    if _v in (None, ''):
        parts.append("天线或麦克风阵元的工作频率范围 = [0,1e20]")
    else:
        parts.append("天线或麦克风阵元的工作频率范围 = " + _one(_v))
    # Baffle the back of the element：开关量，if/else 分支
    _v = _get(values, "Baffle the back of the element")
    if _v is None:
        parts.append("将 Isotropic Antenna 阵元或 Omni Microphone 阵元的后向响应设置为零 = 关")
    elif _on(_v):
        parts.append("将 Isotropic Antenna 阵元或 Omni Microphone 阵元的后向响应设置为零 = 开")
    else:
        parts.append("将 Isotropic Antenna 阵元或 Omni Microphone 阵元的后向响应设置为零 = 关")
    # Null axis direction：选择量，按文档取值分支
    _v = _get(values, "Null axis direction")
    if _v is None:
        parts.append("零轴方向 = -x")
    elif _same(_v, "-x"):
        parts.append("零轴方向 = -x")
    elif _same(_v, "+x"):
        parts.append("零轴方向 = +x")
    elif _same(_v, "+y"):
        parts.append("零轴方向 = +y")
    elif _same(_v, "-y"):
        parts.append("零轴方向 = -y")
    elif _same(_v, "+z"):
        parts.append("零轴方向 = +z")
    elif _same(_v, "-z"):
        parts.append("零轴方向 = -z")
    else:
        parts.append("零轴方向 = " + _one(_v))
    # Exponent of cosine pattern：要填值或数据，取实例值或占位符
    _v = _get(values, "Exponent of cosine pattern")
    if _v in (None, ''):
        parts.append("方位角和俯仰角余弦方向图的指数 = [1.5 1.5]")
    else:
        parts.append("方位角和俯仰角余弦方向图的指数 = " + _one(_v))
    # Operating frequency vector (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating frequency vector (Hz)")
    if _v in (None, ''):
        parts.append("自定义天线或麦克风阵元的工作频率范围 = [0,1e20]")
    else:
        parts.append("自定义天线或麦克风阵元的工作频率范围 = " + _one(_v))
    # Frequency responses (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Frequency responses (dB)")
    if _v in (None, ''):
        parts.append("天线和麦克风频率响应 = [0,0]")
    else:
        parts.append("天线和麦克风频率响应 = " + _one(_v))
    # Input Pattern Coordinate System：选择量，按文档取值分支
    _v = _get(values, "Input Pattern Coordinate System")
    if _v is None:
        parts.append("自定义天线方向图的坐标系 = az-el")
    elif _same(_v, "az-el"):
        parts.append("自定义天线方向图的坐标系 = az-el")
    elif _same(_v, "phi-theta"):
        parts.append("自定义天线方向图的坐标系 = phi-theta")
    else:
        parts.append("自定义天线方向图的坐标系 = " + _one(_v))
    # Azimuth angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Azimuth angles (deg)")
    if _v in (None, ''):
        parts.append("天线辐射方向图的方位角 = [-180:180]")
    else:
        parts.append("天线辐射方向图的方位角 = " + _one(_v))
    # Elevation angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Elevation angles (deg)")
    if _v in (None, ''):
        parts.append("天线辐射方向图的俯仰角 = [-90:90]")
    else:
        parts.append("天线辐射方向图的俯仰角 = " + _one(_v))
    # Phi Angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phi Angles (deg)")
    if _v in (None, ''):
        parts.append("自定义天线辐射方向图的 = Phi 角坐标 0:360")
    else:
        parts.append("自定义天线辐射方向图的 = " + _one(_v))
    # Theta Angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Theta Angles (deg)")
    if _v in (None, ''):
        parts.append("自定义天线辐射方向图的 = Theta 角坐标 0:180")
    else:
        parts.append("自定义天线辐射方向图的 = " + _one(_v))
    # Magnitude pattern (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnitude pattern (dB)")
    if _v in (None, ''):
        parts.append("组合天线辐射方向图的幅值 = zeros(181,361)")
    else:
        parts.append("组合天线辐射方向图的幅值 = " + _one(_v))
    # Phase pattern (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase pattern (deg)")
    if _v in (None, ''):
        parts.append("自定义天线辐射相位方向图 = zeros(181,361)")
    else:
        parts.append("自定义天线辐射相位方向图 = " + _one(_v))
    # Align element normal with array normal：开关量，if/else 分支
    _v = _get(values, "Align element normal with array normal")
    if _v is None:
        parts.append("将阵元法线与阵列法线对齐 = 开")
    elif _on(_v):
        parts.append("将阵元法线与阵列法线对齐 = 开")
    else:
        parts.append("将阵元法线与阵列法线对齐 = 关")
    # Radiation pattern beamwidth (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radiation pattern beamwidth (deg)")
    if _v not in (None, ''):
        parts.append("辐射方向图波束宽度 [10,10] = " + _one(_v))
    # Polar pattern frequencies (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Polar pattern frequencies (Hz)")
    if _v in (None, ''):
        parts.append("极性图麦克风响应频率 = 1e3")
    else:
        parts.append("极性图麦克风响应频率 = " + _one(_v))
    # Polar pattern angles (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Polar pattern angles (deg)")
    if _v in (None, ''):
        parts.append("极性图响应角度 = [-180:180]")
    else:
        parts.append("极性图响应角度 = " + _one(_v))
    # Polar pattern (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Polar pattern (dB)")
    if _v in (None, ''):
        parts.append("自定义麦克风极性响应 = zeros(1,361)")
    else:
        parts.append("自定义麦克风极性响应 = " + _one(_v))
    # Geometry：要填值或数据，取实例值或占位符
    _v = _get(values, "Geometry")
    if _v in (None, ''):
        parts.append("阵列几何结构 = ULA")
    else:
        parts.append("阵列几何结构 = " + _one(_v))
    # Number of elements：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of elements")
    if _v in (None, ''):
        parts.append("阵列阵元数 2 for ULA arrays and 5 for = UCA arrays")
    else:
        parts.append("阵列阵元数 2 for ULA arrays and 5 for = " + _one(_v))
    # Element spacing (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Element spacing (m)")
    if _v in (None, ''):
        parts.append("阵列阵元间距 0.5 for ULA arrays and = [0.5,0.5] for URA arrays")
    else:
        parts.append("阵列阵元间距 0.5 for ULA arrays and = " + _one(_v))
    # Array axis：选择量，按文档取值分支
    _v = _get(values, "Array axis")
    if _v is None:
        parts.append("ULA 的线性轴方向 = y")
    elif _same(_v, "ULA y"):
        parts.append("ULA 的线性轴方向 = y")
    elif _same(_v, "x"):
        parts.append("ULA 的线性轴方向 = x")
    elif _same(_v, "z"):
        parts.append("ULA 的线性轴方向 = z")
    else:
        parts.append("ULA 的线性轴方向 = " + _one(_v))
    # Array size：要填值或数据，取实例值或占位符
    _v = _get(values, "Array size")
    if _v in (None, ''):
        parts.append("URA 阵列的维度 = [2,2]")
    else:
        parts.append("URA 阵列的维度 = " + _one(_v))
    # Element lattice：选择量，按文档取值分支
    _v = _get(values, "Element lattice")
    if _v is None:
        parts.append("URA 阵元位置的格点 = Rectangular")
    elif _same(_v, "Rectangular"):
        parts.append("URA 阵元位置的格点 = Rectangular")
    elif _same(_v, "Triangular"):
        parts.append("URA 阵元位置的格点 = Triangular")
    else:
        parts.append("URA 阵元位置的格点 = " + _one(_v))
    # Array normal：选择量，按文档取值分支
    _v = _get(values, "Array normal")
    if _v is None:
        parts.append("阵列法线方向 x for URA arrays or z for = UCA arrays")
    elif _same(_v, "UCA arrays"):
        parts.append("阵列法线方向 x for URA arrays or z for = UCA arrays")
    elif _same(_v, "y"):
        parts.append("阵列法线方向 x for URA arrays or z for = y")
    else:
        parts.append("阵列法线方向 x for URA arrays or z for = " + _one(_v))
    # Radius of UCA (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Radius of UCA (m)")
    if _v in (None, ''):
        parts.append("UCA 阵列半径 = 0.5")
    else:
        parts.append("UCA 阵列半径 = " + _one(_v))
    # Element positions (m)：要填值或数据，取实例值或占位符
    _v = _get(values, "Element positions (m)")
    if _v in (None, ''):
        parts.append("共形阵列阵元的位置 = [0;0;0]")
    else:
        parts.append("共形阵列阵元的位置 = " + _one(_v))
    # Element normals (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Element normals (deg)")
    if _v in (None, ''):
        parts.append("共形阵列阵元法向量方向 = [0;0]")
    else:
        parts.append("共形阵列阵元法向量方向 = " + _one(_v))
    # Taper：要填值或数据，取实例值或占位符
    _v = _get(values, "Taper")
    if _v in (None, ''):
        parts.append("阵列阵元渐削 = 1")
    else:
        parts.append("阵列阵元渐削 = " + _one(_v))

