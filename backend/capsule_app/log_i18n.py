#!/usr/bin/env python3
"""LsletUI - 日志与终端输出的行级翻译引擎（纯标准库，不依赖 Qt）。

后台各模块的 print 仍保留中文源码模板；main.py 的 _Tee 在写出每行前调用
translate_line()，把命中的模板替换成当前界面语言，未命中的行（如堆栈、
第三方输出等）原样返回。翻译表见 log_i18n_table.py，每行 8 列：
    zh ||| zh-TW ||| en ||| ja ||| ko ||| de ||| ru ||| vi
占位符写作 {p1}、{p2}…，各列占位符集合必须一致。

任何表内错误只会让该条规则失效（原样输出中文），不会影响程序运行。
"""

import json
import re
from pathlib import Path

LANGS = ("zh", "zh-TW", "en", "ja", "ko", "de", "ru", "vi")
_LANG_INDEX = {code: i for i, code in enumerate(LANGS)}

_CJK = re.compile(r"[\u4e00-\u9fff]")
_PH = re.compile(r"\{p(\d+)\}")

_lang = "zh"
_RULES = []
_BUCKETS = {}
_PREFIXES = ()
_ERRORS = []


def normalize_lang(lang):
    if isinstance(lang, str) and lang in _LANG_INDEX:
        return lang
    return "zh"


def set_lang(lang):
    global _lang
    _lang = normalize_lang(lang)
    return _lang


def get_lang():
    return _lang


def bootstrap_lang(settings_path=None):
    """在日志管道安装前从 settings.json 读取语言，让启动首几行就是目标语言。"""
    try:
        path = Path(settings_path) if settings_path else (
            Path.home() / ".lsletui" / "settings.json")
        data = json.loads(path.read_text(encoding="utf-8"))
        set_lang(data.get("language"))
    except Exception:
        pass
    return _lang


# 动态值映射：zh 模板 -> {占位符编号: {目标语言: dict 或 [(regex, repl), ...]}}
# p1 可能带平台后缀（如「音乐 [抖音」），按前缀替换
_MEDIA = {
    lang: [(re.compile("^" + zh_word), word) for zh_word, word in words]
    for lang, words in {
        "zh-TW": (("音乐", "音樂"), ("视频", "影片")),
        "en": (("音乐", "Music"), ("视频", "Video")),
        "ja": (("音乐", "音楽"), ("视频", "動画")),
        "ko": (("音乐", "음악"), ("视频", "동영상")),
        "de": (("音乐", "Musik"), ("视频", "Video")),
        "ru": (("音乐", "Музыка"), ("视频", "Видео")),
        "vi": (("音乐", "Nhạc"), ("视频", "Video")),
    }.items()
}
_PLAY_STATE = {
    "zh-TW": {"播放中": "播放中", "已暂停/无播放": "已暫停/無播放"},
    "en": {"播放中": "Playing", "已暂停/无播放": "Paused/Not playing"},
    "ja": {"播放中": "再生中", "已暂停/无播放": "一時停止/再生なし"},
    "ko": {"播放中": "재생 중", "已暂停/无播放": "일시정지/재생 안 함"},
    "de": {"播放中": "Wiedergabe läuft", "已暂停/无播放": "Pausiert/Keine Wiedergabe"},
    "ru": {"播放中": "Играет", "已暂停/无播放": "На паузе/Не играет"},
    "vi": {"播放中": "Đang phát", "已暂停/无播放": "Tạm dừng/Không phát"},
}
_NONE_WORD = {
    "zh-TW": {"(无)": "(無)", "无": "無", "None": "無", "未知": "未知"},
    "en": {"(无)": "(none)", "无": "none", "None": "none", "未知": "unknown"},
    "ja": {"(无)": "(なし)", "无": "なし", "None": "なし", "未知": "不明"},
    "ko": {"(无)": "(없음)", "无": "없음", "None": "없음", "未知": "알 수 없음"},
    "de": {"(无)": "(keine)", "无": "keine", "None": "keine", "未知": "unbekannt"},
    "ru": {"(无)": "(нет)", "无": "нет", "None": "нет", "未知": "неизвестно"},
    "vi": {"(无)": "(không có)", "无": "không có", "None": "không có", "未知": "không rõ"},
}

