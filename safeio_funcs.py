"""مولّد تلقائياً — مكتبة safeio لـ APL.

مكتبة safeIO للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية safeIO، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SAFEIO_FUNCS = {
    "ساف_IO_ساف_IO_JSON_ملف": "safeIO.safeIO.JSONFile",
    "ساف_IO_ساف_IO_JSON_ملف_ألحق": "safeIO.safeIO.JSONFile.append",
    "ساف_IO_ساف_IO_JSON_ملف_احذف": "safeIO.safeIO.JSONFile.delete",
    "ساف_IO_ساف_IO_JSON_ملف_اسم": "safeIO.safeIO.JSONFile.name",
    "ساف_IO_ساف_IO_JSON_ملف_اقرأ": "safeIO.safeIO.JSONFile.read",
    "ساف_IO_ساف_IO_JSON_ملف_اكتب": "safeIO.safeIO.JSONFile.write",
    "ساف_IO_ساف_IO_JSON_ملف_ديتاتش": "safeIO.safeIO.JSONFile.detach",
    "ساف_IO_ساف_IO_JSON_ملف_رينام": "safeIO.safeIO.JSONFile.rename",
    "ساف_IO_ساف_IO_JSON_ملف_فيلينو": "safeIO.safeIO.JSONFile.fileno",
    "ساف_IO_ساف_IO_JSON_ملف_موف": "safeIO.safeIO.JSONFile.move",
    "ساف_IO_ساف_IO_JSON_ملف_يسفيل": "safeIO.safeIO.JSONFile.isfile",
    "ساف_IO_ساف_IO_بيناري_ملف": "safeIO.safeIO.BinaryFile",
    "ساف_IO_ساف_IO_بيناري_ملف_ألحق": "safeIO.safeIO.BinaryFile.append",
    "ساف_IO_ساف_IO_بيناري_ملف_ابيندلينيس": "safeIO.safeIO.BinaryFile.appendlines",
    "ساف_IO_ساف_IO_بيناري_ملف_احذف": "safeIO.safeIO.BinaryFile.delete",
    "ساف_IO_ساف_IO_بيناري_ملف_اسم": "safeIO.safeIO.BinaryFile.name",
    "ساف_IO_ساف_IO_بيناري_ملف_اقرأ": "safeIO.safeIO.BinaryFile.read",
    "ساف_IO_ساف_IO_بيناري_ملف_اكتب": "safeIO.safeIO.BinaryFile.write",
    "ساف_IO_ساف_IO_بيناري_ملف_ديتاتش": "safeIO.safeIO.BinaryFile.detach",
    "ساف_IO_ساف_IO_بيناري_ملف_ريدلين": "safeIO.safeIO.BinaryFile.readline",
    "ساف_IO_ساف_IO_بيناري_ملف_ريدلينيس": "safeIO.safeIO.BinaryFile.readlines",
    "ساف_IO_ساف_IO_بيناري_ملف_رينام": "safeIO.safeIO.BinaryFile.rename",
    "ساف_IO_ساف_IO_بيناري_ملف_فيلينو": "safeIO.safeIO.BinaryFile.fileno",
    "ساف_IO_ساف_IO_بيناري_ملف_موف": "safeIO.safeIO.BinaryFile.move",
    "ساف_IO_ساف_IO_بيناري_ملف_وريتيلينيس": "safeIO.safeIO.BinaryFile.writelines",
    "ساف_IO_ساف_IO_بيناري_ملف_يسفيل": "safeIO.safeIO.BinaryFile.isfile",
    "ساف_IO_ساف_IO_نص_سيميلاريتي": "safeIO.safeIO.stringSimilarity",
    "ساف_IO_ساف_IO_نص_ملف": "safeIO.safeIO.TextFile",
    "ساف_IO_ساف_IO_نص_ملف_ألحق": "safeIO.safeIO.TextFile.append",
    "ساف_IO_ساف_IO_نص_ملف_ابيندلينيس": "safeIO.safeIO.TextFile.appendlines",
    "ساف_IO_ساف_IO_نص_ملف_احذف": "safeIO.safeIO.TextFile.delete",
    "ساف_IO_ساف_IO_نص_ملف_اسم": "safeIO.safeIO.TextFile.name",
    "ساف_IO_ساف_IO_نص_ملف_اقرأ": "safeIO.safeIO.TextFile.read",
    "ساف_IO_ساف_IO_نص_ملف_اكتب": "safeIO.safeIO.TextFile.write",
    "ساف_IO_ساف_IO_نص_ملف_ديتاتش": "safeIO.safeIO.TextFile.detach",
    "ساف_IO_ساف_IO_نص_ملف_ريدلين": "safeIO.safeIO.TextFile.readline",
    "ساف_IO_ساف_IO_نص_ملف_ريدلينيس": "safeIO.safeIO.TextFile.readlines",
    "ساف_IO_ساف_IO_نص_ملف_رينام": "safeIO.safeIO.TextFile.rename",
    "ساف_IO_ساف_IO_نص_ملف_فيلينو": "safeIO.safeIO.TextFile.fileno",
    "ساف_IO_ساف_IO_نص_ملف_موف": "safeIO.safeIO.TextFile.move",
    "ساف_IO_ساف_IO_نص_ملف_وريتيلينيس": "safeIO.safeIO.TextFile.writelines",
    "ساف_IO_ساف_IO_نص_ملف_يسفيل": "safeIO.safeIO.TextFile.isfile",
    "ساف_IO_ساف_IO_وفيروريت_خطأ": "safeIO.safeIO.OverwriteError",
}

SAFEIO_CONSTS = {
}

IMPORT_MODULES = ['safeIO', 'safeIO.safeIO']
IMPORT_CHECK = r"(?<![\w.])(?:safeIO)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SAFEIO_HELP = [
    "# safeio - مكتبة safeIO للغة APL",
]

_SAFEIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _safeio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SAFEIO_CONSTS:
        return SAFEIO_CONSTS[word]
    if word in SAFEIO_FUNCS:
        return SAFEIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SAFEIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SAFEIO_TOKEN.sub(_safeio_replace, text)
