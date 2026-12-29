Last updated: 2026-12-07

# مكتبة setuptools_rust للغة APL

مكتبة setuptools_rust للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `setuptools_rust`.

## التثبيت

```
عمار مكتبة تحميل setuptools_rust
```

أو من داخل مشروعك:

```apl
استورد setuptools_rust
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `setuptools_rust`، فلازم تكون متسطبة:

```
pip install setuptools-rust
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 33، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيتوبتولس_روست_بويلد_إنشاء_ونيفيرسال_2_بيناري` | `setuptools_rust.build.create_universal2_binary` | دالة |
| `سيتوبتولس_روست_بويلد_بويلد_روست` | `setuptools_rust.build.build_rust` | دالة |
| `سيتوبتولس_روست_بويلد_بويلد_روست_بويلد_يكستينسيون` | `setuptools_rust.build.build_rust.build_extension` | دالة |
| `سيتوبتولس_روست_بويلد_بويلد_روست_جلب_ديليب_يكست_مسار` | `setuptools_rust.build.build_rust.get_dylib_ext_path` | دالة |
| `سيتوبتولس_روست_بويلد_بويلد_روست_شغّل_فور_يكستينسيون` | `setuptools_rust.build.build_rust.run_for_extension` | دالة |
| `سيتوبتولس_روست_بويلد_بويلد_روست_فيناليز_خيارات` | `setuptools_rust.build.build_rust.finalize_options` | دالة |
| `سيتوبتولس_روست_بويلد_بويلد_روست_ينستال_يكستينسيون` | `setuptools_rust.build.build_rust.install_extension` | دالة |
| `سيتوبتولس_روست_بويلد_بويلد_روست_ينيتياليز_خيارات` | `setuptools_rust.build.build_rust.initialize_options` | دالة |
| `سيتوبتولس_روست_روستك_معلومات_جلب_روست_فيرسيون` | `setuptools_rust.rustc_info.get_rust_version` | دالة |
| `سيتوبتولس_روست_روستك_معلومات_جلب_روست_هوست` | `setuptools_rust.rustc_info.get_rust_host` | دالة |
| `سيتوبتولس_روست_روستك_معلومات_جلب_روستك_كفجس` | `setuptools_rust.rustc_info.get_rustc_cfgs` | دالة |
| `سيتوبتولس_روست_سيتوبتولس_يكست_أضف_روست_يكستينسيون` | `setuptools_rust.setuptools_ext.add_rust_extension` | دالة |
| `سيتوبتولس_روست_سيتوبتولس_يكست_بيبروجيكتومل_إعداد` | `setuptools_rust.setuptools_ext.pyprojecttoml_config` | دالة |
| `سيتوبتولس_روست_سيتوبتولس_يكست_روست_يكستينسيونس` | `setuptools_rust.setuptools_ext.rust_extensions` | دالة |
| `سيتوبتولس_روست_كلين_كلين_روست` | `setuptools_rust.clean.clean_rust` | دالة |
| `سيتوبتولس_روست_كلين_كلين_روست_شغّل_فور_يكستينسيون` | `setuptools_rust.clean.clean_rust.run_for_extension` | دالة |
| `سيتوبتولس_روست_كلين_كلين_روست_ينيتياليز_خيارات` | `setuptools_rust.clean.clean_rust.initialize_options` | دالة |
| `سيتوبتولس_روست_كوماند_روست_كوماند` | `setuptools_rust.command.RustCommand` | دالة |
| `سيتوبتولس_روست_كوماند_روست_كوماند_شغّل` | `setuptools_rust.command.RustCommand.run` | دالة |
| `سيتوبتولس_روست_كوماند_روست_كوماند_شغّل_فور_يكستينسيون` | `setuptools_rust.command.RustCommand.run_for_extension` | دالة |
| `سيتوبتولس_روست_كوماند_روست_كوماند_فيناليز_خيارات` | `setuptools_rust.command.RustCommand.finalize_options` | دالة |
| `سيتوبتولس_روست_كوماند_روست_كوماند_ينيتياليز_خيارات` | `setuptools_rust.command.RustCommand.initialize_options` | دالة |
| `سيتوبتولس_روست_يكستينسيون_بيندينج` | `setuptools_rust.extension.Binding` | دالة |
| `سيتوبتولس_روست_يكستينسيون_روست_بين` | `setuptools_rust.extension.RustBin` | دالة |
| `سيتوبتولس_روست_يكستينسيون_روست_بين_ينتري_بوينتس` | `setuptools_rust.extension.RustBin.entry_points` | دالة |
| `سيتوبتولس_روست_يكستينسيون_روست_يكستينسيون` | `setuptools_rust.extension.RustExtension` | دالة |
| `سيتوبتولس_روست_يكستينسيون_روست_يكستينسيون_جلب_روست_فيرسيون` | `setuptools_rust.extension.RustExtension.get_rust_version` | دالة |
| `سيتوبتولس_روست_يكستينسيون_روست_يكستينسيون_جلب_كارجو_بروفيل` | `setuptools_rust.extension.RustExtension.get_cargo_profile` | دالة |
| `سيتوبتولس_روست_يكستينسيون_روست_يكستينسيون_جلب_ليب_اسم` | `setuptools_rust.extension.RustExtension.get_lib_name` | دالة |
| `سيتوبتولس_روست_يكستينسيون_روست_يكستينسيون_ميتاداتا` | `setuptools_rust.extension.RustExtension.metadata` | دالة |
| `سيتوبتولس_روست_يكستينسيون_روست_يكستينسيون_ينتري_بوينتس` | `setuptools_rust.extension.RustExtension.entry_points` | دالة |
| `سيتوبتولس_روست_يكستينسيون_روست_يكستينسيون_ينستال_سكريبت` | `setuptools_rust.extension.RustExtension.install_script` | دالة |
| `سيتوبتولس_روست_يكستينسيون_ستريب` | `setuptools_rust.extension.Strip` | دالة |
| `سيتوبتولس_روست_روستك_معلومات_TYPE_تشيكينج` | `setuptools_rust.rustc_info.TYPE_CHECKING` | ثابت |
| `سيتوبتولس_روست_يكستينسيون_TYPE_تشيكينج` | `setuptools_rust.extension.TYPE_CHECKING` | ثابت |
