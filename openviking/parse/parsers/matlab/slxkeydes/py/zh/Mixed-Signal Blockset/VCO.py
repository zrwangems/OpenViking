# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Mixed-Signal Blockset/PLL/Building Blocks/VCO.md
"""块描述：VCO（Mixed-Signal Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "VCO"
TITLE = "VCO"
TOOLBOX = "Mixed-Signal Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Mixed-Signal Blockset/PLL/Building Blocks/VCO.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "对压控振荡器建模"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "VCO 或压控振荡器是一种电压到频率转换器。它产生输出方波信号，其频率由输入 vctrl 端口处的电压控制。输出信号频率 F 由以下任一方式确定： F=(KVCO·Vctrl)+Fo 其中： *K*vco = 电压灵敏度（单位为 Hz/V）、*V*ctrl = 控制电压（单位为 V）、*F*o = 自由运行频率（单位为 Hz）。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("vctrl", "input", "用于控制 VCO 输出频率的电压 scalar | vector"),
    ("vco out", "output", "由 vctrl 端口确定的输出方波信号 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Specify using", "Specify using", "定义如何指定 VCO 输出频率", "choice", "Voltage sensitivity"),
    ("Voltage sensitivity (Hz/V)", "Voltage sensitivity (Hz/V)", "VCO 输出频率变化的度量", "value", "VCO 100e6"),
    ("Free running frequency (Hz)", "Free running frequency (Hz)", "无控制电压时的", "value", "2.5e9"),
    ("Control voltage (V)", "Control voltage (V)", "控制电压值", "value", "[-5 0 5]"),
    ("Output frequency (Hz)", "Output frequency (Hz)", "VCO 输出频率值", "value", "[2e9 2.5e9 3e9]"),
    ("Output amplitude (V)", "Output amplitude (V)", "VCO 输出电压的最大幅度", "value", "VCO output voltage 1"),
    ("Enable increased buffer size", "Enable increased buffer size", "启用增加的缓冲区大小", "toggle", "off"),
    ("Buffer size", "Buffer size", "仿真期间可用的输入缓冲样本数", "value", "10"),
    ("Add phase noise", "Add phase noise", "将相位噪声作为频率的函数添加", "toggle", "on"),
    ("Phase noise frequency offset (Hz)", "Phase noise frequency offset (Hz)", "相位噪声相对于载波频率的频率偏移", "value", "[10e3 100e3 1e6 3e6 10e6]"),
    ("Phase noise level (dBc/Hz)", "Phase noise level (dBc/Hz)", "在相对于载波的指定频率偏移处的相位噪声功率", "value", "[-77 -108 -134 -145 -154]"),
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
    # Specify using：选择量，按文档取值分支
    _v = _get(values, "Specify using")
    if _v is None:
        parts.append("定义如何指定 VCO 输出频率 = Voltage sensitivity")
    elif _same(_v, "Voltage sensitivity"):
        parts.append("定义如何指定 VCO 输出频率 = Voltage sensitivity")
    elif _same(_v, "Output frequency vs. control voltage"):
        parts.append("定义如何指定 VCO 输出频率 = Output frequency vs. control voltage")
    else:
        parts.append("定义如何指定 VCO 输出频率 = " + _one(_v))
    # Voltage sensitivity (Hz/V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Voltage sensitivity (Hz/V)")
    if _v in (None, ''):
        parts.append("VCO 输出频率变化的度量 = 100e6")
    else:
        parts.append("VCO 输出频率变化的度量 = " + _one(_v))
    # Free running frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Free running frequency (Hz)")
    if _v in (None, ''):
        parts.append("无控制电压时的 = VCO 输出频率 2.5e9")
    else:
        parts.append("无控制电压时的 = " + _one(_v))
    # Control voltage (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Control voltage (V)")
    if _v in (None, ''):
        parts.append("控制电压值 = [-5 0 5]")
    else:
        parts.append("控制电压值 = " + _one(_v))
    # Output frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output frequency (Hz)")
    if _v in (None, ''):
        parts.append("VCO 输出频率值 = [2e9 2.5e9 3e9]")
    else:
        parts.append("VCO 输出频率值 = " + _one(_v))
    # Output amplitude (V)：要填值或数据，取实例值或占位符
    _v = _get(values, "Output amplitude (V)")
    if _v in (None, ''):
        parts.append("VCO 输出电压的最大幅度 = 1")
    else:
        parts.append("VCO 输出电压的最大幅度 = " + _one(_v))
    # Enable increased buffer size：开关量，if/else 分支
    _v = _get(values, "Enable increased buffer size")
    if _v is None:
        parts.append("启用增加的缓冲区大小 = 关")
    elif _on(_v):
        parts.append("启用增加的缓冲区大小 = 开")
    else:
        parts.append("启用增加的缓冲区大小 = 关")
    # Buffer size：要填值或数据，取实例值或占位符
    _v = _get(values, "Buffer size")
    if _v in (None, ''):
        parts.append("仿真期间可用的输入缓冲样本数 = 10")
    else:
        parts.append("仿真期间可用的输入缓冲样本数 = " + _one(_v))
    # Add phase noise：开关量，if/else 分支
    _v = _get(values, "Add phase noise")
    if _v is None:
        parts.append("将相位噪声作为频率的函数添加 = 开")
    elif _on(_v):
        parts.append("将相位噪声作为频率的函数添加 = 开")
    else:
        parts.append("将相位噪声作为频率的函数添加 = 关")
    # Phase noise frequency offset (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise frequency offset (Hz)")
    if _v in (None, ''):
        parts.append("相位噪声相对于载波频率的频率偏移 = [10e3 100e3 1e6 3e6 10e6]")
    else:
        parts.append("相位噪声相对于载波频率的频率偏移 = " + _one(_v))
    # Phase noise level (dBc/Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Phase noise level (dBc/Hz)")
    if _v in (None, ''):
        parts.append("在相对于载波的指定频率偏移处的相位噪声功率 = [-77 -108 -134 -145 -154]")
    else:
        parts.append("在相对于载波的指定频率偏移处的相位噪声功率 = " + _one(_v))

