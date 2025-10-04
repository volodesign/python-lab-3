import asyncio
from translations.mod_gt import TransLate, LangDetect, CodeLang, LanguageList

async def run():

    print("=== googletrans модуль ===")
    print(await TransLate("Добрий день", "uk", "en"))
    print(await LangDetect("Hello world", "all"))
    print(CodeLang("uk"))
    print(CodeLang("ukrainian"))
    await LanguageList("screen", "Добрий день")

asyncio.run(run())