_VALUE_MAPS = {
    "[SMTC-{p1}]{p2} {p3} - {p4} ({p5})": {1: _MEDIA, 5: _PLAY_STATE},
    "[SMTC] 会话清单: {p1}": {1: _NONE_WORD},
    "[Toast] 已通过 win11toast 发送通知: {p1} - {p2} (图标: {p3})": {3: _NONE_WORD},
    "[Toast] 已通过 win10toast 发送通知: {p1} - {p2} (图标: {p3})": {3: _NONE_WORD},
}


def _split_template(tmpl):
    parts = _PH.split(tmpl)
    return parts[0::2], [int(x) for x in parts[1::2]]


def _compile_row(where, raw):
    cols = [c.strip() for c in raw.split("|||")]
    if len(cols) != len(LANGS):
        _ERRORS.append(f"{where}: 列数 {len(cols)} != {len(LANGS)}")
        return None
    zh = cols[0]
    zlits, znums = _split_template(zh)
    k = len(znums)
    if znums != list(range(1, k + 1)):
        _ERRORS.append(f"{where}: 中文列占位符须为 {{p1}}..{{p{k}}} 顺序出现: {zh!r}")
        return None
    pos_of = {n: i for i, n in enumerate(znums)}
    outs = []
    for li in range(1, len(LANGS)):
        olits, onums = _split_template(cols[li])
        if sorted(onums) != znums:
            _ERRORS.append(
                f"{where}: {LANGS[li]} 列占位符 {onums} 与中文列 {znums} 不一致: {zh!r}")
            return None
        outs.append((olits, onums))
    pattern = "^" + "(.*?)".join(re.escape(s) for s in zlits) + "$"
    try:
        rx = re.compile(pattern)
    except re.error as e:
        _ERRORS.append(f"{where}: 正则编译失败 {e}: {zh!r}")
        return None
    vmaps = {}
    for pn, langmap in _VALUE_MAPS.get(zh, {}).items():
        if pn not in pos_of:
            _ERRORS.append(f"{where}: 值映射占位符 p{pn} 不在模板中: {zh!r}")
            continue
        pos = pos_of[pn]
        for lang, spec in langmap.items():
            li = _LANG_INDEX.get(lang)
            if li:
                vmaps.setdefault(li, {})[pos] = spec
    return (zlits, rx, pos_of, outs, vmaps)


def _bucket_key(first_lit):
    if first_lit.startswith("["):
        end = first_lit.find("] ")
        if end > 0:
            return first_lit[:end + 2]
    return first_lit


def _build_rules():
    from . import log_i18n_table as tbl

    seen = set()
    rules = []
    for block_name in ("BLOCK_MAIN", "BLOCK_CAPSULE", "BLOCK_MISC"):
        text = getattr(tbl, block_name, "")
        for lineno, raw in enumerate(text.splitlines(), 1):
            s = raw.strip()
            if not s or s.startswith("#"):
                continue
            where = f"{block_name}:{lineno}"
            compiled = _compile_row(where, s)
            if compiled is None:
                continue
            zlits, rx, pos_of, outs, vmaps = compiled
            zh = s.split("|||", 1)[0].strip()
            if zh in seen:
                _ERRORS.append(f"{where}: 重复的中文模板被忽略: {zh!r}")
                continue
            seen.add(zh)
            rule = (rx, pos_of, outs, vmaps)
            rules.append(rule)
            _BUCKETS.setdefault(_bucket_key(zlits[0]), []).append(rule)
    global _RULES, _PREFIXES
    _RULES = rules
    _PREFIXES = tuple(_BUCKETS)


def _apply_map(val, spec):
    if isinstance(spec, dict):
        return spec.get(val, val)
    for rx, repl in spec:
        val = rx.sub(repl, val)
    return val


def translate_line(line):
    lang = _lang
    if lang == "zh" or not line or not _CJK.search(line):
        return line
    li = _LANG_INDEX.get(lang, 0)
    if not li:
        return line
    for prefix in _PREFIXES:
        if prefix and not line.startswith(prefix):
            continue
        for rx, pos_of, outs, vmaps in _BUCKETS[prefix]:
            m = rx.match(line)
            if m is None:
                continue
            vals = list(m.groups())
            vmap = vmaps.get(li)
            if vmap:
                for pos, spec in vmap.items():
                    vals[pos] = _apply_map(vals[pos], spec)
            olits, onums = outs[li - 1]
            parts = [olits[0]]
            for i, pn in enumerate(onums):
                parts.append(vals[pos_of[pn]])
                parts.append(olits[i + 1])
            return "".join(parts)
    return line


_build_rules()
