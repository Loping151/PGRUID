from typing import Dict

from gsuid_core.utils.plugins_config.models import (
    GSC,
    GsIntConfig,
    GsStrConfig,
    GsBoolConfig,
)
from gsuid_core.utils.plugins_config.gs_config import StringConfig
from ..utils.path import CONFIG_PATH

CONFIG_DEFAULT: Dict[str, GSC] = {
    "AtCheck": GsBoolConfig(
        "开启可以艾特查询",
        "开启可以艾特查询",
        True,
    ),
    "UseHtmlRender": GsBoolConfig(
        "使用HTML渲染，低配机器（1c2g以下）建议不开",
        "开启后将使用HTML渲染公告卡片，关闭后将回退到PIL",
        True,
    ),
    "RemoteRenderEnable": GsBoolConfig(
        "外置渲染开关",
        "开启后将使用外置渲染服务进行HTML渲染，失败时自动回退到本地渲染",
        False,
    ),
    "RemoteRenderUrl": GsStrConfig(
        "外置渲染地址",
        "外置渲染服务的API地址，例如：http://127.0.0.1:3000/render",
        "http://127.0.0.1:3000/render",
        secret=True,
    ),
    "FontCssUrl": GsStrConfig(
        "外置渲染字体CSS地址",
        "用于HTML渲染的字体CSS URL，外置渲染时传递，一般保留默认即可，如果在本地，可以填http://127.0.0.1:8765/waves/fonts/fonts.css，如果有自己的登录域名：可以使用 你的登录域名根/waves/fonts/fonts.css",
        "https://fonts.loli.net/css2?family=JetBrains+Mono:wght@500;700&family=Oswald:wght@500;700&family=Noto+Sans+SC:wght@400;700&family=Noto+Sans+JP:wght@400;700&family=Noto+Sans+KR:wght@400;700&family=Noto+Color+Emoji&display=swap",
        secret=True,
    ),
    # ==================== 公告配置 ====================
    "PGRAnnOpen": GsBoolConfig(
        "公告推送总开关",
        "公告推送总开关",
        True,
    ),
    "AnnMinuteCheck": GsIntConfig(
        "公告推送时间检测（单位min）",
        "公告推送时间检测（单位min）",
        10,
        60,
    ),
    "AnnActiveGroupDays": GsIntConfig(
        "公告推送活跃群认定天数",
        "群在此天数内有人使用本插件才推送公告，0 表示不过滤",
        42,
        10000,
    ),
    "CacheDaysToKeep": GsIntConfig(
        "保留缓存公告资源天数",
        "自动删除创建时间早于此天数的公告图片缓存，每次启动和每天定时执行",
        42,
        3650,
    ),
    "HideUid": GsBoolConfig(
        "隐藏uid",
        "开启后，所有渲染卡片中显示的UID将以 前2位 + **** + 后2位 的形式显示",
        False,
    ),
}


PGRConfig = StringConfig(
    "PGRUID",
    CONFIG_PATH,
    CONFIG_DEFAULT,
)
