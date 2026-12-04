"""مولّد تلقائياً — مكتبة dissect_cstruct لـ APL.

مكتبة dissect للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dissect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DISSECT_CSTRUCT_FUNCS = {
    "ديسيكت_كستروكت_أنواع_أساس_أساس_اري": "dissect.cstruct.types.base.BaseArray",
    "ديسيكت_كستروكت_أنواع_أساس_أساس_نوع": "dissect.cstruct.types.base.BaseType",
    "ديسيكت_كستروكت_أنواع_أساس_أساس_نوع_اكتب": "dissect.cstruct.types.base.BaseType.write",
    "ديسيكت_كستروكت_أنواع_أساس_أساس_نوع_دومبس": "dissect.cstruct.types.base.BaseType.dumps",
    "ديسيكت_كستروكت_أنواع_أساس_اري": "dissect.cstruct.types.base.Array",
    "ديسيكت_كستروكت_أنواع_أساس_ميتا_نوع": "dissect.cstruct.types.base.MetaType",
    "ديسيكت_كستروكت_أنواع_أساس_ميتا_نوع_اقرأ": "dissect.cstruct.types.base.MetaType.read",
    "ديسيكت_كستروكت_أنواع_أساس_ميتا_نوع_اكتب": "dissect.cstruct.types.base.MetaType.write",
    "ديسيكت_كستروكت_أنواع_أساس_ميتا_نوع_دومبس": "dissect.cstruct.types.base.MetaType.dumps",
    "ديسيكت_كستروكت_أنواع_أساس_ميتا_نوع_ريدس": "dissect.cstruct.types.base.MetaType.reads",
    "ديسيكت_كستروكت_أنواع_باكيد_باكيد": "dissect.cstruct.types.packed.Packed",
    "ديسيكت_كستروكت_أنواع_بوينتير_بوينتير": "dissect.cstruct.types.pointer.Pointer",
    "ديسيكت_كستروكت_أنواع_بوينتير_بوينتير_ديريفيرينك": "dissect.cstruct.types.pointer.Pointer.dereference",
    "ديسيكت_كستروكت_أنواع_حرف_حرف": "dissect.cstruct.types.char.Char",
    "ديسيكت_كستروكت_أنواع_حرف_حرف_اري": "dissect.cstruct.types.char.CharArray",
    "ديسيكت_كستروكت_أنواع_ستروكتور_اتحاد": "dissect.cstruct.types.structure.Union",
    "ديسيكت_كستروكت_أنواع_ستروكتور_اتحاد_بروكسي": "dissect.cstruct.types.structure.UnionProxy",
    "ديسيكت_كستروكت_أنواع_ستروكتور_اتحاد_ميتا_نوع": "dissect.cstruct.types.structure.UnionMetaType",
    "ديسيكت_كستروكت_أنواع_ستروكتور_اترسيتير": "dissect.cstruct.types.structure.attrsetter",
    "ديسيكت_كستروكت_أنواع_ستروكتور_ستروكتور": "dissect.cstruct.types.structure.Structure",
    "ديسيكت_كستروكت_أنواع_ستروكتور_ستروكتور_قيم_بروكسي": "dissect.cstruct.types.structure.StructureValuesProxy",
    "ديسيكت_كستروكت_أنواع_ستروكتور_ستروكتور_ميتا_نوع": "dissect.cstruct.types.structure.StructureMetaType",
    "ديسيكت_كستروكت_أنواع_ستروكتور_ستروكتور_ميتا_نوع_أضف_فيلد": "dissect.cstruct.types.structure.StructureMetaType.add_field",
    "ديسيكت_كستروكت_أنواع_ستروكتور_ستروكتور_ميتا_نوع_بدء_حدّث": "dissect.cstruct.types.structure.StructureMetaType.start_update",
    "ديسيكت_كستروكت_أنواع_ستروكتور_ستروكتور_ميتا_نوع_كوميت": "dissect.cstruct.types.structure.StructureMetaType.commit",
    "ديسيكت_كستروكت_أنواع_ستروكتور_فيلد": "dissect.cstruct.types.structure.Field",
    "ديسيكت_كستروكت_أنواع_صحيح_صحيح": "dissect.cstruct.types.int.Int",
    "ديسيكت_كستروكت_أنواع_علم_علم": "dissect.cstruct.types.flag.Flag",
    "ديسيكت_كستروكت_أنواع_فويد_فويد": "dissect.cstruct.types.void.Void",
    "ديسيكت_كستروكت_أنواع_فويد_فويد_اري": "dissect.cstruct.types.void.VoidArray",
    "ديسيكت_كستروكت_أنواع_ليب_128_ليب128": "dissect.cstruct.types.leb128.LEB128",
    "ديسيكت_كستروكت_أنواع_وتشار_وتشار": "dissect.cstruct.types.wchar.Wchar",
    "ديسيكت_كستروكت_أنواع_وتشار_وتشار_اري": "dissect.cstruct.types.wchar.WcharArray",
    "ديسيكت_كستروكت_أنواع_ينوم_ينوم": "dissect.cstruct.types.enum.Enum",
    "ديسيكت_كستروكت_أنواع_ينوم_ينوم_ميتا_نوع": "dissect.cstruct.types.enum.EnumMetaType",
    "ديسيكت_كستروكت_بارسير_C_ستيل_بارسير": "dissect.cstruct.parser.CStyleParser",
    "ديسيكت_كستروكت_بارسير_C_ستيل_بارسير_بارس": "dissect.cstruct.parser.CStyleParser.parse",
    "ديسيكت_كستروكت_بارسير_بارسير": "dissect.cstruct.parser.Parser",
    "ديسيكت_كستروكت_بارسير_بارسير_بارس": "dissect.cstruct.parser.Parser.parse",
    "ديسيكت_كستروكت_بارسير_توكين": "dissect.cstruct.parser.Token",
    "ديسيكت_كستروكت_بارسير_توكين_بارسير": "dissect.cstruct.parser.TokenParser",
    "ديسيكت_كستروكت_بارسير_توكين_بارسير_بارس": "dissect.cstruct.parser.TokenParser.parse",
    "ديسيكت_كستروكت_بارسير_توكين_كوليكتيون": "dissect.cstruct.parser.TokenCollection",
    "ديسيكت_كستروكت_بارسير_توكين_كوليكتيون_أضف": "dissect.cstruct.parser.TokenCollection.add",
    "ديسيكت_كستروكت_بارسير_توكين_كونسومير": "dissect.cstruct.parser.TokenConsumer",
    "ديسيكت_كستروكت_بارسير_توكين_كونسومير_استهلك": "dissect.cstruct.parser.TokenConsumer.consume",
    "ديسيكت_كستروكت_بارسير_توكين_كونسومير_ريسيت_أعلام": "dissect.cstruct.parser.TokenConsumer.reset_flags",
    "ديسيكت_كستروكت_بارسير_توكين_كونسومير_يول": "dissect.cstruct.parser.TokenConsumer.eol",
    "ديسيكت_كستروكت_بيتبوفير_بيت_بوفير": "dissect.cstruct.bitbuffer.BitBuffer",
    "ديسيكت_كستروكت_بيتبوفير_بيت_بوفير_اقرأ": "dissect.cstruct.bitbuffer.BitBuffer.read",
    "ديسيكت_كستروكت_بيتبوفير_بيت_بوفير_اكتب": "dissect.cstruct.bitbuffer.BitBuffer.write",
    "ديسيكت_كستروكت_بيتبوفير_بيت_بوفير_ريسيت": "dissect.cstruct.bitbuffer.BitBuffer.reset",
    "ديسيكت_كستروكت_بيتبوفير_بيت_بوفير_فلوش": "dissect.cstruct.bitbuffer.BitBuffer.flush",
    "ديسيكت_كستروكت_تولس_ستوبجين_جينيرات_تيبيهينت": "dissect.cstruct.tools.stubgen.generate_typehint",
    "ديسيكت_كستروكت_تولس_ستوبجين_جينيرات_جينيريك_ستوب": "dissect.cstruct.tools.stubgen.generate_generic_stub",
    "ديسيكت_كستروكت_تولس_ستوبجين_جينيرات_ستروكتور_ستوب": "dissect.cstruct.tools.stubgen.generate_structure_stub",
    "ديسيكت_كستروكت_تولس_ستوبجين_جينيرات_كستروكت_ستوب": "dissect.cstruct.tools.stubgen.generate_cstruct_stub",
    "ديسيكت_كستروكت_تولس_ستوبجين_جينيرات_ملف_ستوب": "dissect.cstruct.tools.stubgen.generate_file_stub",
    "ديسيكت_كستروكت_تولس_ستوبجين_جينيرات_ينوم_ستوب": "dissect.cstruct.tools.stubgen.generate_enum_stub",
    "ديسيكت_كستروكت_تولس_ستوبجين_حمّل_مودول": "dissect.cstruct.tools.stubgen.load_module",
    "ديسيكت_كستروكت_تولس_ستوبجين_سيتوب_لوجير": "dissect.cstruct.tools.stubgen.setup_logger",
    "ديسيكت_كستروكت_تولس_ستوبجين_مين": "dissect.cstruct.tools.stubgen.main",
    "ديسيكت_كستروكت_كومبيلير_كومبيل": "dissect.cstruct.compiler.compile",
    "ديسيكت_كستروكت_كومبيلير_كومبيلير": "dissect.cstruct.compiler.Compiler",
    "ديسيكت_كستروكت_كومبيلير_كومبيلير_كومبيل": "dissect.cstruct.compiler.Compiler.compile",
    "ديسيكت_كستروكت_كومبيلير_كومبيلير_كومبيل_اقرأ": "dissect.cstruct.compiler.Compiler.compile_read",
    "ديسيكت_كستروكت_وتيلس_ب_16": "dissect.cstruct.utils.p16",
    "ديسيكت_كستروكت_وتيلس_ب_32": "dissect.cstruct.utils.p32",
    "ديسيكت_كستروكت_وتيلس_ب_64": "dissect.cstruct.utils.p64",
    "ديسيكت_كستروكت_وتيلس_ب_8": "dissect.cstruct.utils.p8",
    "ديسيكت_كستروكت_وتيلس_باك": "dissect.cstruct.utils.pack",
    "ديسيكت_كستروكت_وتيلس_دومبستروكت": "dissect.cstruct.utils.dumpstruct",
    "ديسيكت_كستروكت_وتيلس_سواب": "dissect.cstruct.utils.swap",
    "ديسيكت_كستروكت_وتيلس_سواب_16": "dissect.cstruct.utils.swap16",
    "ديسيكت_كستروكت_وتيلس_سواب_32": "dissect.cstruct.utils.swap32",
    "ديسيكت_كستروكت_وتيلس_سواب_64": "dissect.cstruct.utils.swap64",
    "ديسيكت_كستروكت_وتيلس_هيكسدومب": "dissect.cstruct.utils.hexdump",
    "ديسيكت_كستروكت_وتيلس_و_16": "dissect.cstruct.utils.u16",
    "ديسيكت_كستروكت_وتيلس_و_32": "dissect.cstruct.utils.u32",
    "ديسيكت_كستروكت_وتيلس_و_64": "dissect.cstruct.utils.u64",
    "ديسيكت_كستروكت_وتيلس_و_8": "dissect.cstruct.utils.u8",
    "ديسيكت_كستروكت_وتيلس_ونباك": "dissect.cstruct.utils.unpack",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون": "dissect.cstruct.expression.Expression",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_بريسيدينك": "dissect.cstruct.expression.Expression.precedence",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير": "dissect.cstruct.expression.ExpressionTokenizer",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_استهلك": "dissect.cstruct.expression.ExpressionTokenizer.consume",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_الفا": "dissect.cstruct.expression.ExpressionTokenizer.alpha",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_النوم": "dissect.cstruct.expression.ExpressionTokenizer.alnum",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_توكينيز": "dissect.cstruct.expression.ExpressionTokenizer.tokenize",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_جلب_توكين": "dissect.cstruct.expression.ExpressionTokenizer.get_token",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_ديجيت": "dissect.cstruct.expression.ExpressionTokenizer.digit",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_طابق": "dissect.cstruct.expression.ExpressionTokenizer.match",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_هيكسديجيت": "dissect.cstruct.expression.ExpressionTokenizer.hexdigit",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_وبيراتور": "dissect.cstruct.expression.ExpressionTokenizer.operator",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_يكوال": "dissect.cstruct.expression.ExpressionTokenizer.equal",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_يول": "dissect.cstruct.expression.ExpressionTokenizer.eol",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_هل_رقم": "dissect.cstruct.expression.Expression.is_number",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_يفالوات": "dissect.cstruct.expression.Expression.evaluate",
    "ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_يفالوات_يكسب": "dissect.cstruct.expression.Expression.evaluate_exp",
    "ديسيكت_كستروكت_يكسيبتيونس_اري_حجم_خطأ": "dissect.cstruct.exceptions.ArraySizeError",
    "ديسيكت_كستروكت_يكسيبتيونس_بارسير_خطأ": "dissect.cstruct.exceptions.ParserError",
    "ديسيكت_كستروكت_يكسيبتيونس_خطأ": "dissect.cstruct.exceptions.Error",
    "ديسيكت_كستروكت_يكسيبتيونس_ريسولف_خطأ": "dissect.cstruct.exceptions.ResolveError",
    "ديسيكت_كستروكت_يكسيبتيونس_نول_بوينتير_ديريفيرينك": "dissect.cstruct.exceptions.NullPointerDereference",
    "ديسيكت_كستروكت_يكسيبتيونس_يكسبريسيون_بارسير_خطأ": "dissect.cstruct.exceptions.ExpressionParserError",
    "ديسيكت_كستروكت_يكسيبتيونس_يكسبريسيون_توكينيزير_خطأ": "dissect.cstruct.exceptions.ExpressionTokenizerError",
}

DISSECT_CSTRUCT_CONSTS = {
    "ديسيكت_كستروكت_أنواع_أساس_EOF": "dissect.cstruct.types.base.EOF",
    "ديسيكت_كستروكت_أنواع_أساس_TYPE_تشيكينج": "dissect.cstruct.types.base.TYPE_CHECKING",
    "ديسيكت_كستروكت_أنواع_باكيد_EOF": "dissect.cstruct.types.packed.EOF",
    "ديسيكت_كستروكت_أنواع_باكيد_TYPE_تشيكينج": "dissect.cstruct.types.packed.TYPE_CHECKING",
    "ديسيكت_كستروكت_أنواع_بوينتير_TYPE_تشيكينج": "dissect.cstruct.types.pointer.TYPE_CHECKING",
    "ديسيكت_كستروكت_أنواع_حرف_EOF": "dissect.cstruct.types.char.EOF",
    "ديسيكت_كستروكت_أنواع_حرف_TYPE_تشيكينج": "dissect.cstruct.types.char.TYPE_CHECKING",
    "ديسيكت_كستروكت_أنواع_ستروكتور_TYPE_تشيكينج": "dissect.cstruct.types.structure.TYPE_CHECKING",
    "ديسيكت_كستروكت_أنواع_صحيح_TYPE_تشيكينج": "dissect.cstruct.types.int.TYPE_CHECKING",
    "ديسيكت_كستروكت_أنواع_علم_PY_311": "dissect.cstruct.types.flag.PY_311",
    "ديسيكت_كستروكت_أنواع_فويد_TYPE_تشيكينج": "dissect.cstruct.types.void.TYPE_CHECKING",
    "ديسيكت_كستروكت_أنواع_ليب_128_TYPE_تشيكينج": "dissect.cstruct.types.leb128.TYPE_CHECKING",
    "ديسيكت_كستروكت_أنواع_وتشار_EOF": "dissect.cstruct.types.wchar.EOF",
    "ديسيكت_كستروكت_أنواع_ينوم_PY_311": "dissect.cstruct.types.enum.PY_311",
    "ديسيكت_كستروكت_أنواع_ينوم_PY_312": "dissect.cstruct.types.enum.PY_312",
    "ديسيكت_كستروكت_أنواع_ينوم_TYPE_تشيكينج": "dissect.cstruct.types.enum.TYPE_CHECKING",
    "ديسيكت_كستروكت_بارسير_TYPE_تشيكينج": "dissect.cstruct.parser.TYPE_CHECKING",
    "ديسيكت_كستروكت_بيتبوفير_TYPE_تشيكينج": "dissect.cstruct.bitbuffer.TYPE_CHECKING",
    "ديسيكت_كستروكت_تولس_ستوبجين_TYPE_تشيكينج": "dissect.cstruct.tools.stubgen.TYPE_CHECKING",
    "ديسيكت_كستروكت_كومبيلير_TYPE_تشيكينج": "dissect.cstruct.compiler.TYPE_CHECKING",
    "ديسيكت_كستروكت_وتيلس_COLOR_BG_BLUE": "dissect.cstruct.utils.COLOR_BG_BLUE",
    "ديسيكت_كستروكت_وتيلس_COLOR_BG_CYAN": "dissect.cstruct.utils.COLOR_BG_CYAN",
    "ديسيكت_كستروكت_وتيلس_COLOR_BG_GREEN": "dissect.cstruct.utils.COLOR_BG_GREEN",
    "ديسيكت_كستروكت_وتيلس_COLOR_BG_RED": "dissect.cstruct.utils.COLOR_BG_RED",
    "ديسيكت_كستروكت_وتيلس_COLOR_BG_WHITE": "dissect.cstruct.utils.COLOR_BG_WHITE",
    "ديسيكت_كستروكت_وتيلس_COLOR_BG_بوربل": "dissect.cstruct.utils.COLOR_BG_PURPLE",
    "ديسيكت_كستروكت_وتيلس_COLOR_BG_يلو": "dissect.cstruct.utils.COLOR_BG_YELLOW",
    "ديسيكت_كستروكت_وتيلس_COLOR_BLUE": "dissect.cstruct.utils.COLOR_BLUE",
    "ديسيكت_كستروكت_وتيلس_COLOR_CYAN": "dissect.cstruct.utils.COLOR_CYAN",
    "ديسيكت_كستروكت_وتيلس_COLOR_GREEN": "dissect.cstruct.utils.COLOR_GREEN",
    "ديسيكت_كستروكت_وتيلس_COLOR_RED": "dissect.cstruct.utils.COLOR_RED",
    "ديسيكت_كستروكت_وتيلس_COLOR_WHITE": "dissect.cstruct.utils.COLOR_WHITE",
    "ديسيكت_كستروكت_وتيلس_COLOR_بوربل": "dissect.cstruct.utils.COLOR_PURPLE",
    "ديسيكت_كستروكت_وتيلس_COLOR_نورمال": "dissect.cstruct.utils.COLOR_NORMAL",
    "ديسيكت_كستروكت_وتيلس_COLOR_يلو": "dissect.cstruct.utils.COLOR_YELLOW",
    "ديسيكت_كستروكت_وتيلس_TYPE_تشيكينج": "dissect.cstruct.utils.TYPE_CHECKING",
    "ديسيكت_كستروكت_وتيلس_برينتابل": "dissect.cstruct.utils.PRINTABLE",
    "ديسيكت_كستروكت_يكسبريسيون_TYPE_تشيكينج": "dissect.cstruct.expression.TYPE_CHECKING",
}

IMPORT_MODULES = ['dissect', 'dissect.cstruct.bitbuffer', 'dissect.cstruct.compiler', 'dissect.cstruct.cstruct', 'dissect.cstruct.exceptions', 'dissect.cstruct.expression', 'dissect.cstruct.parser', 'dissect.cstruct.tools.stubgen', 'dissect.cstruct.types.base', 'dissect.cstruct.types.char', 'dissect.cstruct.types.enum', 'dissect.cstruct.types.flag', 'dissect.cstruct.types.int', 'dissect.cstruct.types.leb128', 'dissect.cstruct.types.packed', 'dissect.cstruct.types.pointer', 'dissect.cstruct.types.structure', 'dissect.cstruct.types.void', 'dissect.cstruct.types.wchar', 'dissect.cstruct.utils']
IMPORT_CHECK = r"(?<![\w.])(?:dissect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DISSECT_CSTRUCT_HELP = [
    "# dissect_cstruct - مكتبة dissect للغة APL",
]

_DISSECT_CSTRUCT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dissect_cstruct_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DISSECT_CSTRUCT_CONSTS:
        return DISSECT_CSTRUCT_CONSTS[word]
    if word in DISSECT_CSTRUCT_FUNCS:
        return DISSECT_CSTRUCT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DISSECT_CSTRUCT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DISSECT_CSTRUCT_TOKEN.sub(_dissect_cstruct_replace, text)
