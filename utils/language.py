user_language = {}

def set_user_lang(user_id, lang):
    user_language[user_id] = lang

def get_user_lang(user_id):
    return user_language.get(user_id, "km")

texts = {
    "language_set": {
        "km": "✅ ភាសាត្រូវបានកំណត់ជាភាសាខ្មែរ",
        "en": "✅ Language set to English",
        "zh": "✅ 语言已设置为中文"
    },
    "admin_only": {
        "km": "❌ មានតែ Admin ប៉ុណ្ណោះដែលអាចប្រើប៊ូតុងនេះ",
        "en": "❌ Only admins can use this button",
        "zh": "❌ 只有管理员可以使用此按钮"
    }
}

def get_text(key, lang):
    return texts.get(key, {}).get(lang, texts[key].get("km", key))