# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/C2000 Microcontroller Blockset/F280013x/CMPSS.md
"""块描述：codertarget.tic2000.blocks.CMPSSBlock（C2000 Microcontroller Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "codertarget.tic2000.blocks.CMPSSBlock"
TITLE = "CMPSS"
TOOLBOX = "C2000 Microcontroller Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "C2000 Microcontroller Blockset/F280013x/CMPSS.md",
    "C2000 Microcontroller Blockset/F280015x/CMPSS.md",
    "C2000 Microcontroller Blockset/F28002x/CMPSS.md",
    "C2000 Microcontroller Blockset/F28003x/CMPSS.md",
    "C2000 Microcontroller Blockset/F28004x/CMPSS.md",
    "C2000 Microcontroller Blockset/F2807x/CMPSS.md",
    "C2000 Microcontroller Blockset/F2837xD/CMPSS.md",
    "C2000 Microcontroller Blockset/F2837xS/CMPSS.md",
    "C2000 Microcontroller Blockset/F28p55x/CMPSS.md",
    "C2000 Microcontroller Blockset/F28p65x/CMPSS.md",
    "C2000 Microcontroller Blockset/F2838x/C28x/CMPSS.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "比较比较器引脚上的两个输入电压"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "比较器子系统由两个模块组成：Comparator High (COMPH) 和 Comparator Low (COMPH)。当第一个输入引脚（正输入）上的电压大于第二个输入引脚（负输入）上的电压时，每个模块都会生成高数字输出。当第一个输入引脚（正输入）上的电压小于第二个输入引脚（负输入）上的电压时，每个模块都会生成低数字输出。 第二个输入引脚可以是外部引脚或 DAC 模块。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("DAC", "input", "DAC 模块 scalar"),
    ("REF", "input", "斜坡参考值 scalar"),
    ("DEC", "input", "RAMP 递减值 scalar"),
    ("DLY", "input", "RAMP 延迟值 scalar"),
    ("LCLR", "input", "锁存清除 scalar"),
    ("STS", "output", "比较器状态输出 scalar"),
    ("LTH", "output", "比较器锁存 scalar"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Comparator module", "Comparator module", "指示要使用的模块", "choice", "CMPSS1_COMPH"),
    ("Second input", "Second input", "第二个输入引脚的来源", "choice", "External pin"),
    ("DAC source select", "DAC source select", "内部 DAC 的来源", "choice", "DAC module"),
    ("Specify DAC/RAMP parameter(s) via", "Specify DAC/RAMP parameter(s) via", "配置 DAC/RAMP 值的来源", "choice", "Dialog"),
    ("DAC value (DACH)", "DAC value (DACH)", "指定 DAC 值 0", "value", None),
    ("DAC initial value", "DAC initial value", "指定 DAC 初始值 0", "value", None),
    ("RAMP reference value", "RAMP reference value", "指定 RAMP 参考值 0", "value", None),
    ("RAMP decrement value", "RAMP decrement value", "指定 RAMP 递减值 0", "value", None),
    ("RAMP delay value", "RAMP delay value", "指定 RAMP 延迟值 0", "value", None),
    ("RAMP initial reference value", "RAMP initial reference value", "指定 RAMP 初始参考值 0", "value", None),
    ("RAMP initial decrement value", "RAMP initial decrement value", "指定 RAMP 递减值 0", "value", None),
    ("RAMP initial delay value", "RAMP initial delay value", "指定 RAMP 延迟值 0", "value", None),
    ("Enable latch output", "Enable latch output", "比较器锁存输出", "toggle", "off"),
    ("Enable latch clear", "Enable latch clear", "清除比较器锁存值", "toggle", "off"),
    ("Sample time", "Sample time", "从比较器读取数据的频率 0.1", "value", None),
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
    # Comparator module：选择量，按文档取值分支
    _v = _get(values, "Comparator module")
    if _v is None:
        parts.append("指示要使用的模块 = CMPSS1_COMPH")
    elif _same(_v, "CMPSS1_COMPH"):
        parts.append("指示要使用的模块 = CMPSS1_COMPH")
    elif _same(_v, "CMPSSx_COMPL"):
        parts.append("指示要使用的模块 = CMPSSx_COMPL")
    elif _same(_v, "CMPSSx_COMPH"):
        parts.append("指示要使用的模块 = CMPSSx_COMPH")
    elif _same(_v, "where x ranges from 1 to 8"):
        parts.append("指示要使用的模块 = where x ranges from 1 to 8")
    else:
        parts.append("指示要使用的模块 = " + _one(_v))
    # Second input：选择量，按文档取值分支
    _v = _get(values, "Second input")
    if _v is None:
        parts.append("第二个输入引脚的来源 = External pin")
    elif _same(_v, "External pin"):
        parts.append("第二个输入引脚的来源 = External pin")
    elif _same(_v, "Internal DAC"):
        parts.append("第二个输入引脚的来源 = Internal DAC")
    else:
        parts.append("第二个输入引脚的来源 = " + _one(_v))
    # DAC source select：选择量，按文档取值分支
    _v = _get(values, "DAC source select")
    if _v is None:
        parts.append("内部 DAC 的来源 = DAC module")
    elif _same(_v, "DAC module"):
        parts.append("内部 DAC 的来源 = DAC module")
    elif _same(_v, "RAMP module"):
        parts.append("内部 DAC 的来源 = RAMP module")
    else:
        parts.append("内部 DAC 的来源 = " + _one(_v))
    # Specify DAC/RAMP parameter(s) via：选择量，按文档取值分支
    _v = _get(values, "Specify DAC/RAMP parameter(s) via")
    if _v is None:
        parts.append("配置 DAC/RAMP 值的来源 = Dialog")
    elif _same(_v, "Dialog"):
        parts.append("配置 DAC/RAMP 值的来源 = Dialog")
    elif _same(_v, "Input port"):
        parts.append("配置 DAC/RAMP 值的来源 = Input port")
    else:
        parts.append("配置 DAC/RAMP 值的来源 = " + _one(_v))
    # DAC value (DACH)：要填值或数据，取实例值或占位符
    _v = _get(values, "DAC value (DACH)")
    if _v not in (None, ''):
        parts.append("指定 DAC 值 0 = " + _one(_v))
    # DAC initial value：要填值或数据，取实例值或占位符
    _v = _get(values, "DAC initial value")
    if _v not in (None, ''):
        parts.append("指定 DAC 初始值 0 = " + _one(_v))
    # RAMP reference value：要填值或数据，取实例值或占位符
    _v = _get(values, "RAMP reference value")
    if _v not in (None, ''):
        parts.append("指定 RAMP 参考值 0 = " + _one(_v))
    # RAMP decrement value：要填值或数据，取实例值或占位符
    _v = _get(values, "RAMP decrement value")
    if _v not in (None, ''):
        parts.append("指定 RAMP 递减值 0 = " + _one(_v))
    # RAMP delay value：要填值或数据，取实例值或占位符
    _v = _get(values, "RAMP delay value")
    if _v not in (None, ''):
        parts.append("指定 RAMP 延迟值 0 = " + _one(_v))
    # RAMP initial reference value：要填值或数据，取实例值或占位符
    _v = _get(values, "RAMP initial reference value")
    if _v not in (None, ''):
        parts.append("指定 RAMP 初始参考值 0 = " + _one(_v))
    # RAMP initial decrement value：要填值或数据，取实例值或占位符
    _v = _get(values, "RAMP initial decrement value")
    if _v not in (None, ''):
        parts.append("指定 RAMP 递减值 0 = " + _one(_v))
    # RAMP initial delay value：要填值或数据，取实例值或占位符
    _v = _get(values, "RAMP initial delay value")
    if _v not in (None, ''):
        parts.append("指定 RAMP 延迟值 0 = " + _one(_v))
    # Enable latch output：开关量，if/else 分支
    _v = _get(values, "Enable latch output")
    if _v is None:
        parts.append("比较器锁存输出 = 关")
    elif _on(_v):
        parts.append("比较器锁存输出 = 开")
    else:
        parts.append("比较器锁存输出 = 关")
    # Enable latch clear：开关量，if/else 分支
    _v = _get(values, "Enable latch clear")
    if _v is None:
        parts.append("清除比较器锁存值 = 关")
    elif _on(_v):
        parts.append("清除比较器锁存值 = 开")
    else:
        parts.append("清除比较器锁存值 = 关")
    # Sample time：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time")
    if _v not in (None, ''):
        parts.append("从比较器读取数据的频率 0.1 = " + _one(_v))

