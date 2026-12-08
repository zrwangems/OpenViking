# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Simscape/Electrical/Control/Pulse Width Modulation/PWM_Generator_Three_phase_Two_level.md
"""块描述：PWM Generator (three-phase, two-level)（Simscape，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PWM Generator (three-phase, two-level)"
TITLE = "PWM Generator (Three-phase, Two-level)"
TOOLBOX = "Simscape"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Simscape/Electrical/Control/Pulse Width Modulation/PWM_Generator_Three_phase_Two_level.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "生成三相、两电平脉冲宽度调制波形"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "PWM Generator (Three-phase, Two-level) 模块控制三相、两电平功率转换器的开关行为。该模块： 1. 根据以下模块输入计算导通和关断门控时间： 三个正弦参考电压，每相一个、DC 链路电压。 2. 使用门控时间生成六个开关控制脉冲。 3. 使用门控时间生成调制波形。 该模块提供连续和不连续脉冲宽度调制 (PWM) 模式。下图显示了连续正弦 PWM (SPWM) 和连续空间矢量调制 (SVM) 波形之间的一般区别。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Vabc", "input", "三相正弦参考信号 向量"),
    ("vdc", "input", "DC 链路电压信号 标量"),
    ("g", "output", "栅极控制 向量"),
    ("ModWave", "output", "调制波 向量"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("PWM mode", "PWM 模式", "脉冲宽度调制方法 连续 PWM", "choice", "(CPWM)"),
    ("Continuous PWM", "连续 PWM", "连续脉冲宽度调制方法", "value", "SPWM: sinusoidal PWM"),
    ("Sampling mode", "采样模式", "波采样方法", "choice", "Natural"),
    ("Switching frequency (Hz)", "开关频率(Hz)", "开关速率", "value", "1e3"),
    ("Sample time (s)", "采样时间(秒)", "模块采样时间", "value", "5e-5"),
    ("Discontinuous PWM (DPWM)", "不连续 PWM (DPWM)", "钳位方法 60 DPWM:60 度不连续 PWM", "value", None),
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
    # PWM 模式：选择量，按文档取值分支
    _v = _get(values, "PWM mode")
    if _v is None:
        parts.append("脉冲宽度调制方法 连续 PWM = (CPWM)")
    elif _same(_v, "(CPWM)"):
        parts.append("脉冲宽度调制方法 连续 PWM = (CPWM)")
    elif _same(_v, "Discontinuous PWM (DPWM)"):
        parts.append("脉冲宽度调制方法 连续 PWM = 不连续 PWM (DPWM)")
    else:
        parts.append("脉冲宽度调制方法 连续 PWM = " + _one(_v))
    # 连续 PWM：要填值或数据，取实例值或占位符
    _v = _get(values, "Continuous PWM")
    if _v in (None, ''):
        parts.append("连续脉冲宽度调制方法 = SPWM: 正弦 PWM")
    else:
        parts.append("连续脉冲宽度调制方法 = " + _one(_v))
    # 采样模式：选择量，按文档取值分支
    _v = _get(values, "Sampling mode")
    if _v is None:
        parts.append("波采样方法 = 自然")
    elif _same(_v, "Natural"):
        parts.append("波采样方法 = 自然")
    elif _same(_v, "Asymmetric"):
        parts.append("波采样方法 = 不对称")
    elif _same(_v, "Symmetric"):
        parts.append("波采样方法 = 对称")
    else:
        parts.append("波采样方法 = " + _one(_v))
    # 开关频率(Hz)：要填值或数据，取实例值或占位符
    _v = _get(values, "Switching frequency (Hz)")
    if _v in (None, ''):
        parts.append("开关速率 = 1e3")
    else:
        parts.append("开关速率 = " + _one(_v))
    # 采样时间(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (s)")
    if _v in (None, ''):
        parts.append("模块采样时间 = 5e-5")
    else:
        parts.append("模块采样时间 = " + _one(_v))
    # 不连续 PWM (DPWM)：要填值或数据，取实例值或占位符
    _v = _get(values, "Discontinuous PWM (DPWM)")
    if _v not in (None, ''):
        parts.append("钳位方法 60 DPWM:60 度不连续 PWM = " + _one(_v))

