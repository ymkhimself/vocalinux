"""Chinese script conversion for speech recognition output."""

from functools import lru_cache

from opencc import OpenCC

SIMPLIFIED_CHINESE = "zh-cn"
TRADITIONAL_CHINESE = "zh-tw"


@lru_cache(maxsize=2)
def _get_converter(config: str) -> OpenCC:
    """Return a cached OpenCC converter."""

    return OpenCC(config)


def convert_chinese_script(text: str, language: str) -> str:
    """Convert recognized Chinese text to the selected writing system."""

    if not text:
        return text

    if language in {"zh", SIMPLIFIED_CHINESE}:
        return _get_converter("t2s").convert(text)

    if language == TRADITIONAL_CHINESE:
        return _get_converter("s2t").convert(text)

    return text
