from translations.mod_dt import TransLate, LangDetect, CodeLang, LanguageList
import sys

print("Python версія:", sys.version)
print("=== deep_translator 3.1.0a0 модуль ===")
print(TransLate("Добрий день", "uk", "en"))
print(LangDetect("Bonjour", "all"))
print(CodeLang("english"))
LanguageList("screen", "Добрий день")