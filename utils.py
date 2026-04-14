def format_output(text, width=40):
    """Форматирует текст по центру."""
    return text.center(width, "-")

def validate_name(name):
    """Проверяет корректность имени."""
    return bool(name and name.strip())
