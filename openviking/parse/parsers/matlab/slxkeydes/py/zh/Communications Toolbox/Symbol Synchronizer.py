# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Communications Toolbox/Synchronization/Symbol_Synchronizer.md
"""块描述：Symbol Synchronizer（Communications Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Symbol Synchronizer"
TITLE = "Symbol Synchronizer"
TOOLBOX = "Communications Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Communications Toolbox/Synchronization/Symbol_Synchronizer.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "校正符号定时时钟偏移"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "Symbol Synchronizer 模块校正单载波发射机与接收机之间 PAM、PSK、QAM 或 OQPSK 调制方案的符号定时时钟偏移。有关详细信息，请参阅 Symbol Synchronization Overview。 注意 输入信号基于采样率运行，而输出信号基于符号率运行。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Samp", "input", "输入样本 scalar | column vector"),
    ("Sym", "output", "输出信号符号 scalar | column vector"),
    ("Err", "output", "估计定时误差 scalar | column vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("可变大小信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Modulation type", "Modulation type", "调制类型", "choice", "PAM/PSK/QAM"),
    ("Timing error detector", "Timing error detector", "定时误差检测器类型 Zero-Crossing", "choice", "(decision-directed)"),
    ("Samples per symbol", "Samples per symbol", "每符号样本数", "value", "2"),
    ("Damping factor", "Damping factor", "环路滤波器的阻尼因子", "value", "1"),
    ("Normalized loop bandwidth", "Normalized loop bandwidth", "环路滤波器的归一化带宽", "value", "0.01"),
    ("Detector gain", "Detector gain", "相位检测器增益", "value", "2.7"),
    ("Normalized timing error output port", "Normalized timing error output port", "启用归一化定时误差输出端口", "toggle", "on"),
    ("Simulate using", "Simulate using", "要运行的仿真类型", "choice", "Code generation"),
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
    # Modulation type：选择量，按文档取值分支
    _v = _get(values, "Modulation type")
    if _v is None:
        parts.append("调制类型 = PAM/PSK/QAM")
    elif _same(_v, "PAM/PSK/QAM"):
        parts.append("调制类型 = PAM/PSK/QAM")
    elif _same(_v, "OQPSK"):
        parts.append("调制类型 = OQPSK")
    else:
        parts.append("调制类型 = " + _one(_v))
    # Timing error detector：选择量，按文档取值分支
    _v = _get(values, "Timing error detector")
    if _v is None:
        parts.append("定时误差检测器类型 Zero-Crossing = (decision-directed)")
    elif _same(_v, "(decision-directed)"):
        parts.append("定时误差检测器类型 Zero-Crossing = (decision-directed)")
    elif _same(_v, "Gardner (non-data-aided)"):
        parts.append("定时误差检测器类型 Zero-Crossing = Gardner (non-data-aided)")
    elif _same(_v, "Early-Late (non-data-aided)"):
        parts.append("定时误差检测器类型 Zero-Crossing = Early-Late (non-data-aided)")
    elif _same(_v, "Mueller-Muller (decision-directed)"):
        parts.append("定时误差检测器类型 Zero-Crossing = Mueller-Muller (decision-directed)")
    else:
        parts.append("定时误差检测器类型 Zero-Crossing = " + _one(_v))
    # Samples per symbol：要填值或数据，取实例值或占位符
    _v = _get(values, "Samples per symbol")
    if _v in (None, ''):
        parts.append("每符号样本数 = 2")
    else:
        parts.append("每符号样本数 = " + _one(_v))
    # Damping factor：要填值或数据，取实例值或占位符
    _v = _get(values, "Damping factor")
    if _v in (None, ''):
        parts.append("环路滤波器的阻尼因子 = 1")
    else:
        parts.append("环路滤波器的阻尼因子 = " + _one(_v))
    # Normalized loop bandwidth：要填值或数据，取实例值或占位符
    _v = _get(values, "Normalized loop bandwidth")
    if _v in (None, ''):
        parts.append("环路滤波器的归一化带宽 = 0.01")
    else:
        parts.append("环路滤波器的归一化带宽 = " + _one(_v))
    # Detector gain：要填值或数据，取实例值或占位符
    _v = _get(values, "Detector gain")
    if _v in (None, ''):
        parts.append("相位检测器增益 = 2.7")
    else:
        parts.append("相位检测器增益 = " + _one(_v))
    # Normalized timing error output port：开关量，if/else 分支
    _v = _get(values, "Normalized timing error output port")
    if _v is None:
        parts.append("启用归一化定时误差输出端口 = 开")
    elif _on(_v):
        parts.append("启用归一化定时误差输出端口 = 开")
    else:
        parts.append("启用归一化定时误差输出端口 = 关")
    # Simulate using：选择量，按文档取值分支
    _v = _get(values, "Simulate using")
    if _v is None:
        parts.append("要运行的仿真类型 = Code generation")
    elif _same(_v, "Code generation"):
        parts.append("要运行的仿真类型 = Code generation")
    elif _same(_v, "Interpreted execution"):
        parts.append("要运行的仿真类型 = Interpreted execution")
    else:
        parts.append("要运行的仿真类型 = " + _one(_v))

