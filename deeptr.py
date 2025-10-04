from translations.mod_dt_ld import TransLate, LangDetect, CodeLang, LanguageList

print("=== deep_translator + langdetect модуль ===")
print(TransLate("Добрий день", "uk", "de"))
print(LangDetect("Goeie dag", "all"))
print(CodeLang("af"))
LanguageList("screen", "Добрий день")