from deep_translator import GoogleTranslator

def quick_translate(text, target):
    if not text or len(text.strip()) == 0:
        return ""
    try:
        # Using GoogleTranslator for reliable translation
        return GoogleTranslator(source='auto', target=target).translate(text)
    except Exception as e:
        print(f"Translation Error: {e}")
        return text

def auto_translate_model_fields(instance, fields):
    """
    Detects if English text has changed and re-translates Hindi/Urdu automatically.
    """
    if not instance.pk:
        for field in fields:
            en_text = getattr(instance, field, "")
            if en_text:
                setattr(instance, f"{field}_hi", quick_translate(en_text, "hi"))
                setattr(instance, f"{field}_ur", quick_translate(en_text, "ur"))
    else:
        old_instance = type(instance).objects.get(pk=instance.pk)
        for field in fields:
            new_en_text = getattr(instance, field, "")
            old_en_text = getattr(old_instance, field, "")

            for lang in ['hi', 'ur']:
                lang_field = f"{field}_{lang}"
                current_lang_val = getattr(instance, lang_field, "")

                if new_en_text != old_en_text or not current_lang_val:
                    if new_en_text:
                        setattr(instance, lang_field, quick_translate(new_en_text, lang))