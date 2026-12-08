# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox HDL Support/Filtering/CIC_Interpolation.md
"""块描述：CIC Interpolation（DSP System Toolbox HDL Support，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "CIC Interpolation"
TITLE = "CIC Interpolation"
TOOLBOX = "DSP System Toolbox HDL Support"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox HDL Support/Filtering/CIC_Interpolation.md",
    "DSP System Toolbox/Filtering/Multirate Filters/CIC_Interpolation.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用级联积分梳状滤波器对信号进行插值"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "CIC Interpolation 模块按整数因子对输入信号执行采样率提高（插值）。级联积分梳状 (CIC) 滤波器是一类线性相位 FIR 滤波器，由梳状部分和积分器部分组成。 CIC Interpolation 模块需要 Fixed-Point Designer™ 许可证。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 vector | matrix"),
    ("Port_1", "output", "CIC 插值输出 vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Coefficient source", "Coefficient source", "滤波器信息来源", "choice", "Dialog parameters"),
    ("Interpolation factor (R)", "Interpolation factor (R)", "插值因子", "value", "2"),
    ("Differential Delay (M)", "Differential Delay (M)", "差分延迟", "value", "1"),
    ("Number of sections (N)", "Number of sections (N)", "滤波器节数", "value", "2"),
    ("Data type specification mode", "Data type specification mode", "指定滤波器节和输出的字长和小数长度", "choice", "Full precision"),
    ("Section word lengths", "Section word lengths", "滤波器节的字长", "value", "[ 16 16 16 16 ]"),
    ("Section fraction lengths", "Section fraction lengths", "滤波器各节的小数长度", "value", "0"),
    ("Output word length", "Output word length", "滤波器输出的字长", "value", "32"),
    ("Output fraction length", "Output fraction length", "滤波器输出的小数长度", "value", "0"),
    ("Input processing", "Input processing", "输入处理方法 Columns as channels", "choice", "(frame based)"),
    ("Rate options", "Rate options", "速率处理规则", "choice", "Enforce single-rate processing"),
    ("Filter object", "Filter object", "多速率滤波器对象 dsp.CICInterpolator System object", "value", None),
    ("View Filter Response", "View Filter Response", "查看滤波器响应 button", "action", None),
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
    # Coefficient source：选择量，按文档取值分支
    _v = _get(values, "Coefficient source")
    if _v is None:
        parts.append("滤波器信息来源 = Dialog parameters")
    elif _same(_v, "Dialog parameters"):
        parts.append("滤波器信息来源 = Dialog parameters")
    elif _same(_v, "Filter object"):
        parts.append("滤波器信息来源 = Filter object")
    else:
        parts.append("滤波器信息来源 = " + _one(_v))
    # Interpolation factor (R)：要填值或数据，取实例值或占位符
    _v = _get(values, "Interpolation factor (R)")
    if _v in (None, ''):
        parts.append("插值因子 = 2")
    else:
        parts.append("插值因子 = " + _one(_v))
    # Differential Delay (M)：要填值或数据，取实例值或占位符
    _v = _get(values, "Differential Delay (M)")
    if _v in (None, ''):
        parts.append("差分延迟 = 1")
    else:
        parts.append("差分延迟 = " + _one(_v))
    # Number of sections (N)：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of sections (N)")
    if _v in (None, ''):
        parts.append("滤波器节数 = 2")
    else:
        parts.append("滤波器节数 = " + _one(_v))
    # Data type specification mode：选择量，按文档取值分支
    _v = _get(values, "Data type specification mode")
    if _v is None:
        parts.append("指定滤波器节和输出的字长和小数长度 = Full precision")
    elif _same(_v, "Full precision"):
        parts.append("指定滤波器节和输出的字长和小数长度 = Full precision")
    elif _same(_v, "Minimum section word lengths"):
        parts.append("指定滤波器节和输出的字长和小数长度 = Minimum section word lengths")
    elif _same(_v, "Specify word lengths"):
        parts.append("指定滤波器节和输出的字长和小数长度 = Specify word lengths")
    elif _same(_v, "Binary point scaling"):
        parts.append("指定滤波器节和输出的字长和小数长度 = Binary point scaling")
    else:
        parts.append("指定滤波器节和输出的字长和小数长度 = " + _one(_v))
    # Section word lengths：要填值或数据，取实例值或占位符
    _v = _get(values, "Section word lengths")
    if _v in (None, ''):
        parts.append("滤波器节的字长 = [ 16 16 16 16 ]")
    else:
        parts.append("滤波器节的字长 = " + _one(_v))
    # Section fraction lengths：要填值或数据，取实例值或占位符
    _v = _get(values, "Section fraction lengths")
    if _v in (None, ''):
        parts.append("滤波器各节的小数长度 = 0")
    else:
        parts.append("滤波器各节的小数长度 = " + _one(_v))
    # Output word length：要填值或数据，取实例值或占位符
    _v = _get(values, "Output word length")
    if _v in (None, ''):
        parts.append("滤波器输出的字长 = 32")
    else:
        parts.append("滤波器输出的字长 = " + _one(_v))
    # Output fraction length：要填值或数据，取实例值或占位符
    _v = _get(values, "Output fraction length")
    if _v in (None, ''):
        parts.append("滤波器输出的小数长度 = 0")
    else:
        parts.append("滤波器输出的小数长度 = " + _one(_v))
    # Input processing：选择量，按文档取值分支
    _v = _get(values, "Input processing")
    if _v is None:
        parts.append("输入处理方法 Columns as channels = (frame based)")
    elif _same(_v, "(frame based)"):
        parts.append("输入处理方法 Columns as channels = (frame based)")
    elif _same(_v, "Elements as channels (sample based)"):
        parts.append("输入处理方法 Columns as channels = Elements as channels (sample based)")
    else:
        parts.append("输入处理方法 Columns as channels = " + _one(_v))
    # Rate options：选择量，按文档取值分支
    _v = _get(values, "Rate options")
    if _v is None:
        parts.append("速率处理规则 = Enforce single-rate processing")
    elif _same(_v, "Enforce single-rate processing"):
        parts.append("速率处理规则 = Enforce single-rate processing")
    elif _same(_v, "Allow multirate processing"):
        parts.append("速率处理规则 = Allow multirate processing")
    else:
        parts.append("速率处理规则 = " + _one(_v))
    # Filter object：要填值或数据，取实例值或占位符
    _v = _get(values, "Filter object")
    if _v not in (None, ''):
        parts.append("多速率滤波器对象 dsp.CICInterpolator System object = " + _one(_v))
    # View Filter Response：按钮型，只有帮助说明
    parts.append("查看滤波器响应")

