import re
from django.core.exceptions import ValidationError
from datetime import date


def validate_password_strength(password):
    if len(password) < 8:
        raise ValidationError("Пароль должен содержать не менее 8 символов")
    if not re.search(r'\d', password):
        raise ValidationError("Пароль должен содержать хотя бы одну цифру")

def validate_email_domain(email):
    allowed_domains = ['mail.ru', 'yandex.ru']
    domain = email.split('@')[-1]
    if domain not in allowed_domains:
        raise ValidationError(f"Разрешены только домены: {', '.join(allowed_domains)}")

def validate_age_18(date_of_birth):
    today = date.today()
    age = today.year - date_of_birth.year - (
        (today.month, today.day) < (date_of_birth.month, date_of_birth.day)
    )
    if age < 18:
        raise ValidationError("Пользователь должен быть старше 18 лет")
