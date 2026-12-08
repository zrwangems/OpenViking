# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/RF Blockset/Idealized Baseband/Amplifier.md
"""块描述：rf.Amplifier（RF Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "rf.Amplifier"
TITLE = "Amplifier"
TOOLBOX = "RF Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "RF Blockset/Idealized Baseband/Amplifier.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "带噪声和非线性的放大器复数基带模型"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Amplifier 模块生成带热噪声的放大器复数基带模型。该模块提供四种非线性模型和三种指定噪声表示的选项。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入基带信号 real scalar | real column | complex scalar | complex column"),
    ("Port_1", "output", "输出基带信号 real scalar | real column | complex scalar | complex column"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Model", "Model", "放大器非线性模型", "choice", "cubic"),
    ("Linear power gain (dB)", "Linear power gain (dB)", "放大器的线性增益", "value", "0"),
    ("Type of Non-Linearity", "Type of Non-Linearity", "三阶非线性类型", "choice", "OIP3"),
    ("IIP3 (dBm)", "IIP3 (dBm)", "输入三阶截点", "value", "Inf"),
    ("OIP3 (dBm)", "OIP3 (dBm)", "输出三阶截点", "value", "Inf"),
    ("IP1dB (dBm)", "IP1dB (dBm)", "输入 1 dB 压缩点", "value", "Inf"),
    ("OP1dB (dBm)", "OP1dB (dBm)", "输出 1 dB 压缩点", "value", "Inf"),
    ("IPsat (dBm)", "IPsat (dBm)", "输入饱和点", "value", "Inf"),
    ("OPsat (dBm)", "OPsat (dBm)", "输出饱和点", "value", "Inf"),
    ("Simulate using", "Simulate using", "指定要运行的仿真类型", "choice", "Code generation"),
    ("Plot power characteristics", "Plot power characteristics", "绘制功率特性 button", "action", None),
    ("Lookup table (Pin(dBm), Pout(dBm), deg)", "Lookup table (Pin(dBm), Pout(dBm), deg)", "查找表", "value", "[ -25, 5, -1; -10, 20, -2; 0, 27, 5; 5, 28, 12 ]"),
    ("Output saturation level (V)", "Output saturation level (V)", "输出饱和电平", "value", "1"),
    ("Magnitude smoothness factor", "Magnitude smoothness factor", "幅度平滑因子", "value", "2"),
    ("Phase gain (rad)", "Phase gain (rad)", "相位增益", "value", "-0.45"),
    ("Phase saturation", "Phase saturation", "相位饱和", "value", "0.88"),
    ("Phase smoothness factor", "Phase smoothness factor", "相位平滑因子", "value", "[3.43, 3.43]"),
    ("Input scaling (dB)", "Input scaling (dB)", "输入信号电平的缩放因子", "value", "0"),
    ("AM / AM parameters [alpha beta]", "AM / AM parameters [alpha beta]", "AM/AM 转换参数", "value", "[ 2.1587, 1.1517 ]"),
    ("AM / PM parameters [alpha beta]", "AM / PM parameters [alpha beta]", "AM/PM 转换参数", "value", "[ 4.0033, 9.1040 ]"),
    ("Output scaling (dB)", "Output scaling (dB)", "输出信号电平的缩放因子", "value", "0"),
    ("Include Noise", "Include Noise", "向系统添加噪声", "toggle", "off"),
    ("Specify noise type", "Specify noise type", "噪声表示", "choice", "NF"),
    ("Noise temperature (K)", "Noise temperature (K)", "用于对放大器中的噪声进行建模的噪声温度", "value", "290"),
    ("Noise figure (dB)", "Noise figure (dB)", "用于对放大器中的噪声进行建模的噪声系数 10 * log10( 2", "value", ")"),
    ("Noise factor", "Noise factor", "用于对放大器中的噪声进行建模的噪声因子", "value", "2"),
    ("Seed source", "Seed source", "初始种子的来源", "choice", "auto"),
    ("Seed", "Seed", "随机数生成器的种子", "value", "67987"),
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
        parts.append("放大器非线性模型 = cubic")
    elif _same(_v, "cubic"):
        parts.append("放大器非线性模型 = cubic")
    elif _same(_v, "ampm"):
        parts.append("放大器非线性模型 = ampm")
    elif _same(_v, "modified-rapp"):
        parts.append("放大器非线性模型 = modified-rapp")
    elif _same(_v, "saleh"):
        parts.append("放大器非线性模型 = saleh")
    else:
        parts.append("放大器非线性模型 = " + _one(_v))
    # Linear power gain (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Linear power gain (dB)")
    if _v in (None, ''):
        parts.append("放大器的线性增益 = 0")
    else:
        parts.append("放大器的线性增益 = " + _one(_v))
    # Type of Non-Linearity：选择量，按文档取值分支
    _v = _get(values, "Type of Non-Linearity")
    if _v is None:
        parts.append("三阶非线性类型 = OIP3")
    elif _same(_v, "OIP3"):
        parts.append("三阶非线性类型 = OIP3")
    elif _same(_v, "IIP3"):
        parts.append("三阶非线性类型 = IIP3")
    elif _same(_v, "IP1dB"):
        parts.append("三阶非线性类型 = IP1dB")
    elif _same(_v, "OP1dB"):
        parts.append("三阶非线性类型 = OP1dB")
    elif _same(_v, "IPsat"):
        parts.append("三阶非线性类型 = IPsat")
    elif _same(_v, "OPsat"):
        parts.append("三阶非线性类型 = OPsat")
    else:
        parts.append("三阶非线性类型 = " + _one(_v))
    # IIP3 (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "IIP3 (dBm)")
    if _v in (None, ''):
        parts.append("输入三阶截点 = Inf")
    else:
        parts.append("输入三阶截点 = " + _one(_v))
    # OIP3 (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "OIP3 (dBm)")
    if _v in (None, ''):
        parts.append("输出三阶截点 = Inf")
    else:
        parts.append("输出三阶截点 = " + _one(_v))
    # IP1dB (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "IP1dB (dBm)")
    if _v in (None, ''):
        parts.append("输入 1 dB 压缩点 = Inf")
    else:
        parts.append("输入 1 dB 压缩点 = " + _one(_v))
    # OP1dB (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "OP1dB (dBm)")
    if _v in (None, ''):
        parts.append("输出 1 dB 压缩点 = Inf")
    else:
        parts.append("输出 1 dB 压缩点 = " + _one(_v))
    # IPsat (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "IPsat (dBm)")
    if _v in (None, ''):
        parts.append("输入饱和点 = Inf")
    else:
        parts.append("输入饱和点 = " + _one(_v))
    # OPsat (dBm)：要填值或数据，取实例值或占位符
    _v = _get(values, "OPsat (dBm)")
    if _v in (None, ''):
        parts.append("输出饱和点 = Inf")
    else:
        parts.append("输出饱和点 = " + _one(_v))
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("指定要运行的仿真类型 = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("指定要运行的仿真类型 = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("指定要运行的仿真类型 = Interpreted execution")
    else:
        parts.append("指定要运行的仿真类型 = " + _one(_v))
    # Plot power characteristics：按钮型，只有帮助说明
    parts.append("绘制功率特性")
    # Lookup table (Pin(dBm), Pout(dBm), deg)：要填值或数据，取实例值或占位符
    _v = _get(values, "Lookup table (Pin(dBm), Pout(dBm), deg)")
    if _v in (None, ''):
        parts.append("查找表 = [ -25, 5, -1; -10, 20, -2; 0, 27, 5; 5, 28, 12 ]")
    else:
        parts.append("查找表 = " + _one(_v))
    # Output saturation level (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output saturation level (V)")
    if _v in (None, ''):
        parts.append("输出饱和电平 = 1")
    else:
        parts.append("输出饱和电平 = " + _one(_v))
    # Magnitude smoothness factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Magnitude smoothness factor")
    if _v in (None, ''):
        parts.append("幅度平滑因子 = 2")
    else:
        parts.append("幅度平滑因子 = " + _one(_v))
    # Phase gain (rad)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase gain (rad)")
    if _v in (None, ''):
        parts.append("相位增益 = -0.45")
    else:
        parts.append("相位增益 = " + _one(_v))
    # Phase saturation：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase saturation")
    if _v in (None, ''):
        parts.append("相位饱和 = 0.88")
    else:
        parts.append("相位饱和 = " + _one(_v))
    # Phase smoothness factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase smoothness factor")
    if _v in (None, ''):
        parts.append("相位平滑因子 = [3.43, 3.43]")
    else:
        parts.append("相位平滑因子 = " + _one(_v))
    # Input scaling (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Input scaling (dB)")
    if _v in (None, ''):
        parts.append("输入信号电平的缩放因子 = 0")
    else:
        parts.append("输入信号电平的缩放因子 = " + _one(_v))
    # AM / AM parameters [alpha beta]：要填值或数据，取实例值或占位符
    _v = _get(values, "AM / AM parameters [alpha beta]")
    if _v in (None, ''):
        parts.append("AM/AM 转换参数 = [ 2.1587, 1.1517 ]")
    else:
        parts.append("AM/AM 转换参数 = " + _one(_v))
    # AM / PM parameters [alpha beta]：要填值或数据，取实例值或占位符
    _v = _get(values, "AM / PM parameters [alpha beta]")
    if _v in (None, ''):
        parts.append("AM/PM 转换参数 = [ 4.0033, 9.1040 ]")
    else:
        parts.append("AM/PM 转换参数 = " + _one(_v))
    # Output scaling (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output scaling (dB)")
    if _v in (None, ''):
        parts.append("输出信号电平的缩放因子 = 0")
    else:
        parts.append("输出信号电平的缩放因子 = " + _one(_v))
    # Include Noise：开关量，if/else 分支
    _v = _get(values, "Include Noise")
    if _v is None:
        parts.append("向系统添加噪声 = 关")
    elif _on(_v):
        parts.append("向系统添加噪声 = 开")
    else:
        parts.append("向系统添加噪声 = 关")
    # Specify noise type：选择量，按文档取值分支
    _v = _get(values, "Specify noise type")
    if _v is None:
        parts.append("噪声表示 = NF")
    elif _same(_v, "NF"):
        parts.append("噪声表示 = NF")
    elif _same(_v, "noise-temperature"):
        parts.append("噪声表示 = noise-temperature")
    elif _same(_v, "noise-factor"):
        parts.append("噪声表示 = noise-factor")
    else:
        parts.append("噪声表示 = " + _one(_v))
    # Noise temperature (K)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise temperature (K)")
    if _v in (None, ''):
        parts.append("用于对放大器中的噪声进行建模的噪声温度 = 290")
    else:
        parts.append("用于对放大器中的噪声进行建模的噪声温度 = " + _one(_v))
    # Noise figure (dB)：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise figure (dB)")
    if _v in (None, ''):
        parts.append("用于对放大器中的噪声进行建模的噪声系数 10 * log10( 2 = )")
    else:
        parts.append("用于对放大器中的噪声进行建模的噪声系数 10 * log10( 2 = " + _one(_v))
    # Noise factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Noise factor")
    if _v in (None, ''):
        parts.append("用于对放大器中的噪声进行建模的噪声因子 = 2")
    else:
        parts.append("用于对放大器中的噪声进行建模的噪声因子 = " + _one(_v))
    # Seed source：选择量，按文档取值分支
    _v = _get(values, "Seed source")
    if _v is None:
        parts.append("初始种子的来源 = auto")
    elif _same(_v, "auto"):
        parts.append("初始种子的来源 = auto")
    elif _same(_v, "user"):
        parts.append("初始种子的来源 = user")
    else:
        parts.append("初始种子的来源 = " + _one(_v))
    # Seed：要填值或数据，取实例值或占位符
    _v = _get(values, "Seed")
    if _v in (None, ''):
        parts.append("随机数生成器的种子 = 67987")
    else:
        parts.append("随机数生成器的种子 = " + _one(_v))

