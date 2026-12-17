# -*- coding: utf-8 -*-
"""受限播放组件（设计文档 决策B）。

st.audio 自带进度条可无限重播，无法满足"播放次数限制不能通过普通页面
操作绕过"。本组件：服务端持有已播次数（session_state），前端只负责
播放与上报点击事件；任意 rerun 后次数不丢、不重置。
前端是免构建的纯 HTML（listening/frontend/index.html），实现 Streamlit
组件 postMessage 协议。
"""
import os
import re
import hashlib
from functools import lru_cache

import streamlit.components.v1 as components

_FRONTEND = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frontend")
# Keep the iframe registration when the audio routes are hot-reloaded.
if "_component" not in globals():
    _component = components.declare_component("limited_audio", path=_FRONTEND)

_AUDIO_BASES = (
    "https://cdn.jsdelivr.net/gh/summertxia0306-hue/sherlock-missions@b5dbb07aadf6a4e43ee8dc9f281a596ae8ed5543/",
    "https://raw.githubusercontent.com/summertxia0306-hue/sherlock-missions/b5dbb07aadf6a4e43ee8dc9f281a596ae8ed5543/",
)
_UNIT3_AUDIO_BASES = (
    "https://gcore.jsdelivr.net/gh/summertxia0306-hue/sherlock-missions@5ba77dd641dfb21a954feff731484950637097f0/",
    "https://cdn.jsdelivr.net/gh/summertxia0306-hue/sherlock-missions@5ba77dd641dfb21a954feff731484950637097f0/",
    "https://raw.githubusercontent.com/summertxia0306-hue/sherlock-missions/5ba77dd641dfb21a954feff731484950637097f0/",
)
_UNIT1_UNIT2_REVIEW_AUDIO_BASES = (
    "https://gcore.jsdelivr.net/gh/summertxia0306-hue/sherlock-missions@b83a08ddfdf0066d0d419f39c61398c6640d8bb9/",
    "https://cdn.jsdelivr.net/gh/summertxia0306-hue/sherlock-missions@b83a08ddfdf0066d0d419f39c61398c6640d8bb9/",
    "https://raw.githubusercontent.com/summertxia0306-hue/sherlock-missions/b83a08ddfdf0066d0d419f39c61398c6640d8bb9/",
)
_UNIT4_AUDIO_BASES = (
    "https://raw.githubusercontent.com/summertxia0306-hue/sherlock-missions/a99d4ad37b2e6b6e02f015e638dff3fdd490190a/",
    "https://gcore.jsdelivr.net/gh/summertxia0306-hue/sherlock-missions@a99d4ad37b2e6b6e02f015e638dff3fdd490190a/",
    "https://cdn.jsdelivr.net/gh/summertxia0306-hue/sherlock-missions@a99d4ad37b2e6b6e02f015e638dff3fdd490190a/",
)
_UNIT5_AUDIO_BASES = (
    "https://raw.githubusercontent.com/summertxia0306-hue/sherlock-missions/0d7a46d18aec8aa2f55ae2c44649b70b77437f2c/",
    "https://gcore.jsdelivr.net/gh/summertxia0306-hue/sherlock-missions@0d7a46d18aec8aa2f55ae2c44649b70b77437f2c/",
    "https://cdn.jsdelivr.net/gh/summertxia0306-hue/sherlock-missions@0d7a46d18aec8aa2f55ae2c44649b70b77437f2c/",
)
_UNIT6_AUDIO_BASES = (
    "https://raw.githubusercontent.com/summertxia0306-hue/sherlock-missions/36b825548d454ba7eeb8905ad961e0bc5555af1e/",
)
_UNIT7_AUDIO_BASES = (
    "https://raw.githubusercontent.com/summertxia0306-hue/sherlock-missions/d031e9b9a1370c0a19f6980f42a960dfe584d5f8/",
)
_UNIT8_AUDIO_BASES = (
    "https://raw.githubusercontent.com/summertxia0306-hue/sherlock-missions/fdc7f23f4f4806cccca7943d19196bcca1eb7da3/",
)
_UNIT9_AUDIO_BASES = (
    "https://raw.githubusercontent.com/summertxia0306-hue/sherlock-missions/3e625677f4b80f0e7bd6e2390e54ea74b0bef6c7/",
)
_UNIT10_AUDIO_BASES = (
    "https://raw.githubusercontent.com/summertxia0306-hue/sherlock-missions/336f2a43cc266e6fee5680d05e8356538bb05ede/",
)


