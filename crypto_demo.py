import base64
import hashlib

print("эксперимент А Base64")
text = "Учебный проект"
encoded = base64.b64encode(text.encode("utf-8")).decode("utf-8")
decoded = base64.b64decode(encoded).decode("utf-8")
print(f"Исходная строка: {text}")
print(f"Закодировано: {encoded}")
print(f"Восстановлено: {decoded}")

print("\nэксперимент Б SHA-256")
text = "Учебный проект"
hash1 = hashlib.sha256(text.encode("utf-8")).hexdigest()
print(f"Хеш 1: {hash1}")

text_modified = "Учебный проекТ"
hash2 = hashlib.sha256(text_modified.encode("utf-8")).hexdigest()
print(f"Хеш 2 (изменен 1 символ): {hash2}")
print(f"Хеши совпадают? {hash1 == hash2}")
