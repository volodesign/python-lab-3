from deep_translator import GoogleTranslator
from langdetect import detect, DetectorFactory

DetectorFactory.seed = 0

def SuportedLangs():
    try:
        return GoogleTranslator.get_supported_languages(as_dict=True)
    except:
        return {}
    
def CodeLang(lang: str) -> str:
    if not isinstance(lang, str):
        return "Помилка, це не рядок"
    s = lang.strip().lower()

    langs = SuportedLangs()
    codes_to_names = {v: k for k, v in langs.items()}

    if s in codes_to_names:
        return codes_to_names[s]
    if s in langs:
        return langs[s]
    return "Невідома мова"

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        src = scr.strip().lower()
        tgt = dest.strip().lower()
        if scr == "" or src == "auto":
            src = "auto"
        
        res = GoogleTranslator(source=src, target=tgt).translate(text)
        return res
    except:
        return "Помилка перекладу"
    
def LangDetect(text: str, set: str = "all") -> str:
    try:
        lang_code = detect(text)
        conf = 1.0

        if set == "lang":
            return lang_code
        if set == "confidence":
            return str(conf)
        return f"{lang_code} {conf}"
    except:
        return "Помилка визначення мови"
    
def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        langs = SuportedLangs()
        header = f"{'N':<4}{'Language':<20}{'ISO-639 code':<12}{'Text':<}"
        lines = [header, "-" * 70]
        n = 1
        for name in sorted(langs.keys()):
            code = langs[name]
            translated = ""

            if text:
                translated = TransLate(text, "auto", code)

            line = f"{n:<4}{name:<20}{code:<12}{translated}"
            lines.append(line)
            n += 1
        
        content = "\n".join(lines)

        if out == "file":
            with open("languages_dt_ld.txt", "w", encoding="utf-8") as f:
                f.write(content + "\nOk\n")
            return "Ok"
        else:
            print(content)
            print("Ok")
            return "Ok"
    except:
        return "Помилка виведення списку мов"