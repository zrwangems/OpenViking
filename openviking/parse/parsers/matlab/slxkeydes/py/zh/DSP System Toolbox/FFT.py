# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/DSP System Toolbox/Transforms/FFT.md
"""块描述：FFT（DSP System Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "FFT"
TITLE = "FFT"
TOOLBOX = "DSP System Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "DSP System Toolbox/Transforms/FFT.md",
    "DSP HDL Toolbox/Transforms/FFT.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "输入的快速傅里叶变换 (FFT)"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "FFT 模块计算一个 N 维输入数组 u 的第一个维度上的快速傅里叶变换 (FFT)。该模块使用两种可能的 FFT 实现之一。您可以选择基于 FFTW 库的实现或基于一组基数-2 算法的实现。要允许该模块选择实现，您可以选择自动。有关 FFT 实现的详细信息，请参阅算法。 如果用户指定的 FFT 长度不等于 P，则在执行 FFT 运算之前会发生零填充或截断，或模长度数据绕回。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Port_1", "input", "输入信号 向量 | 矩阵 | N 维数组"),
    ("Port_1", "output", "输入的 FFT 向量 | 矩阵 | N 维数组"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("多维信号",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("FFT implementation", "FFT 实现", "FFT 实现", "choice", "Auto"),
    ("Output in bit-reversed order", "输出采用位反转顺序", "输出采用位反转顺序", "toggle", "off"),
    ("Divide output by FFT length", "将输出除以 FFT 长度", "将输出除以 FFT 长度", "toggle", "off"),
    ("Inherit FFT length from input dimensions", "从输入维度继承 FFT 长度", "从输入维度继承 FFT 长度", "toggle", "on"),
    ("FFT length", "FFT 长度", "FFT 长度", "value", "64"),
    ("Wrap input data when FFT length is shorter than input length", "当 FFT 长度小于输入长度时对输入数据进行绕回处理", "对输入进行绕回或截断处理", "toggle", "on"),
    ("Rounding mode", "舍入模式", "舍入方法", "value", "Floor"),
    ("Saturate on integer overflow", "对整数溢出进行饱和处理", "对整数溢出进行饱和处理", "toggle", "off"),
    ("Sine table", "正弦表", "正弦表值的数据类型 继承:与输入的字长相同", "choice", "Inherit: Same word length as input"),
    ("Product output", "乘积输出", "乘积输出数据类型 继承:通过内部规则继承", "choice", "Inherit: Inherit via internal rule"),
    ("Accumulator", "累加器", "累加器数据类型 继承:通过内部规则继承", "choice", "Inherit: Inherit via internal rule"),
    ("Output", "输出", "输出数据类型 继承:通过内部规则继承", "choice", "Inherit: Inherit via internal rule"),
    ("Output Minimum", "输出最小值", "模块应输出的最小值", "value", "[]"),
    ("Output Maximum", "输出最大值", "模块应输出的最大值", "value", "[]"),
    ("Lock data type settings against changes by the fixed-point tools", "锁定数据类型设置以防止被定点工具更改", "防止定点工具覆盖数据类型", "toggle", "off"),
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
    # FFT 实现：选择量，按文档取值分支
    _v = _get(values, "FFT implementation")
    if _v is None:
        parts.append("FFT 实现 = 自动")
    elif _same(_v, "Auto"):
        parts.append("FFT 实现 = 自动")
    elif _same(_v, "Radix-2"):
        parts.append("FFT 实现 = 基数-2")
    elif _same(_v, "FFTW"):
        parts.append("FFT 实现 = FFTW")
    else:
        parts.append("FFT 实现 = " + _one(_v))
    # 输出采用位反转顺序：开关量，if/else 分支
    _v = _get(values, "Output in bit-reversed order")
    if _v is None:
        parts.append("输出采用位反转顺序 = 关")
    elif _on(_v):
        parts.append("输出采用位反转顺序 = 开")
    else:
        parts.append("输出采用位反转顺序 = 关")
    # 将输出除以 FFT 长度：开关量，if/else 分支
    _v = _get(values, "Divide output by FFT length")
    if _v is None:
        parts.append("将输出除以 FFT 长度 = 关")
    elif _on(_v):
        parts.append("将输出除以 FFT 长度 = 开")
    else:
        parts.append("将输出除以 FFT 长度 = 关")
    # 从输入维度继承 FFT 长度：开关量，if/else 分支
    _v = _get(values, "Inherit FFT length from input dimensions")
    if _v is None:
        parts.append("从输入维度继承 FFT 长度 = 开")
    elif _on(_v):
        parts.append("从输入维度继承 FFT 长度 = 开")
    else:
        parts.append("从输入维度继承 FFT 长度 = 关")
    # FFT 长度：要填值或数据，取实例值或占位符
    _v = _get(values, "FFT length")
    if _v in (None, ''):
        parts.append("FFT 长度 = 64")
    else:
        parts.append("FFT 长度 = " + _one(_v))
    # 当 FFT 长度小于输入长度时对输入数据进行绕回处理：开关量，if/else 分支
    _v = _get(values, "Wrap input data when FFT length is shorter than input length")
    if _v is None:
        parts.append("对输入进行绕回或截断处理 = 开")
    elif _on(_v):
        parts.append("对输入进行绕回或截断处理 = 开")
    else:
        parts.append("对输入进行绕回或截断处理 = 关")
    # 舍入模式：要填值或数据，取实例值或占位符
    _v = _get(values, "Rounding mode")
    if _v in (None, ''):
        parts.append("舍入方法 = 向下")
    else:
        parts.append("舍入方法 = " + _one(_v))
    # 对整数溢出进行饱和处理：开关量，if/else 分支
    _v = _get(values, "Saturate on integer overflow")
    if _v is None:
        parts.append("对整数溢出进行饱和处理 = 关")
    elif _on(_v):
        parts.append("对整数溢出进行饱和处理 = 开")
    else:
        parts.append("对整数溢出进行饱和处理 = 关")
    # 正弦表：选择量，按文档取值分支
    _v = _get(values, "Sine table")
    if _v is None:
        parts.append("正弦表值的数据类型 继承:与输入的字长相同 = fixdt(1,16)")
    elif _same(_v, "Inherit: Same word length as input"):
        parts.append("正弦表值的数据类型 继承:与输入的字长相同 = Inherit: Same word length as input")
    elif _same(_v, "fixdt(1,16)"):
        parts.append("正弦表值的数据类型 继承:与输入的字长相同 = fixdt(1,16)")
    else:
        parts.append("正弦表值的数据类型 继承:与输入的字长相同 = " + _one(_v))
    # 乘积输出：选择量，按文档取值分支
    _v = _get(values, "Product output")
    if _v is None:
        parts.append("乘积输出数据类型 继承:通过内部规则继承 = 继承:与输入相同")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("乘积输出数据类型 继承:通过内部规则继承 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("乘积输出数据类型 继承:通过内部规则继承 = Inherit: Same as input")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("乘积输出数据类型 继承:通过内部规则继承 = fixdt(1,16,0)")
    else:
        parts.append("乘积输出数据类型 继承:通过内部规则继承 = " + _one(_v))
    # 累加器：选择量，按文档取值分支
    _v = _get(values, "Accumulator")
    if _v is None:
        parts.append("累加器数据类型 继承:通过内部规则继承 = 继承:与输入相同")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("累加器数据类型 继承:通过内部规则继承 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("累加器数据类型 继承:通过内部规则继承 = Inherit: Same as input")
    elif _same(_v, "Inherit: Same as product output"):
        parts.append("累加器数据类型 继承:通过内部规则继承 = Inherit: Same as product output")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("累加器数据类型 继承:通过内部规则继承 = fixdt(1,16,0)")
    else:
        parts.append("累加器数据类型 继承:通过内部规则继承 = " + _one(_v))
    # 输出：选择量，按文档取值分支
    _v = _get(values, "Output")
    if _v is None:
        parts.append("输出数据类型 继承:通过内部规则继承 = 继承:与输入相同")
    elif _same(_v, "Inherit: Inherit via internal rule"):
        parts.append("输出数据类型 继承:通过内部规则继承 = Inherit: Inherit via internal rule")
    elif _same(_v, "Inherit: Same as input"):
        parts.append("输出数据类型 继承:通过内部规则继承 = Inherit: Same as input")
    elif _same(_v, "fixdt(1,16,0)"):
        parts.append("输出数据类型 继承:通过内部规则继承 = fixdt(1,16,0)")
    else:
        parts.append("输出数据类型 继承:通过内部规则继承 = " + _one(_v))
    # 输出最小值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Minimum")
    if _v in (None, ''):
        parts.append("模块应输出的最小值 = []")
    else:
        parts.append("模块应输出的最小值 = " + _one(_v))
    # 输出最大值：要填值或数据，取实例值或占位符
    _v = _get(values, "Output Maximum")
    if _v in (None, ''):
        parts.append("模块应输出的最大值 = []")
    else:
        parts.append("模块应输出的最大值 = " + _one(_v))
    # 锁定数据类型设置以防止被定点工具更改：开关量，if/else 分支
    _v = _get(values, "Lock data type settings against changes by the fixed-point tools")
    if _v is None:
        parts.append("防止定点工具覆盖数据类型 = 关")
    elif _on(_v):
        parts.append("防止定点工具覆盖数据类型 = 开")
    else:
        parts.append("防止定点工具覆盖数据类型 = 关")

