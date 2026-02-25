from googletrans import Translator, LANGUAGES

translator = Translator()


def CodeLang(lang):
   
    if not lang:
        return "Помилка: порожній параметр"

    lang = lang.lower()

    
    if lang in LANGUAGES:
        return LANGUAGES[lang].capitalize()

    
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code

    return "Помилка: мову не знайдено"


def TransLate(text, lang):
    
    try:
        if not text:
            return "Помилка: порожній текст"

        code = CodeLang(lang)

        if "Помилка" in str(code):
            return code

       
        if len(code) > 2:
            code = CodeLang(code)

        result = translator.translate(text, dest=code)
        return result.text

    except Exception as e:
        return f"Помилка перекладу: {str(e)}"


def LangDetect(text):
   
    try:
        
        if not text:
            return "Помилка: порожній текст"

        detection = translator.detect(text)
        lang_name = LANGUAGES.get(detection.lang, "Невідомо").capitalize()

        return f"Мова: {lang_name}, confidence: {detection.confidence}"

    except Exception as e:
        return f"Помилка визначення мови: {str(e)}"


# === Основна програма ===

if __name__ == "__main__":

    print("=== Програма перекладу тексту ===")

    text = input("Введіть текст: ")
    lang = input("Введіть мову перекладу (назва або код): ")

    print("\n--- Результати ---")

    print("1. Визначення мови тексту:")
    print(LangDetect(text))

    print("\n2. Код/назва мови:")
    print(CodeLang(lang))

    print("\n3. Переклад:")
    print(TransLate(text, lang))
