# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Motor Control Blockset/Parameter Estimation/PMSM Parameter Estimation/Rs_Estimator.md
"""块描述：Rs Estimator（Motor Control Blockset，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "Rs Estimator"
TITLE = "Rs Estimator"
TOOLBOX = "Motor Control Blockset"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Motor Control Blockset/Parameter Estimation/PMSM Parameter Estimation/Rs_Estimator.md",
    "Motor Control Blockset/Parameter Estimation/ACIM Parameter Estimation/Rs_Estimator.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "估计永磁同步电机 (PMSM) 的定子电阻 ( R s )"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "PMSM Rs Estimator 模块使用相电流、穿过电机的 DC 电压和测试配置元素来估计 PMSM 的定子电阻。 该模块为每个相注入两个电压 V1 和 V2，并测量相应的电流响应 I1 和 I2，从而估算每相电阻。随后通过计算三相电阻的平均值来估算电机电阻。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Iabc", "input", "三相电流响应 矢量"),
    ("Vdc", "input", "DC 母线电压 标量"),
    ("StartStop", "input", "用于 R s 估计的控制信号 逻辑值"),
    ("Config", "input", "总线信号输入 总线"),
    ("Vabc", "output", "a 、 b 和 c 轴定子参考电压分量 矢量"),
    ("Rs", "output", "估计定子电阻 标量"),
    ("Log", "output", "调试信号 总线"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Maximum current limit (A)", "最大电流限值(A)", "测试时允许的最大电流", "value", "15"),
    ("Step size during injected voltage ramp up (per-unit)", "注入电压斜升步长(标幺)", "注入电压上升过程中的步长", "value", "0.0001"),
    ("Maximum voltage ramp up time limit (s)", "最大电压斜升时间限值(秒)", "最大电压斜升持续时间", "value", "0.25"),
    ("Number of voltage and current samples per voltage injection instance", "每次电压注入的电压和电流采样数", "用于估算", "value", "Rs estimation 1000"),
    ("Dwell time between voltage injections (s)", "电压注入之间的驻留时间(秒)", "电压注入之间的等待时间", "value", "0.25"),
    ("Threshold to determine imbalance in phase resistances (0,1)", "相电阻不平衡判断阈值(0,1)", "确定相间电阻不平衡的阈值", "value", "0.2"),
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
    # 最大电流限值(A)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum current limit (A)")
    if _v in (None, ''):
        parts.append("测试时允许的最大电流 = 15")
    else:
        parts.append("测试时允许的最大电流 = " + _one(_v))
    # 注入电压斜升步长(标幺)：要填值或数据，取实例值或占位符
    _v = _get(values, "Step size during injected voltage ramp up (per-unit)")
    if _v in (None, ''):
        parts.append("注入电压上升过程中的步长 = 0.0001")
    else:
        parts.append("注入电压上升过程中的步长 = " + _one(_v))
    # 最大电压斜升时间限值(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Maximum voltage ramp up time limit (s)")
    if _v in (None, ''):
        parts.append("最大电压斜升持续时间 = 0.25")
    else:
        parts.append("最大电压斜升持续时间 = " + _one(_v))
    # 每次电压注入的电压和电流采样数：要填值或数据，取实例值或占位符
    _v = _get(values, "Number of voltage and current samples per voltage injection instance")
    if _v in (None, ''):
        parts.append("用于估算 = Rs 的电压和电流采样数 1000")
    else:
        parts.append("用于估算 = " + _one(_v))
    # 电压注入之间的驻留时间(秒)：要填值或数据，取实例值或占位符
    _v = _get(values, "Dwell time between voltage injections (s)")
    if _v in (None, ''):
        parts.append("电压注入之间的等待时间 = 0.25")
    else:
        parts.append("电压注入之间的等待时间 = " + _one(_v))
    # 相电阻不平衡判断阈值(0,1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Threshold to determine imbalance in phase resistances (0,1)")
    if _v in (None, ''):
        parts.append("确定相间电阻不平衡的阈值 = 0.2")
    else:
        parts.append("确定相间电阻不平衡的阈值 = " + _one(_v))

