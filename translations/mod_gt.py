from googletrans import Translator, LANGUAGES, LANGCODES

def _to_code(lang_like: str) -> str:
    if not isinstance(lang_like, str):
        return ""
    s = lang_like.strip().lower()
    if s == "auto":
        return "auto"
    if s in LANGUAGES:
        return s                 
    if s in LANGCODES:
        return LANGCODES[s]      
    return ""                    

def CodeLang(lang: str) -> str:
    if not isinstance(lang, str):
        return "Помилка, це не рядок"
    s = lang.strip().lower()

    if s in LANGUAGES:
        return LANGUAGES[s]

    if s in LANGCODES:
        return LANGCODES[s]

    return "Помилка, невідома мова"


async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        src_code = _to_code(scr) or "auto"
        dest_code = _to_code(dest)
        if dest_code == "":
            return "Помилка, невідома мова призначення"

        tr = Translator()
        res = await tr.translate(text, src=src_code, dest=dest_code)
        return res.text
    except:
        return "Помилка перекладу"

async def LangDetect(text: str, set: str = "all") -> str:
    try:
        tr = Translator()
        det = await tr.detect(text)
        lang_code = det.lang
        conf = det.confidence

        if set == "lang":
            return lang_code
        if set == "confidence":
            return str(conf)
        return f"{lang_code} {conf}"
    except:
        return "Помилка визначення мови"

async def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        header = f"{'N':<4}{'Language':<20}{'ISO-639 code':<12}{'Text':<}"
        lines = [header, "-" * 70]

        pairs = sorted(LANGUAGES.items(), key=lambda x: x[1])
        n = 1
        tr = Translator()
        for code, name in pairs:
            translated = ""
            if text:
                try:
                    dest_code = _to_code(code)
                    if dest_code == "":
                        dest_code = code
                    res = await tr.translate(text, src="auto", dest=dest_code)
                    translated = res.text
                except:
                    translated = "Помилка перекладу"
            line = f"{n:<4}{name:<20}{code:<12}{translated}"
            lines.append(line)
            n += 1

        content = "\n".join(lines)

        if out == "file":
            with open("languages.txt", "w", encoding="utf-8") as f:
                f.write(content + "\nOk\n")
            return "Ok"
        else:
            print(content)
            print("Ok")
            return "Ok"
    except:
        return "Помилка формування списку"