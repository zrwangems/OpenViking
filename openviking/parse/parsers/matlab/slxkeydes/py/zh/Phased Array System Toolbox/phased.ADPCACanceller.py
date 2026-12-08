# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Phased Array System Toolbox/Space-Time Adaptive Processing/ADPCA_Canceller.md
"""块描述：phased.ADPCACanceller（Phased Array System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "phased.ADPCACanceller"
TITLE = "ADPCA Canceller"
TOOLBOX = "Phased Array System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Phased Array System Toolbox/Space-Time Adaptive Processing/ADPCA_Canceller.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "用于均匀线阵的自适应位移相位中心阵列 (ADPCA) 脉冲对消器"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "ADPCA Canceller 模块使用位移相位中心阵列脉冲对消器对入射到均匀线阵上的杂波进行滤波。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("X", "input", "输入信号 M -by- N -by- P complex-valued matrix"),
    ("Idx", "input", "距离单元索引 positive integer"),
    ("PRF", "input", "脉冲重复频率 positive scalar"),
    ("Ang", "input", "目标方向 2 -by- 1 real-valued vector"),
    ("Dop", "input", "目标多普勒频率 scalar"),
    ("Y", "output", "波束成形输出 M -by-1 complex-valued vector"),
    ("W", "output", "处理权重 length N * P complex-valued vector"),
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
    ("Specify PRF as", "Specify PRF as", "PRF 值的来源", "choice", "Property"),
    ("Pulse repetition frequency (Hz)", "Pulse repetition frequency (Hz)", "脉冲重复频率", "value", "1"),
    ("Specify direction as", "Specify direction as", "指定目标方向的来源", "choice", "Property"),
    ("Receiving mainlobe direction (deg)", "Receiving mainlobe direction (deg)", "阵列主瓣的指向方向", "value", "[0;0]"),
    ("Number of bits in phase shifters", "Number of bits in phase shifters", "相移量化位数", "value", "0"),
    ("Specify targeting Doppler as", "Specify targeting Doppler as", "目标 Doppler 的来源", "choice", "Property"),
    ("Targeting Doppler (Hz)", "Targeting Doppler (Hz)", "STAP 处理器的目标", "value", "STAP processor 0"),
    ("Number of guard cells", "Number of guard cells", "用于训练的保护单元数", "value", "2"),
    ("Number of training cells", "Number of training cells", "用于训练的单元数", "value", "2"),
    ("Enable weights output", "Enable weights output", "输出波束成形器权重的选项", "toggle", "off"),
    ("Output pre-Doppler result", "Output pre-Doppler result", "在 Doppler 滤波之前输出结果", "toggle", "on"),
    ("Simulate using", "Simulate using", "模块仿真方法 Interpreted", "choice", "Execution"),
    ("Specify sensor array as", "Specify sensor array as", "指定阵列的方法 Array", "value", "(no subarrays)"),
    ("Expression", "Expression", "用于创建阵列的 MATLAB 表达式 Phased Array System Toolbox™ array System object", "value", None),
    ("Element type", "Element type", "阵列阵元类型 Isotropic", "choice", "Antenna"),
    ("Operating frequency range (Hz)", "Operating frequency range (Hz)", "天线或麦克风阵元的工作频率范围", "value", "[0,1e20]"),
    ("Operating frequency vector (Hz)", "Operating frequency vector (Hz)", "自定义天线或麦克风阵元的工作频率范围", "value", "[0,1e20]"),
    ("Baffle the back of the element", "Baffle the back of the element", "将 Isotropic Antenna 阵元或 Omni Microphone 阵元的后向响应设置为零", "toggle", "off"),
    ("Exponent of cosine pattern", "Exponent of cosine pattern", "方位角和俯仰角余弦方向图的指数", "value", "[1.5 1.5]"),
    ("Frequency responses (dB)", "Frequency responses (dB)", "天线和麦克风频率响应", "value", "[0,0]"),
    ("Input Pattern Coordinate System", "Input Pattern Coordinate System", "自定义天线方向图的坐标系", "choice", "az-el"),
    ("Azimuth angles (deg)", "Azimuth angles (deg)", "天线辐射方向图的方位角", "value", "[-180:180]"),
    ("Elevation angles (deg)", "Elevation angles (deg)", "天线辐射方向图的俯仰角", "value", "[-90:90]"),
    ("Phi Angles (deg)", "Phi Angles (deg)", "自定义天线辐射方向图的", "value", "0:360"),
    ("Theta Angles (deg)", "Theta Angles (deg)", "自定义天线辐射方向图的", "value", "0:180"),
    ("Magnitude pattern (dB)", "Magnitude pattern (dB)", "组合天线辐射方向图的幅值", "value", "zeros(181,361)"),
    ("Phase pattern (deg)", "Phase pattern (deg)", "自定义天线辐射相位方向图", "value", "zeros(181,361)"),
    ("MatchArrayNormal", "MatchArrayNormal", "将天线阵元旋转到阵列法向", "toggle", "on"),
    ("Polar pattern frequencies (Hz)", "Polar pattern frequencies (Hz)", "极性图麦克风响应频率", "value", "1e3"),
    ("Polar pattern angles (deg)", "Polar pattern angles (deg)", "极性图响应角度", "value", "[-180:180]"),
    ("Polar pattern (dB)", "Polar pattern (dB)", "自定义麦克风极性响应", "value", "zeros(1,361)"),
    ("Number of elements", "Number of elements", "U 方向上的阵元数", "value", "U 2"),
    ("Element spacing", "Element spacing", "ULA 阵元之间的距离", "value", "ULA elements 0.5"),
    ("Array axis", "Array axis", "ULA 的线性轴方向", "choice", "ULA y"),
    ("Taper", "Taper", "ULA 阵列锥化", "value", "1"),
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
    # Specify PRF as：选择量，按文档取值分支
    _v = _get(values, "Specify PRF as")
    if _v is None:
        parts.append("PRF 值的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("PRF 值的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("PRF 值的来源 = Input port")
    else:
        parts.append("PRF 值的来源 = " + _one(_v))
    # Pulse repetition frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Pulse repetition frequency (Hz)")
    if _v in (None, ''):
        parts.append("脉冲重复频率 = 1")
    else:
        parts.append("脉冲重复频率 = " + _one(_v))
    # Specify direction as：选择量，按文档取值分支
    _v = _get(values, "Specify direction as")
    if _v is None:
        parts.append("指定目标方向的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("指定目标方向的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("指定目标方向的来源 = Input port")
    else:
        parts.append("指定目标方向的来源 = " + _one(_v))
    # Receiving mainlobe direction (deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Receiving mainlobe direction (deg)")
    if _v in (None, ''):
        parts.append("阵列主瓣的指向方向 = [0;0]")
    else:
        parts.append("阵列主瓣的指向方向 = " + _one(_v))
    # Number of bits in phase shifters：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of bits in phase shifters")
    if _v in (None, ''):
        parts.append("相移量化位数 = 0")
    else:
        parts.append("相移量化位数 = " + _one(_v))
    # Specify targeting Doppler as：选择量，按文档取值分支
    _v = _get(values, "Specify targeting Doppler as")
    if _v is None:
        parts.append("目标 Doppler 的来源 = Property")
    elif _same(_v, "Property"):
        parts.append("目标 Doppler 的来源 = Property")
    elif _same(_v, "Input port"):
        parts.append("目标 Doppler 的来源 = Input port")
    else:
        parts.append("目标 Doppler 的来源 = " + _one(_v))
    # Targeting Doppler (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Targeting Doppler (Hz)")
    if _v in (None, ''):
        parts.append("STAP 处理器的目标 = Doppler 0")
    else:
        parts.append("STAP 处理器的目标 = " + _one(_v))
    # Number of guard cells：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of guard cells")
    if _v in (None, ''):
        parts.append("用于训练的保护单元数 = 2")
    else:
        parts.append("用于训练的保护单元数 = " + _one(_v))
    # Number of training cells：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of training cells")
    if _v in (None, ''):
        parts.append("用于训练的单元数 = 2")
    else:
        parts.append("用于训练的单元数 = " + _one(_v))
    # Enable weights output：开关量，if/else 分支
    _v = _get(values, "Enable weights output")
    if _v is None:
        parts.append("输出波束成形器权重的选项 = 关")
    elif _on(_v):
        parts.append("输出波束成形器权重的选项 = 开")
    else:
        parts.append("输出波束成形器权重的选项 = 关")
    # Output pre-Doppler result：开关量，if/else 分支
    _v = _get(values, "Output pre-Doppler result")
    if _v is None:
        parts.append("在 Doppler 滤波之前输出结果 = 开")
    elif _on(_v):
        parts.append("在 Doppler 滤波之前输出结果 = 开")
    else:
        parts.append("在 Doppler 滤波之前输出结果 = 关")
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
    # Specify sensor array as：要填值或数据，取实例值或占位符
    _v = _get(values, "Specify sensor array as")
    if _v in (None, ''):
        parts.append("指定阵列的方法 Array = (no subarrays)")
    else:
        parts.append("指定阵列的方法 Array = " + _one(_v))
    # Expression：要填值或数据，取实例值或占位符
    _v = _get(values, "Expression")
    if _v not in (None, ''):
        parts.append("用于创建阵列的 MATLAB 表达式 Phased Array System Toolbox™ array System object = " + _one(_v))
    # Element type：选择量，按文档取值分支
    _v = _get(values, "Element type")
    if _v is None:
        parts.append("阵列阵元类型 Isotropic = Antenna")
    elif _same(_v, "Antenna"):
        parts.append("阵列阵元类型 Isotropic = Antenna")
    elif _same(_v, "Cosine Antenna"):
        parts.append("阵列阵元类型 Isotropic = Cosine Antenna")
    elif _same(_v, "Custom Antenna"):
        parts.append("阵列阵元类型 Isotropic = Custom Antenna")
    elif _same(_v, "Omni Microphone"):
        parts.append("阵列阵元类型 Isotropic = Omni Microphone")
    elif _same(_v, "Custom Microphone"):
        parts.append("阵列阵元类型 Isotropic = Custom Microphone")
    else:
        parts.append("阵列阵元类型 Isotropic = " + _one(_v))
    # Operating frequency range (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating frequency range (Hz)")
    if _v in (None, ''):
        parts.append("天线或麦克风阵元的工作频率范围 = [0,1e20]")
    else:
        parts.append("天线或麦克风阵元的工作频率范围 = " + _one(_v))
    # Operating frequency vector (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Operating frequency vector (Hz)")
    if _v in (None, ''):
        parts.append("自定义天线或麦克风阵元的工作频率范围 = [0,1e20]")
    else:
        parts.append("自定义天线或麦克风阵元的工作频率范围 = " + _one(_v))
    # Baffle the back of the element：开关量，if/else 分支
    _v = _get(values, "Baffle the back of the element")
    if _v is None:
        parts.append("将 Isotropic Antenna 阵元或 Omni Microphone 阵元的后向响应设置为零 = 关")
    elif _on(_v):
        parts.append("将 Isotropic Antenna 阵元或 Omni Microphone 阵元的后向响应设置为零 = 开")
    else:
        parts.append("将 Isotropic Antenna 阵元或 Omni Microphone 阵元的后向响应设置为零 = 关")
    # Exponent of cosine pattern：要填值或数据，取实例值或占位符
    _v = _get(values, "Exponent of cosine pattern")
    if _v in (None, ''):
        parts.append("方位角和俯仰角余弦方向图的指数 = [1.5 1.5]")
    else:
        parts.append("方位角和俯仰角余弦方向图的指数 = " + _one(_v))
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
    # MatchArrayNormal：开关量，if/else 分支
    _v = _get(values, "MatchArrayNormal")
    if _v is None:
        parts.append("将天线阵元旋转到阵列法向 = 开")
    elif _on(_v):
        parts.append("将天线阵元旋转到阵列法向 = 开")
    else:
        parts.append("将天线阵元旋转到阵列法向 = 关")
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
    # Number of elements：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of elements")
    if _v in (None, ''):
        parts.append("U 方向上的阵元数 = 2")
    else:
        parts.append("U 方向上的阵元数 = " + _one(_v))
    # Element spacing：要填值或数据，取实例值或占位符
    _v = _get(values, "Element spacing")
    if _v in (None, ''):
        parts.append("ULA 阵元之间的距离 = 0.5")
    else:
        parts.append("ULA 阵元之间的距离 = " + _one(_v))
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
    # Taper：要填值或数据，取实例值或占位符
    _v = _get(values, "Taper")
    if _v in (None, ''):
        parts.append("ULA 阵列锥化 = 1")
    else:
        parts.append("ULA 阵列锥化 = " + _one(_v))

