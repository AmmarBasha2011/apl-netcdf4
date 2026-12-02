"""مولّد تلقائياً — مكتبة netcdf4 لـ APL.

ملفات البيانات العلمية netCDF.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية netCDF4، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NETCDF4_FUNCS = {
    "نت_سيدف_وتيلس_برودكاستيد_شاب": "netCDF4.utils.broadcasted_shape",
    "نت_سيدف_وتيلس_نسينفو": "netCDF4.utils.ncinfo",
    "نت_سيدف_وتيلس_نك_3_تونك_4": "netCDF4.utils.nc3tonc4",
    "نت_سيدف_وتيلس_نك_4_تونك_3": "netCDF4.utils.nc4tonc3",
}

NETCDF4_CONSTS = {
    "نت_سيدف_NC_بيرسيست": "netCDF4.NC_PERSIST",
    "نت_سيدف_NC_ديسكليس": "netCDF4.NC_DISKLESS",
}

IMPORT_MODULES = ['netCDF4', 'netCDF4.utils']
IMPORT_CHECK = r"(?<![\w.])(?:netCDF4)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NETCDF4_HELP = [
    "# netcdf4 - ملفات البيانات العلمية netCDF",
]

_NETCDF4_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _netcdf4_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NETCDF4_CONSTS:
        return NETCDF4_CONSTS[word]
    if word in NETCDF4_FUNCS:
        return NETCDF4_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NETCDF4_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NETCDF4_TOKEN.sub(_netcdf4_replace, text)