def _bases_for(repo_path):
    if re.match(r"^static/audio/(?:listening/L|speaking/S)4A-T1-W01-D(?:56|57|58|59|60)/", repo_path):
        return _UNIT10_AUDIO_BASES
    if re.match(r"^static/audio/(?:listening/L|speaking/S)4A-T1-W01-D5[1-5]/", repo_path):
        return _UNIT9_AUDIO_BASES
    if re.match(r"^static/audio/(?:listening/L|speaking/S)4A-T1-W01-D(?:46|47|48|49|50)/", repo_path):
        return _UNIT8_AUDIO_BASES
    if re.match(r"^static/audio/(?:listening/L|speaking/S)4A-T1-W01-D(?:41|42|43|44|45)/", repo_path):
        return _UNIT7_AUDIO_BASES
    if re.match(r"^static/audio/(?:listening/L|speaking/S)4A-T1-W01-D(?:36|37|38|39|40)/", repo_path):
        return _UNIT6_AUDIO_BASES
    if re.match(r"^static/audio/(?:listening/L|speaking/S)4A-T1-W01-D(?:31|32|33|34|35)/", repo_path):
        return _UNIT5_AUDIO_BASES
    if re.match(r"^static/audio/(?:listening/L|speaking/S)4A-T1-W01-D(?:26|27|28|29|30)/", repo_path):
        return _UNIT4_AUDIO_BASES
    if re.match(r"^static/audio/(?:listening/L|speaking/S)4A-T1-W01-D(?:21|22|23|24|25)/", repo_path):
        return _UNIT1_UNIT2_REVIEW_AUDIO_BASES
    if re.match(r"^static/audio/(?:listening/L|speaking/S)4A-T1-W01-D(?:16|17|18|19|20)/", repo_path):
        return _UNIT3_AUDIO_BASES
    return _AUDIO_BASES


def audio_url(repo_path):
    """repo 内 static/xxx 路径 → 默认 CDN 音频 URL。"""
    assert repo_path.startswith("static/"), repo_path
    return _bases_for(repo_path)[0] + repo_path


def audio_sources(repo_path):
    """返回多个可播放地址，前端失败时自动切换。"""
    assert repo_path.startswith("static/"), repo_path
    return [base + repo_path for base in _bases_for(repo_path)]


@lru_cache(maxsize=4096)
def _local_audio_digest(path, mtime_ns, size):
    with open(path, "rb") as source:
        return hashlib.sha256(source.read()).hexdigest()


def local_audio_source(repo_path):
    """Same app route, versioned by bytes; the iframe resolves the proxy prefix."""
    if not repo_path.startswith("static/audio/") or ".." in repo_path.split("/"):
        raise ValueError("invalid audio path")
    path = os.path.join(os.path.dirname(os.path.dirname(__file__)), repo_path)
    try:
        stat = os.stat(path)
        digest = _local_audio_digest(path, stat.st_mtime_ns, stat.st_size)
    except OSError:
        return None
    return "app/%s?v=%s" % (repo_path, digest)


def limited_audio(repo_path, qid, max_plays, used, key, label="还能听"):
    """渲染播放按钮；返回前端上报值 {qid, used, ts} 或 None。

    调用方负责：used_new = max(used, value['used'])（仅当 value['qid']==qid）。
    """
    return _component(src=audio_url(repo_path), sources=audio_sources(repo_path),
                      local_src=local_audio_source(repo_path),
                      qid=str(qid),
                      max_plays=int(max_plays), used=int(used),
                      label=label, key=key, default=None)


def merge_plays(ss_plays, play_key, value):
    """把组件返回值并入 session 播放计数表，返回当前已播次数。"""
    used = ss_plays.get(play_key, 0)
    if value and str(value.get("qid")) == str(play_key):
        used = max(used, int(value.get("used", 0)))
        ss_plays[play_key] = used
    return used
