from enum import Enum


class Language(str, Enum):
    ENGLISH = "en"
    MARATHI = "mr"
    HINDI = "hi"
    UNKNOWN = "unknown"


class DocumentType(str, Enum):
    GR = "government_resolution"
    CIRCULAR = "circular"
    NOTICE = "notice"
    OTHER = "other"