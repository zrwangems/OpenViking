# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Deep Learning Toolbox/Python Neural Networks/PyTorch_Model_Predict.md
"""块描述：PyTorchModelPredict（Deep Learning Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "PyTorchModelPredict"
TITLE = "PyTorch Model Predict"
TOOLBOX = "Deep Learning Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Deep Learning Toolbox/Python Neural Networks/PyTorch_Model_Predict.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "使用预训练的 Python PyTorch 模型预测响应"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "PyTorch Model Predict 模块使用在 MATLAB® Python 环境中运行的预训练 Python® PyTorch® 模型来预测响应。MATLAB 支持 Python 的参考实现，通常称为 CPython。如果使用 Mac 或 Linux® 平台，则已安装 Python。如果使用 Windows®，则需要安装发行版，例如 <https://www.python.org/downloads/> 中提供的发行版。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("In1", "input", "输入数据 numeric array"),
    ("Out1", "output", "预测响应 numeric array"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ("直接馈通",)

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("Load command", "Load command", "Python 模型的加载命令", "choice", "Python model torch.load()"),
    ("Path to model file or state_dict file", "Path to model file or state_dict file", "Python", "value", "PyTorch model file or state_dict file untitled"),
    ("Model class name and optional arguments (if using load_state_dict)", "Model class name and optional arguments (if using load_state_dict)", "模型类名和可选参量 character vector", "value", None),
    ("Execution device", "Execution device", "Python 模型的执行设备", "choice", "Python model cpu"),
    ("Sample time (–1 for inherited)", "Sample time (–1 for inherited)", "用于指定采样时间的选项", "value", "–1"),
    ("Inputs", "Inputs", "输入端口属性 table", "value", None),
    ("Outputs", "Outputs", "输出端口属性 table", "value", None),
    ("Path to Python file defining preprocess()", "Path to Python file defining preprocess()", "Python 预处理函数文件的名称或路径 character vector", "value", None),
    ("Path to Python file defining postprocess()", "Path to Python file defining postprocess()", "Python 后处理函数文件的名称或路径 character vector", "value", None),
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
    # Load command：选择量，按文档取值分支
    _v = _get(values, "Load command")
    if _v is None:
        parts.append("Python 模型的加载命令 = torch.load()")
    elif _same(_v, "Python model torch.load()"):
        parts.append("Python 模型的加载命令 = torch.load()")
    elif _same(_v, "torch.jit.load()"):
        parts.append("Python 模型的加载命令 = torch.jit.load()")
    elif _same(_v, "load_state_dict()"):
        parts.append("Python 模型的加载命令 = load_state_dict()")
    else:
        parts.append("Python 模型的加载命令 = " + _one(_v))
    # Path to model file or state_dict file：要填值或数据，取实例值或占位符
    _v = _get(values, "Path to model file or state_dict file")
    if _v in (None, ''):
        parts.append("Python = PyTorch 模型文件或 state_dict 文件的名称或路径 untitled")
    else:
        parts.append("Python = " + _one(_v))
    # Model class name and optional arguments (if using load_state_dict)：要填值或数据，取实例值或占位符
    _v = _get(values, "Model class name and optional arguments (if using load_state_dict)")
    if _v not in (None, ''):
        parts.append("模型类名和可选参量 character vector = " + _one(_v))
    # Execution device：选择量，按文档取值分支
    _v = _get(values, "Execution device")
    if _v is None:
        parts.append("Python 模型的执行设备 = cpu")
    elif _same(_v, "Python model cpu"):
        parts.append("Python 模型的执行设备 = cpu")
    elif _same(_v, "cuda"):
        parts.append("Python 模型的执行设备 = cuda")
    elif _same(_v, "device name"):
        parts.append("Python 模型的执行设备 = device name")
    else:
        parts.append("Python 模型的执行设备 = " + _one(_v))
    # Sample time (–1 for inherited)：要填值或数据，取实例值或占位符
    _v = _get(values, "Sample time (–1 for inherited)")
    if _v in (None, ''):
        parts.append("用于指定采样时间的选项 = –1")
    else:
        parts.append("用于指定采样时间的选项 = " + _one(_v))
    # Inputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Inputs")
    if _v not in (None, ''):
        parts.append("输入端口属性 table = " + _one(_v))
    # Outputs：要填值或数据，取实例值或占位符
    _v = _get(values, "Outputs")
    if _v not in (None, ''):
        parts.append("输出端口属性 table = " + _one(_v))
    # Path to Python file defining preprocess()：要填值或数据，取实例值或占位符
    _v = _get(values, "Path to Python file defining preprocess()")
    if _v not in (None, ''):
        parts.append("Python 预处理函数文件的名称或路径 character vector = " + _one(_v))
    # Path to Python file defining postprocess()：要填值或数据，取实例值或占位符
    _v = _get(values, "Path to Python file defining postprocess()")
    if _v not in (None, ''):
        parts.append("Python 后处理函数文件的名称或路径 character vector = " + _one(_v))

