from django.core.exceptions import ValidationError

def validate_forbidden_words(text):
    forbidden_words = ['ерунда', 'глупость', 'чепуха']
    for word in forbidden_words:
        if word.lower() in text.lower():
            raise ValidationError(f"Запрещенное слово: {word}")
