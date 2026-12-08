# -*- coding: utf-8 -*-
# 由 scripts/matlab/gen_slxkeydes_py.py 依据 matlab/simulink/slxhelp 生成，请勿手改。
# 文本来源：matlab/simulink/slxhelp/zh/Audio Toolbox/Sinks/To_Multimedia_File.md
"""块描述：To Multimedia File（Audio Toolbox，中文）。

key 由块本身算出（source_type）；describe(values) 拿这一实例的参数值拼出
模块表达式：做什么、端口、特性、每个参数取什么值。句子都取自帮助文档。
"""
from __future__ import annotations

KEY = "To Multimedia File"
TITLE = "To Multimedia File"
TOOLBOX = "Audio Toolbox"
KIND = "source_type"
LANG = "zh"
SOURCE_DOCS = (
    "Audio Toolbox/Sinks/To_Multimedia_File.md",
    "DSP System Toolbox/Sinks/To_Multimedia_File.md",
    "Computer Vision Toolbox/Sinks/To_Multimedia_File.md",
)

# 帮助原文：标题下的一句话用途
SUMMARY = "将视频帧和音频样本流式传输到多媒体文件"
# 帮助原文：描述正文（段落与列表，压成一段）
ABOUT = "To Multimedia File 模块将视频帧、音频样本或二者写入多媒体文件（.avi、.wav、.wma、.mp4、.ogg、.flac、.wmv）。 通过选择压缩算法，您可以压缩视频帧或音频样本。您可以连接任意数量的输入端口。因此，您可以控制多媒体文件接收的视频和/或音频类型。 注意 此模块支持为具有可用文件 I/O 的平台生成代码。"

# 端口：(名称, 方向, 说明)
PORTS = (
    ("Image", "input", "彩色图像或视频帧 array"),
    ("R", "input", "图像或视频帧的红色分量 matrix"),
    ("G", "input", "图像或视频帧的绿色分量 matrix"),
    ("B", "input", "图像或视频帧的蓝色分量 matrix"),
    ("Y", "input", "图像或视频帧的亮度分量 matrix"),
    ("Cb", "input", "图像或视频帧的蓝色差色度分量 matrix"),
    ("Cr", "input", "图像或视频帧的红色差色度分量 matrix"),
    ("Audio", "input", "音频信号 vector | matrix"),
)

PORT_LIMIT = 40

# 帮助原文：模块特性（表格首列）
TRAITS = ()

# 参数：(实例参数名, 显示名, 含义, 类别, 文档默认值)
# 类别：toggle 开关量 / choice 选择量 / value 要填值或数据 / action 按钮
# 文档取值不在这里重复：每种取值都写在 _describe_params() 自己的分支上
PARAMS = (
    ("File name", "File name", "文件名", "value", "output.wav"),
    ("File type", "File type", "多媒体文件的文件类型", "value", "WAV"),
    ("Write", "Write", "多媒体类型", "choice", "Audio only"),
    ("Audio Quality (0-100)", "Audio Quality (0-100)", "音频文件质量", "value", "75"),
    ("Audio Bit Rate (kb/s)", "Audio Bit Rate (kb/s)", "音频压缩器", "value", "128"),
    ("Audio compressor", "Audio compressor", "音频压缩器 None", "value", "(uncompressed)"),
    ("Audio data type", "Audio data type", "音频数据类型 16-bit", "value", None),
    ("Video compressor", "Video compressor", "视频压缩器 None", "value", "(uncompressed)"),
    ("Compression Factor (>1)", "Compression Factor (>1)", "压缩因子大于 1)", "value", "10"),
    ("File color format", "File color format", "文件颜色格式", "choice", "RGB"),
    ("Image signal", "Image signal", "图像信号", "choice", "Separate color signals"),
    ("Video Quality (0-100)", "Video Quality (0-100)", "视频质量", "value", "75"),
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
    # File name：要填值或数据，取实例值或占位符
    _v = _get(values, "File name")
    if _v in (None, ''):
        parts.append("文件名 = output.wav")
    else:
        parts.append("文件名 = " + _one(_v))
    # File type：要填值或数据，取实例值或占位符
    _v = _get(values, "File type")
    if _v in (None, ''):
        parts.append("多媒体文件的文件类型 = WAV")
    else:
        parts.append("多媒体文件的文件类型 = " + _one(_v))
    # Write：选择量，按文档取值分支
    _v = _get(values, "Write")
    if _v is None:
        parts.append("多媒体类型 = Audio only")
    elif _same(_v, "Audio only"):
        parts.append("多媒体类型 = Audio only")
    elif _same(_v, "Video and audio"):
        parts.append("多媒体类型 = Video and audio")
    elif _same(_v, "Video only"):
        parts.append("多媒体类型 = Video only")
    else:
        parts.append("多媒体类型 = " + _one(_v))
    # Audio Quality (0-100)：要填值或数据，取实例值或占位符
    _v = _get(values, "Audio Quality (0-100)")
    if _v in (None, ''):
        parts.append("音频文件质量 = 75")
    else:
        parts.append("音频文件质量 = " + _one(_v))
    # Audio Bit Rate (kb/s)：要填值或数据，取实例值或占位符
    _v = _get(values, "Audio Bit Rate (kb/s)")
    if _v in (None, ''):
        parts.append("音频压缩器 = 128")
    else:
        parts.append("音频压缩器 = " + _one(_v))
    # Audio compressor：要填值或数据，取实例值或占位符
    _v = _get(values, "Audio compressor")
    if _v in (None, ''):
        parts.append("音频压缩器 None = (uncompressed)")
    else:
        parts.append("音频压缩器 None = " + _one(_v))
    # Audio data type：要填值或数据，取实例值或占位符
    _v = _get(values, "Audio data type")
    if _v not in (None, ''):
        parts.append("音频数据类型 16-bit = " + _one(_v))
    # Video compressor：要填值或数据，取实例值或占位符
    _v = _get(values, "Video compressor")
    if _v in (None, ''):
        parts.append("视频压缩器 None = (uncompressed)")
    else:
        parts.append("视频压缩器 None = " + _one(_v))
    # Compression Factor (>1)：要填值或数据，取实例值或占位符
    _v = _get(values, "Compression Factor (>1)")
    if _v in (None, ''):
        parts.append("压缩因子大于 1) = 10")
    else:
        parts.append("压缩因子大于 1) = " + _one(_v))
    # File color format：选择量，按文档取值分支
    _v = _get(values, "File color format")
    if _v is None:
        parts.append("文件颜色格式 = RGB")
    elif _same(_v, "RGB"):
        parts.append("文件颜色格式 = RGB")
    elif _same(_v, "YCbCr 4:2:2"):
        parts.append("文件颜色格式 = YCbCr 4:2:2")
    else:
        parts.append("文件颜色格式 = " + _one(_v))
    # Image signal：选择量，按文档取值分支
    _v = _get(values, "Image signal")
    if _v is None:
        parts.append("图像信号 = Separate color signals")
    elif _same(_v, "Separate color signals"):
        parts.append("图像信号 = Separate color signals")
    elif _same(_v, "One multidimensional signal"):
        parts.append("图像信号 = One multidimensional signal")
    else:
        parts.append("图像信号 = " + _one(_v))
    # Video Quality (0-100)：要填值或数据，取实例值或占位符
    _v = _get(values, "Video Quality (0-100)")
    if _v in (None, ''):
        parts.append("视频质量 = 75")
    else:
        parts.append("视频质量 = " + _one(_v))

