import os
import requests

from weekly_engine import generate_weekly_horoscope
from premium_daily_engine import generate_premium_daily
from premium_forecast_engine import (
    generate_monthly_horoscope,
    generate_yearly_horoscope
)
from premium_compatibility_engine import (
    generate_premium_compatibility as generate_deep_compatibility
)


# ==================================================
# IDENTIFIANTS DES FONCTIONNALITES PREMIUM
# ==================================================

PREMIUM_DAILY = "daily"
PREMIUM_WEEKLY = "weekly"
PREMIUM_MONTHLY = "monthly"
PREMIUM_YEARLY = "yearly"
PREMIUM_COMPATIBILITY = "compatibility"
PREMIUM_NOTIFICATIONS = "notifications"
PREMIUM_SUBSCRIPTION = "subscription"


# ==================================================
# FONCTION DE TRADUCTION IA
# ==================================================

def translate_text_with_ai(text, target_language):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return text

    lang_names = {"es": "Spanish", "ar": "Arabic", "ru": "Russian"}
    target_lang_name = lang_names.get(target_language, "Spanish")

    prompt = f"Translate the following astrology text into {target_lang_name}. Keep the emojis and the formatting exactly the same. Only return the translated text, no introduction.\n\nText:\n{text}"

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={
                "model": "llama3-8b-8192",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.1
            },
            timeout=30
        )
        result = response.json()
        return result["choices"][0]["message"]["content"].strip()
    except Exception as e:
        print(f"Erreur de traduction IA: {e}")
        return text


# ==================================================
# RESULTATS STANDARDISES
# ==================================================

def premium_result(
    status,
    content=None,
    feature=None
):
    return {
        "status": status,
        "content": content,
        "feature": feature
    }


# ==================================================
# ASTRO HEBDOMADAIRE
# ==================================================

def generate_weekly(sign, language):
    content = generate_weekly_horoscope(
        sign,
        language
    )

    if not content:
        return premium_result(
            status="error",
            feature=PREMIUM_WEEKLY
        )

    if language in ("es", "ar", "ru"):
        content = translate_text_with_ai(content, language)

    return premium_result(
        status="success",
        content=content,
        feature=PREMIUM_WEEKLY
    )


# ==================================================
# ASTRO DU JOUR +
# ==================================================

def generate_daily_plus(sign, language):
    content = generate_premium_daily(
        sign,
        language
    )

    if not content:
        return premium_result(
            status="error",
            feature=PREMIUM_DAILY
        )

    if language in ("es", "ar", "ru"):
        content = translate_text_with_ai(content, language)

    return premium_result(
        status="success",
        content=content,
        feature=PREMIUM_DAILY
    )



# ==================================================
# ASTRO MENSUEL
# ==================================================
def generate_monthly(sign, language):
    content = generate_monthly_horoscope(
        sign,
        language
    )

    if not content:
        return premium_result(
            status="error",
            feature=PREMIUM_MONTHLY
        )

    if language in ("es", "ar", "ru"):
        content = translate_text_with_ai(content, language)

    return premium_result(
        status="success",
        content=content,
        feature=PREMIUM_MONTHLY
    )



# ==================================================
# ASTRO ANNUEL
# ==================================================

def generate_yearly(sign, language):
    content = generate_yearly_horoscope(
        sign,
        language
    )

    if not content:
        return premium_result(
            status="error",
            feature=PREMIUM_YEARLY
        )

    if language in ("es", "ar", "ru"):
        content = translate_text_with_ai(content, language)

    return premium_result(
        status="success",
        content=content,
        feature=PREMIUM_YEARLY
    )



# ==================================================
# COMPATIBILITE PREMIUM
# ==================================================

def generate_premium_compatibility(
    first_sign,
    second_sign,
    language
):
    content = generate_deep_compatibility(
        first_sign,
        second_sign,
        language
    )

    if not content:
        return premium_result(
            status="error",
            feature=PREMIUM_COMPATIBILITY
        )

    if language in ("es", "ar", "ru"):
        content = translate_text_with_ai(content, language)

    return premium_result(
        status="success",
        content=content,
        feature=PREMIUM_COMPATIBILITY
    )



# ==================================================
# NOTIFICATIONS
# ==================================================

def get_notifications_settings(
    user_id,
    language
):
    # La gestion des notifications sera ajoutée ici.
    return premium_result(
        status="coming_soon",
        feature=PREMIUM_NOTIFICATIONS
    )


# ==================================================
# ABONNEMENT
# ==================================================

def get_subscription_info(
    user_id,
    language
):
    # La gestion de l'abonnement sera ajoutée ici.
    return premium_result(
        status="coming_soon",
        feature=PREMIUM_SUBSCRIPTION
    )


# ==================================================
# ROUTEUR PREMIUM CENTRAL
# ==================================================

def generate_premium_feature(
    feature,
    sign=None,
    language="fr",
    user_id=None,
    second_sign=None
):
    # On accepte maintenant les 5 langues
    if language not in ("fr", "en", "es", "ar", "ru"):
        language = "fr"

    if feature == PREMIUM_WEEKLY:
        if not sign:
            return premium_result(status="missing_sign", feature=feature)
        return generate_weekly(sign, language)

    if feature == PREMIUM_DAILY:
        if not sign:
            return premium_result(status="missing_sign", feature=feature)
        return generate_daily_plus(sign, language)

    if feature == PREMIUM_MONTHLY:
        if not sign:
            return premium_result(status="missing_sign", feature=feature)
        return generate_monthly(sign, language)

    if feature == PREMIUM_YEARLY:
        if not sign:
            return premium_result(status="missing_sign", feature=feature)
        return generate_yearly(sign, language)

    if feature == PREMIUM_COMPATIBILITY:
        if not sign:
            return premium_result(status="missing_sign", feature=feature)
        if not second_sign:
            return premium_result(status="missing_second_sign", feature=feature)
        return generate_premium_compatibility(sign, second_sign, language)

    if feature == PREMIUM_NOTIFICATIONS:
        if not user_id:
            return premium_result(status="missing_user", feature=feature)
        return get_notifications_settings(user_id, language)

    if feature == PREMIUM_SUBSCRIPTION:
        if not user_id:
            return premium_result(status="missing_user", feature=feature)
        return get_subscription_info(user_id, language)

    return premium_result(status="unknown_feature", feature=feature)
