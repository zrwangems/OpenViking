# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Electrical/Control/Pulse Width Modulation/PWM_Timing_and_Waveform_Generator_Three_phase_Two_level.md
"""块描述：PWM Timing and Waveform Generator (Three-phase, Two-level)（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PWM Timing and Waveform Generator (Three-phase, Two-level)"
TITLE = "PWM Timing and Waveform Generator (Three-phase, Two-level)"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/Pulse Width Modulation/PWM_Timing_and_Waveform_Generator_Three_phase_Two_level.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成三相两电平门控时间信息"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "PWM Timing and Waveform Generator (Three-phase, Two-level) 模块控制三相两电平功率变换器的开关行为。该模块根据以下模块输入计算开通门控时间、关断门控时间和调制波： 三个正弦参考电压、一个直流母线电压。 此模块可与平均变换器一起使用，以加快仿真速度。 该模块提供连续脉宽调制 (PWM) 和不连续脉宽调制 (PWM) 的模式。该图显示了连续正弦脉宽调制 (SPWM) 与连续空间矢量调制 (SVM) 波形之间的一般差异。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Vabc", "input", "三相正弦参考信号 vector"),
    ("vdc", "input", "直流母线电压信号 scalar"),
    ("TgabcON", "output", "导通门极时间 vector"),
    ("TgabcOFF", "output", "关断门极时间 vector"),
    ("ModWave", "output", "调制波 vector"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("PWM mode", "PWM mode", "脉宽调制方法 Continuous PWM", "choice", "(CPWM)"),
    ("Continuous PWM", "Continuous PWM", "连续脉宽调制方法", "value", None),
    ("Discontinuous PWM (DPWM)", "Discontinuous PWM (DPWM)", "钳位方法 60", "choice", "DPWM: 60 degree discontinuous PWM"),
    ("Sampling mode", "Sampling mode", "波形采样方法", "choice", "Natural"),
    ("Switching frequency (Hz)", "Switching frequency (Hz)", "开关速率", "value", "1e3"),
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
    # PWM mode：选择量，按文档取值分支
    _v = _get(values, "PWM mode")
    if _v is None:
        parts.append("脉宽调制方法 Continuous PWM = (CPWM)")
    elif _same(_v, "(CPWM)"):
        parts.append("脉宽调制方法 Continuous PWM = (CPWM)")
    elif _same(_v, "Discontinuous PWM (DPWM)"):
        parts.append("脉宽调制方法 Continuous PWM = Discontinuous PWM (DPWM)")
    else:
        parts.append("脉宽调制方法 Continuous PWM = " + _one(_v))
    # Continuous PWM：要填值或数据，取实例值或占位符
    _v = _get(values, "Continuous PWM")
    if _v not in (None, ''):
        parts.append("连续脉宽调制方法 = " + _one(_v))
    # Discontinuous PWM (DPWM)：选择量，按文档取值分支
    _v = _get(values, "Discontinuous PWM (DPWM)")
    if _v is None:
        parts.append("钳位方法 60 = DPWM: 60 degree discontinuous PWM")
    elif _same(_v, "DPWM: 60 degree discontinuous PWM"):
        parts.append("钳位方法 60 = DPWM: 60 degree discontinuous PWM")
    else:
        parts.append("钳位方法 60 = " + _one(_v))
    # Sampling mode：选择量，按文档取值分支
    _v = _get(values, "Sampling mode")
    if _v is None:
        parts.append("波形采样方法 = Natural")
    elif _same(_v, "Natural"):
        parts.append("波形采样方法 = Natural")
    elif _same(_v, "Asymmetric"):
        parts.append("波形采样方法 = Asymmetric")
    elif _same(_v, "Symmetric"):
        parts.append("波形采样方法 = Symmetric")
    else:
        parts.append("波形采样方法 = " + _one(_v))
    # Switching frequency (Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Switching frequency (Hz)")
    if _v in (None, ''):
        parts.append("开关速率 = 1e3")
    else:
        parts.append("开关速率 = " + _one(_v))

