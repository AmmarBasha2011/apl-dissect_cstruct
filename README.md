Last updated: 2026-12-04

# مكتبة dissect_cstruct للغة APL

مكتبة dissect للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dissect`.

## التثبيت

```
عمار مكتبة تحميل dissect_cstruct
```

أو من داخل مشروعك:

```apl
استورد dissect
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dissect`، فلازم تكون متسطبة:

```
pip install dissect.cstruct
```

## الكلمات اللي بتضيفها

**144 عنصراً عربياً** (الدوال: 106، الثوابت: 38).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديسيكت_كستروكت_أنواع_أساس_أساس_اري` | `dissect.cstruct.types.base.BaseArray` | دالة |
| `ديسيكت_كستروكت_أنواع_أساس_أساس_نوع` | `dissect.cstruct.types.base.BaseType` | دالة |
| `ديسيكت_كستروكت_أنواع_أساس_أساس_نوع_اكتب` | `dissect.cstruct.types.base.BaseType.write` | دالة |
| `ديسيكت_كستروكت_أنواع_أساس_أساس_نوع_دومبس` | `dissect.cstruct.types.base.BaseType.dumps` | دالة |
| `ديسيكت_كستروكت_أنواع_أساس_اري` | `dissect.cstruct.types.base.Array` | دالة |
| `ديسيكت_كستروكت_أنواع_أساس_ميتا_نوع` | `dissect.cstruct.types.base.MetaType` | دالة |
| `ديسيكت_كستروكت_أنواع_أساس_ميتا_نوع_اقرأ` | `dissect.cstruct.types.base.MetaType.read` | دالة |
| `ديسيكت_كستروكت_أنواع_أساس_ميتا_نوع_اكتب` | `dissect.cstruct.types.base.MetaType.write` | دالة |
| `ديسيكت_كستروكت_أنواع_أساس_ميتا_نوع_دومبس` | `dissect.cstruct.types.base.MetaType.dumps` | دالة |
| `ديسيكت_كستروكت_أنواع_أساس_ميتا_نوع_ريدس` | `dissect.cstruct.types.base.MetaType.reads` | دالة |
| `ديسيكت_كستروكت_أنواع_باكيد_باكيد` | `dissect.cstruct.types.packed.Packed` | دالة |
| `ديسيكت_كستروكت_أنواع_بوينتير_بوينتير` | `dissect.cstruct.types.pointer.Pointer` | دالة |
| `ديسيكت_كستروكت_أنواع_بوينتير_بوينتير_ديريفيرينك` | `dissect.cstruct.types.pointer.Pointer.dereference` | دالة |
| `ديسيكت_كستروكت_أنواع_حرف_حرف` | `dissect.cstruct.types.char.Char` | دالة |
| `ديسيكت_كستروكت_أنواع_حرف_حرف_اري` | `dissect.cstruct.types.char.CharArray` | دالة |
| `ديسيكت_كستروكت_أنواع_ستروكتور_اتحاد` | `dissect.cstruct.types.structure.Union` | دالة |
| `ديسيكت_كستروكت_أنواع_ستروكتور_اتحاد_بروكسي` | `dissect.cstruct.types.structure.UnionProxy` | دالة |
| `ديسيكت_كستروكت_أنواع_ستروكتور_اتحاد_ميتا_نوع` | `dissect.cstruct.types.structure.UnionMetaType` | دالة |
| `ديسيكت_كستروكت_أنواع_ستروكتور_اترسيتير` | `dissect.cstruct.types.structure.attrsetter` | دالة |
| `ديسيكت_كستروكت_أنواع_ستروكتور_ستروكتور` | `dissect.cstruct.types.structure.Structure` | دالة |
| `ديسيكت_كستروكت_أنواع_ستروكتور_ستروكتور_قيم_بروكسي` | `dissect.cstruct.types.structure.StructureValuesProxy` | دالة |
| `ديسيكت_كستروكت_أنواع_ستروكتور_ستروكتور_ميتا_نوع` | `dissect.cstruct.types.structure.StructureMetaType` | دالة |
| `ديسيكت_كستروكت_أنواع_ستروكتور_ستروكتور_ميتا_نوع_أضف_فيلد` | `dissect.cstruct.types.structure.StructureMetaType.add_field` | دالة |
| `ديسيكت_كستروكت_أنواع_ستروكتور_ستروكتور_ميتا_نوع_بدء_حدّث` | `dissect.cstruct.types.structure.StructureMetaType.start_update` | دالة |
| `ديسيكت_كستروكت_أنواع_ستروكتور_ستروكتور_ميتا_نوع_كوميت` | `dissect.cstruct.types.structure.StructureMetaType.commit` | دالة |
| `ديسيكت_كستروكت_أنواع_ستروكتور_فيلد` | `dissect.cstruct.types.structure.Field` | دالة |
| `ديسيكت_كستروكت_أنواع_صحيح_صحيح` | `dissect.cstruct.types.int.Int` | دالة |
| `ديسيكت_كستروكت_أنواع_علم_علم` | `dissect.cstruct.types.flag.Flag` | دالة |
| `ديسيكت_كستروكت_أنواع_فويد_فويد` | `dissect.cstruct.types.void.Void` | دالة |
| `ديسيكت_كستروكت_أنواع_فويد_فويد_اري` | `dissect.cstruct.types.void.VoidArray` | دالة |
| `ديسيكت_كستروكت_أنواع_ليب_128_ليب128` | `dissect.cstruct.types.leb128.LEB128` | دالة |
| `ديسيكت_كستروكت_أنواع_وتشار_وتشار` | `dissect.cstruct.types.wchar.Wchar` | دالة |
| `ديسيكت_كستروكت_أنواع_وتشار_وتشار_اري` | `dissect.cstruct.types.wchar.WcharArray` | دالة |
| `ديسيكت_كستروكت_أنواع_ينوم_ينوم` | `dissect.cstruct.types.enum.Enum` | دالة |
| `ديسيكت_كستروكت_أنواع_ينوم_ينوم_ميتا_نوع` | `dissect.cstruct.types.enum.EnumMetaType` | دالة |
| `ديسيكت_كستروكت_بارسير_C_ستيل_بارسير` | `dissect.cstruct.parser.CStyleParser` | دالة |
| `ديسيكت_كستروكت_بارسير_C_ستيل_بارسير_بارس` | `dissect.cstruct.parser.CStyleParser.parse` | دالة |
| `ديسيكت_كستروكت_بارسير_بارسير` | `dissect.cstruct.parser.Parser` | دالة |
| `ديسيكت_كستروكت_بارسير_بارسير_بارس` | `dissect.cstruct.parser.Parser.parse` | دالة |
| `ديسيكت_كستروكت_بارسير_توكين` | `dissect.cstruct.parser.Token` | دالة |
| `ديسيكت_كستروكت_بارسير_توكين_بارسير` | `dissect.cstruct.parser.TokenParser` | دالة |
| `ديسيكت_كستروكت_بارسير_توكين_بارسير_بارس` | `dissect.cstruct.parser.TokenParser.parse` | دالة |
| `ديسيكت_كستروكت_بارسير_توكين_كوليكتيون` | `dissect.cstruct.parser.TokenCollection` | دالة |
| `ديسيكت_كستروكت_بارسير_توكين_كوليكتيون_أضف` | `dissect.cstruct.parser.TokenCollection.add` | دالة |
| `ديسيكت_كستروكت_بارسير_توكين_كونسومير` | `dissect.cstruct.parser.TokenConsumer` | دالة |
| `ديسيكت_كستروكت_بارسير_توكين_كونسومير_استهلك` | `dissect.cstruct.parser.TokenConsumer.consume` | دالة |
| `ديسيكت_كستروكت_بارسير_توكين_كونسومير_ريسيت_أعلام` | `dissect.cstruct.parser.TokenConsumer.reset_flags` | دالة |
| `ديسيكت_كستروكت_بارسير_توكين_كونسومير_يول` | `dissect.cstruct.parser.TokenConsumer.eol` | دالة |
| `ديسيكت_كستروكت_بيتبوفير_بيت_بوفير` | `dissect.cstruct.bitbuffer.BitBuffer` | دالة |
| `ديسيكت_كستروكت_بيتبوفير_بيت_بوفير_اقرأ` | `dissect.cstruct.bitbuffer.BitBuffer.read` | دالة |
| `ديسيكت_كستروكت_بيتبوفير_بيت_بوفير_اكتب` | `dissect.cstruct.bitbuffer.BitBuffer.write` | دالة |
| `ديسيكت_كستروكت_بيتبوفير_بيت_بوفير_ريسيت` | `dissect.cstruct.bitbuffer.BitBuffer.reset` | دالة |
| `ديسيكت_كستروكت_بيتبوفير_بيت_بوفير_فلوش` | `dissect.cstruct.bitbuffer.BitBuffer.flush` | دالة |
| `ديسيكت_كستروكت_تولس_ستوبجين_جينيرات_تيبيهينت` | `dissect.cstruct.tools.stubgen.generate_typehint` | دالة |
| `ديسيكت_كستروكت_تولس_ستوبجين_جينيرات_جينيريك_ستوب` | `dissect.cstruct.tools.stubgen.generate_generic_stub` | دالة |
| `ديسيكت_كستروكت_تولس_ستوبجين_جينيرات_ستروكتور_ستوب` | `dissect.cstruct.tools.stubgen.generate_structure_stub` | دالة |
| `ديسيكت_كستروكت_تولس_ستوبجين_جينيرات_كستروكت_ستوب` | `dissect.cstruct.tools.stubgen.generate_cstruct_stub` | دالة |
| `ديسيكت_كستروكت_تولس_ستوبجين_جينيرات_ملف_ستوب` | `dissect.cstruct.tools.stubgen.generate_file_stub` | دالة |
| `ديسيكت_كستروكت_تولس_ستوبجين_جينيرات_ينوم_ستوب` | `dissect.cstruct.tools.stubgen.generate_enum_stub` | دالة |
| `ديسيكت_كستروكت_تولس_ستوبجين_حمّل_مودول` | `dissect.cstruct.tools.stubgen.load_module` | دالة |
| `ديسيكت_كستروكت_تولس_ستوبجين_سيتوب_لوجير` | `dissect.cstruct.tools.stubgen.setup_logger` | دالة |
| `ديسيكت_كستروكت_تولس_ستوبجين_مين` | `dissect.cstruct.tools.stubgen.main` | دالة |
| `ديسيكت_كستروكت_كومبيلير_كومبيل` | `dissect.cstruct.compiler.compile` | دالة |
| `ديسيكت_كستروكت_كومبيلير_كومبيلير` | `dissect.cstruct.compiler.Compiler` | دالة |
| `ديسيكت_كستروكت_كومبيلير_كومبيلير_كومبيل` | `dissect.cstruct.compiler.Compiler.compile` | دالة |
| `ديسيكت_كستروكت_كومبيلير_كومبيلير_كومبيل_اقرأ` | `dissect.cstruct.compiler.Compiler.compile_read` | دالة |
| `ديسيكت_كستروكت_وتيلس_ب_16` | `dissect.cstruct.utils.p16` | دالة |
| `ديسيكت_كستروكت_وتيلس_ب_32` | `dissect.cstruct.utils.p32` | دالة |
| `ديسيكت_كستروكت_وتيلس_ب_64` | `dissect.cstruct.utils.p64` | دالة |
| `ديسيكت_كستروكت_وتيلس_ب_8` | `dissect.cstruct.utils.p8` | دالة |
| `ديسيكت_كستروكت_وتيلس_باك` | `dissect.cstruct.utils.pack` | دالة |
| `ديسيكت_كستروكت_وتيلس_دومبستروكت` | `dissect.cstruct.utils.dumpstruct` | دالة |
| `ديسيكت_كستروكت_وتيلس_سواب` | `dissect.cstruct.utils.swap` | دالة |
| `ديسيكت_كستروكت_وتيلس_سواب_16` | `dissect.cstruct.utils.swap16` | دالة |
| `ديسيكت_كستروكت_وتيلس_سواب_32` | `dissect.cstruct.utils.swap32` | دالة |
| `ديسيكت_كستروكت_وتيلس_سواب_64` | `dissect.cstruct.utils.swap64` | دالة |
| `ديسيكت_كستروكت_وتيلس_هيكسدومب` | `dissect.cstruct.utils.hexdump` | دالة |
| `ديسيكت_كستروكت_وتيلس_و_16` | `dissect.cstruct.utils.u16` | دالة |
| `ديسيكت_كستروكت_وتيلس_و_32` | `dissect.cstruct.utils.u32` | دالة |
| `ديسيكت_كستروكت_وتيلس_و_64` | `dissect.cstruct.utils.u64` | دالة |
| `ديسيكت_كستروكت_وتيلس_و_8` | `dissect.cstruct.utils.u8` | دالة |
| `ديسيكت_كستروكت_وتيلس_ونباك` | `dissect.cstruct.utils.unpack` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون` | `dissect.cstruct.expression.Expression` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_بريسيدينك` | `dissect.cstruct.expression.Expression.precedence` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير` | `dissect.cstruct.expression.ExpressionTokenizer` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_استهلك` | `dissect.cstruct.expression.ExpressionTokenizer.consume` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_الفا` | `dissect.cstruct.expression.ExpressionTokenizer.alpha` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_النوم` | `dissect.cstruct.expression.ExpressionTokenizer.alnum` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_توكينيز` | `dissect.cstruct.expression.ExpressionTokenizer.tokenize` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_جلب_توكين` | `dissect.cstruct.expression.ExpressionTokenizer.get_token` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_ديجيت` | `dissect.cstruct.expression.ExpressionTokenizer.digit` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_طابق` | `dissect.cstruct.expression.ExpressionTokenizer.match` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_هيكسديجيت` | `dissect.cstruct.expression.ExpressionTokenizer.hexdigit` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_وبيراتور` | `dissect.cstruct.expression.ExpressionTokenizer.operator` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_يكوال` | `dissect.cstruct.expression.ExpressionTokenizer.equal` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_توكينيزير_يول` | `dissect.cstruct.expression.ExpressionTokenizer.eol` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_هل_رقم` | `dissect.cstruct.expression.Expression.is_number` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_يفالوات` | `dissect.cstruct.expression.Expression.evaluate` | دالة |
| `ديسيكت_كستروكت_يكسبريسيون_يكسبريسيون_يفالوات_يكسب` | `dissect.cstruct.expression.Expression.evaluate_exp` | دالة |
| `ديسيكت_كستروكت_يكسيبتيونس_اري_حجم_خطأ` | `dissect.cstruct.exceptions.ArraySizeError` | دالة |
| `ديسيكت_كستروكت_يكسيبتيونس_بارسير_خطأ` | `dissect.cstruct.exceptions.ParserError` | دالة |
| `ديسيكت_كستروكت_يكسيبتيونس_خطأ` | `dissect.cstruct.exceptions.Error` | دالة |
| `ديسيكت_كستروكت_يكسيبتيونس_ريسولف_خطأ` | `dissect.cstruct.exceptions.ResolveError` | دالة |
| `ديسيكت_كستروكت_يكسيبتيونس_نول_بوينتير_ديريفيرينك` | `dissect.cstruct.exceptions.NullPointerDereference` | دالة |
| `ديسيكت_كستروكت_يكسيبتيونس_يكسبريسيون_بارسير_خطأ` | `dissect.cstruct.exceptions.ExpressionParserError` | دالة |
| `ديسيكت_كستروكت_يكسيبتيونس_يكسبريسيون_توكينيزير_خطأ` | `dissect.cstruct.exceptions.ExpressionTokenizerError` | دالة |
| `ديسيكت_كستروكت_أنواع_أساس_EOF` | `dissect.cstruct.types.base.EOF` | ثابت |
| `ديسيكت_كستروكت_أنواع_أساس_TYPE_تشيكينج` | `dissect.cstruct.types.base.TYPE_CHECKING` | ثابت |
| `ديسيكت_كستروكت_أنواع_باكيد_EOF` | `dissect.cstruct.types.packed.EOF` | ثابت |
| `ديسيكت_كستروكت_أنواع_باكيد_TYPE_تشيكينج` | `dissect.cstruct.types.packed.TYPE_CHECKING` | ثابت |
| `ديسيكت_كستروكت_أنواع_بوينتير_TYPE_تشيكينج` | `dissect.cstruct.types.pointer.TYPE_CHECKING` | ثابت |
| `ديسيكت_كستروكت_أنواع_حرف_EOF` | `dissect.cstruct.types.char.EOF` | ثابت |
| `ديسيكت_كستروكت_أنواع_حرف_TYPE_تشيكينج` | `dissect.cstruct.types.char.TYPE_CHECKING` | ثابت |
| `ديسيكت_كستروكت_أنواع_ستروكتور_TYPE_تشيكينج` | `dissect.cstruct.types.structure.TYPE_CHECKING` | ثابت |
| `ديسيكت_كستروكت_أنواع_صحيح_TYPE_تشيكينج` | `dissect.cstruct.types.int.TYPE_CHECKING` | ثابت |
| `ديسيكت_كستروكت_أنواع_علم_PY_311` | `dissect.cstruct.types.flag.PY_311` | ثابت |
| `ديسيكت_كستروكت_أنواع_فويد_TYPE_تشيكينج` | `dissect.cstruct.types.void.TYPE_CHECKING` | ثابت |
| `ديسيكت_كستروكت_أنواع_ليب_128_TYPE_تشيكينج` | `dissect.cstruct.types.leb128.TYPE_CHECKING` | ثابت |
| `ديسيكت_كستروكت_أنواع_وتشار_EOF` | `dissect.cstruct.types.wchar.EOF` | ثابت |
| `ديسيكت_كستروكت_أنواع_ينوم_PY_311` | `dissect.cstruct.types.enum.PY_311` | ثابت |
| `ديسيكت_كستروكت_أنواع_ينوم_PY_312` | `dissect.cstruct.types.enum.PY_312` | ثابت |
| `ديسيكت_كستروكت_أنواع_ينوم_TYPE_تشيكينج` | `dissect.cstruct.types.enum.TYPE_CHECKING` | ثابت |
| `ديسيكت_كستروكت_بارسير_TYPE_تشيكينج` | `dissect.cstruct.parser.TYPE_CHECKING` | ثابت |
| `ديسيكت_كستروكت_بيتبوفير_TYPE_تشيكينج` | `dissect.cstruct.bitbuffer.TYPE_CHECKING` | ثابت |
| `ديسيكت_كستروكت_تولس_ستوبجين_TYPE_تشيكينج` | `dissect.cstruct.tools.stubgen.TYPE_CHECKING` | ثابت |
| `ديسيكت_كستروكت_كومبيلير_TYPE_تشيكينج` | `dissect.cstruct.compiler.TYPE_CHECKING` | ثابت |
| `ديسيكت_كستروكت_وتيلس_COLOR_BG_BLUE` | `dissect.cstruct.utils.COLOR_BG_BLUE` | ثابت |
| `ديسيكت_كستروكت_وتيلس_COLOR_BG_CYAN` | `dissect.cstruct.utils.COLOR_BG_CYAN` | ثابت |
| `ديسيكت_كستروكت_وتيلس_COLOR_BG_GREEN` | `dissect.cstruct.utils.COLOR_BG_GREEN` | ثابت |
| `ديسيكت_كستروكت_وتيلس_COLOR_BG_RED` | `dissect.cstruct.utils.COLOR_BG_RED` | ثابت |
| `ديسيكت_كستروكت_وتيلس_COLOR_BG_WHITE` | `dissect.cstruct.utils.COLOR_BG_WHITE` | ثابت |
| `ديسيكت_كستروكت_وتيلس_COLOR_BG_بوربل` | `dissect.cstruct.utils.COLOR_BG_PURPLE` | ثابت |
| `ديسيكت_كستروكت_وتيلس_COLOR_BG_يلو` | `dissect.cstruct.utils.COLOR_BG_YELLOW` | ثابت |
| `ديسيكت_كستروكت_وتيلس_COLOR_BLUE` | `dissect.cstruct.utils.COLOR_BLUE` | ثابت |
| `ديسيكت_كستروكت_وتيلس_COLOR_CYAN` | `dissect.cstruct.utils.COLOR_CYAN` | ثابت |
| `ديسيكت_كستروكت_وتيلس_COLOR_GREEN` | `dissect.cstruct.utils.COLOR_GREEN` | ثابت |
| `ديسيكت_كستروكت_وتيلس_COLOR_RED` | `dissect.cstruct.utils.COLOR_RED` | ثابت |
| `ديسيكت_كستروكت_وتيلس_COLOR_WHITE` | `dissect.cstruct.utils.COLOR_WHITE` | ثابت |
| `ديسيكت_كستروكت_وتيلس_COLOR_بوربل` | `dissect.cstruct.utils.COLOR_PURPLE` | ثابت |
| `ديسيكت_كستروكت_وتيلس_COLOR_نورمال` | `dissect.cstruct.utils.COLOR_NORMAL` | ثابت |
| `ديسيكت_كستروكت_وتيلس_COLOR_يلو` | `dissect.cstruct.utils.COLOR_YELLOW` | ثابت |
| `ديسيكت_كستروكت_وتيلس_TYPE_تشيكينج` | `dissect.cstruct.utils.TYPE_CHECKING` | ثابت |
| `ديسيكت_كستروكت_وتيلس_برينتابل` | `dissect.cstruct.utils.PRINTABLE` | ثابت |
| `ديسيكت_كستروكت_يكسبريسيون_TYPE_تشيكينج` | `dissect.cstruct.expression.TYPE_CHECKING` | ثابت |
