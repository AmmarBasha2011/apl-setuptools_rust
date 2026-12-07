"""مولّد تلقائياً — مكتبة setuptools_rust لـ APL.

مكتبة setuptools_rust للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية setuptools_rust، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SETUPTOOLS_RUST_FUNCS = {
    "سيتوبتولس_روست_بويلد_إنشاء_ونيفيرسال_2_بيناري": "setuptools_rust.build.create_universal2_binary",
    "سيتوبتولس_روست_بويلد_بويلد_روست": "setuptools_rust.build.build_rust",
    "سيتوبتولس_روست_بويلد_بويلد_روست_بويلد_يكستينسيون": "setuptools_rust.build.build_rust.build_extension",
    "سيتوبتولس_روست_بويلد_بويلد_روست_جلب_ديليب_يكست_مسار": "setuptools_rust.build.build_rust.get_dylib_ext_path",
    "سيتوبتولس_روست_بويلد_بويلد_روست_شغّل_فور_يكستينسيون": "setuptools_rust.build.build_rust.run_for_extension",
    "سيتوبتولس_روست_بويلد_بويلد_روست_فيناليز_خيارات": "setuptools_rust.build.build_rust.finalize_options",
    "سيتوبتولس_روست_بويلد_بويلد_روست_ينستال_يكستينسيون": "setuptools_rust.build.build_rust.install_extension",
    "سيتوبتولس_روست_بويلد_بويلد_روست_ينيتياليز_خيارات": "setuptools_rust.build.build_rust.initialize_options",
    "سيتوبتولس_روست_روستك_معلومات_جلب_روست_فيرسيون": "setuptools_rust.rustc_info.get_rust_version",
    "سيتوبتولس_روست_روستك_معلومات_جلب_روست_هوست": "setuptools_rust.rustc_info.get_rust_host",
    "سيتوبتولس_روست_روستك_معلومات_جلب_روستك_كفجس": "setuptools_rust.rustc_info.get_rustc_cfgs",
    "سيتوبتولس_روست_سيتوبتولس_يكست_أضف_روست_يكستينسيون": "setuptools_rust.setuptools_ext.add_rust_extension",
    "سيتوبتولس_روست_سيتوبتولس_يكست_بيبروجيكتومل_إعداد": "setuptools_rust.setuptools_ext.pyprojecttoml_config",
    "سيتوبتولس_روست_سيتوبتولس_يكست_روست_يكستينسيونس": "setuptools_rust.setuptools_ext.rust_extensions",
    "سيتوبتولس_روست_كلين_كلين_روست": "setuptools_rust.clean.clean_rust",
    "سيتوبتولس_روست_كلين_كلين_روست_شغّل_فور_يكستينسيون": "setuptools_rust.clean.clean_rust.run_for_extension",
    "سيتوبتولس_روست_كلين_كلين_روست_ينيتياليز_خيارات": "setuptools_rust.clean.clean_rust.initialize_options",
    "سيتوبتولس_روست_كوماند_روست_كوماند": "setuptools_rust.command.RustCommand",
    "سيتوبتولس_روست_كوماند_روست_كوماند_شغّل": "setuptools_rust.command.RustCommand.run",
    "سيتوبتولس_روست_كوماند_روست_كوماند_شغّل_فور_يكستينسيون": "setuptools_rust.command.RustCommand.run_for_extension",
    "سيتوبتولس_روست_كوماند_روست_كوماند_فيناليز_خيارات": "setuptools_rust.command.RustCommand.finalize_options",
    "سيتوبتولس_روست_كوماند_روست_كوماند_ينيتياليز_خيارات": "setuptools_rust.command.RustCommand.initialize_options",
    "سيتوبتولس_روست_يكستينسيون_بيندينج": "setuptools_rust.extension.Binding",
    "سيتوبتولس_روست_يكستينسيون_روست_بين": "setuptools_rust.extension.RustBin",
    "سيتوبتولس_روست_يكستينسيون_روست_بين_ينتري_بوينتس": "setuptools_rust.extension.RustBin.entry_points",
    "سيتوبتولس_روست_يكستينسيون_روست_يكستينسيون": "setuptools_rust.extension.RustExtension",
    "سيتوبتولس_روست_يكستينسيون_روست_يكستينسيون_جلب_روست_فيرسيون": "setuptools_rust.extension.RustExtension.get_rust_version",
    "سيتوبتولس_روست_يكستينسيون_روست_يكستينسيون_جلب_كارجو_بروفيل": "setuptools_rust.extension.RustExtension.get_cargo_profile",
    "سيتوبتولس_روست_يكستينسيون_روست_يكستينسيون_جلب_ليب_اسم": "setuptools_rust.extension.RustExtension.get_lib_name",
    "سيتوبتولس_روست_يكستينسيون_روست_يكستينسيون_ميتاداتا": "setuptools_rust.extension.RustExtension.metadata",
    "سيتوبتولس_روست_يكستينسيون_روست_يكستينسيون_ينتري_بوينتس": "setuptools_rust.extension.RustExtension.entry_points",
    "سيتوبتولس_روست_يكستينسيون_روست_يكستينسيون_ينستال_سكريبت": "setuptools_rust.extension.RustExtension.install_script",
    "سيتوبتولس_روست_يكستينسيون_ستريب": "setuptools_rust.extension.Strip",
}

SETUPTOOLS_RUST_CONSTS = {
    "سيتوبتولس_روست_روستك_معلومات_TYPE_تشيكينج": "setuptools_rust.rustc_info.TYPE_CHECKING",
    "سيتوبتولس_روست_يكستينسيون_TYPE_تشيكينج": "setuptools_rust.extension.TYPE_CHECKING",
}

IMPORT_MODULES = ['setuptools_rust', 'setuptools_rust.build', 'setuptools_rust.clean', 'setuptools_rust.command', 'setuptools_rust.extension', 'setuptools_rust.rustc_info', 'setuptools_rust.setuptools_ext']
IMPORT_CHECK = r"(?<![\w.])(?:setuptools_rust)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SETUPTOOLS_RUST_HELP = [
    "# setuptools_rust - مكتبة setuptools_rust للغة APL",
]

_SETUPTOOLS_RUST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _setuptools_rust_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SETUPTOOLS_RUST_CONSTS:
        return SETUPTOOLS_RUST_CONSTS[word]
    if word in SETUPTOOLS_RUST_FUNCS:
        return SETUPTOOLS_RUST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SETUPTOOLS_RUST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SETUPTOOLS_RUST_TOKEN.sub(_setuptools_rust_replace, text)
