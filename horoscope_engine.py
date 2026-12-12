import os
import random
import requests
from datetime import datetime, timezone

SIGN_NAMES = {
    "fr": {"♈ Bélier": "Bélier", "♉ Taureau": "Taureau", "♊ Gémeaux": "Gémeaux", "♋ Cancer": "Cancer", "♌ Lion": "Lion", "♍ Vierge": "Vierge", "♎ Balance": "Balance", "♏ Scorpion": "Scorpion", "♐ Sagittaire": "Sagittaire", "♑ Capricorne": "Capricorne", "♒ Verseau": "Verseau", "♓ Poissons": "Poissons"},
    "en": {"♈ Bélier": "Aries", "♉ Taureau": "Taurus", "♊ Gémeaux": "Gemini", "♋ Cancer": "Cancer", "♌ Lion": "Leo", "♍ Vierge": "Virgo", "♎ Balance": "Libra", "♏ Scorpion": "Scorpio", "♐ Sagittaire": "Sagittarius", "♑ Capricorne": "Capricorn", "♒ Verseau": "Aquarius", "♓ Poissons": "Pisces"},
    "es": {"♈ Bélier": "Aries", "♉ Taureau": "Tauro", "♊ Gémeaux": "Géminis", "♋ Cancer": "Cáncer", "♌ Lion": "Leo", "♍ Vierge": "Virgo", "♎ Balance": "Libra", "♏ Scorpion": "Escorpio", "♐ Sagittaire": "Sagitario", "♑ Capricorne": "Capricornio", "♒ Verseau": "Acuario", "♓ Poissons": "Piscis"},
    "ar": {"♈ Bélier": "الحمل", "♉ Taureau": "الثور", "♊ Gémeaux": "الجوزاء", "♋ Cancer": "السرطان", "♌ Lion": "الأسد", "♍ Vierge": "العذراء", "♎ Balance": "الميزان", "♏ Scorpion": "العقرب", "♐ Sagittaire": "القوس", "♑ Capricorne": "الجدي", "♒ Verseau": "الدلو", "♓ Poissons": "الحوت"},
    "ru": {"♈ Bélier": "Овен", "♉ Taureau": "Телец", "♊ Gémeaux": "Близнецы", "♋ Cancer": "Рак", "♌ Lion": "Лев", "♍ Vierge": "Дева", "♎ Balance": "Весы", "♏ Scorpion": "Скорпион", "♐ Sagittaire": "Стрелец", "♑ Capricorne": "Козерог", "♒ Verseau": "Водолей", "♓ Poissons": "Рыбы"}
}

def generate_daily_horoscope(sign, language="fr"):
    today = datetime.now(timezone.utc).date()
    date_display = today.strftime("%d/%m/%Y")
    
    if language not in SIGN_NAMES:
        language = "fr"
        
    sign_name = SIGN_NAMES.get(language, SIGN_NAMES["fr"]).get(sign)
    
    if not sign_name:
        return None

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return "❌ Erreur : Clé API Groq manquante."

    lang_names = {"fr": "French", "en": "English", "es": "Spanish", "ar": "Arabic", "ru": "Russian"}
    target_lang_name = lang_names.get(language, "French")

    # Le prompt est modifié pour être plus court et inviter au Premium
    prompt = f"""
    Tu es un astrologue expert. Rédige un horoscope quotidien court et percutant pour le signe {sign_name}.
    La date d'aujourd'hui est le {date_display}.
    
    Rédige le texte entièrement en {target_lang_name}.
    La structure doit être EXACTEMENT la suivante :
    
    🌌 ASTROVIBE • {date_display}
    {sign_name.upper()}
    
    ✨ TENDANCE DU JOUR
    [Écris UNE seule phrase d'introduction sur l'énergie du jour.]
    
    ❤️ AMOUR • [Note sur 10]/10
    [Écris UNE phrase courte de conseil amoureux.]
    
    💼 TRAVAIL • [Note sur 10]/10
    [Écris UNE phrase courte de conseil professionnel.]
    
    🌿 BIEN-ÊTRE • [Note sur 10]/10
    [Écris UNE phrase courte sur la vitalité.]
    
    🍀 CHANCE • [Note sur 10]/10
    🎨 Couleur : [Choisis une couleur]
    🔢 Nombre : [Choisis un nombre entre 1 et 22]
    💫 Mot-clé : [Choisis un mot-clé]
    
    ──────────────
    💎 Envie de connaître les moments exacts de ta journée et ton analyse complète ? Découvre le Mode Premium !
    """

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={
                "model": "openai/gpt-oss-20b",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.8
            },
            timeout=20
        )
        
        result = response.json()
        if "choices" in result:
            return result["choices"][0]["message"]["content"].strip()
        else:
            print(f"Erreur Groq Horoscope: {result}")
            return None
            
    except Exception as e:
        print(f"Exception Horoscope IA: {e}")
        return None
