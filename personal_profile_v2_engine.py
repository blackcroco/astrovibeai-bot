from personal_profile_engine import (
    generate_personal_profile as generate_personal_profile_v1,
)

from natal_chart_engine import (
    calculate_natal_chart,
)

from natal_profile_interpreter import (
    interpret_natal_chart,
    format_natal_interpretation,
)

def generate_personal_profile_v2(
    sign,
    language="fr",
    birth_date=None,
    birth_time=None,
    birth_time_known=None,
    birth_place=None,
    birth_timezone=None,
    birth_latitude=None,
    birth_longitude=None,
):
    # --- LIGNE CORRIGÉE ICI ---
    # On accepte maintenant les 5 langues
    if language not in ("fr", "en", "es", "ar", "ru"):
        language = "fr"

    base_profile = generate_personal_profile_v1(
        sign=sign,
        language=language,
        birth_date=birth_date,
        birth_time=birth_time,
        birth_time_known=birth_time_known,
        birth_place=birth_place,
    )

    natal_data_available = (
        birth_date is not None
        and bool(birth_place)
        and bool(birth_timezone)
        and birth_latitude is not None
        and birth_longitude is not None
    )

    if not natal_data_available:
        return base_profile

    try:
        natal_chart = calculate_natal_chart(
            birth_date=birth_date,
            birth_time=birth_time,
            birth_time_known=birth_time_known,
            birth_place=birth_place,
            birth_timezone=birth_timezone,
            birth_latitude=birth_latitude,
            birth_longitude=birth_longitude,
        )

        if not natal_chart.get("calculated"):
            return base_profile

        # On passe la langue à l'interpréteur natal
        # S'il ne gère que fr et en, il fera du fr par défaut, 
        # mais le texte final sera traduit par notre fonction IA
        natal_interpretation = interpret_natal_chart(
            natal_chart,
            language="en" if language == "en" else "fr", 
        )

        if not natal_interpretation.get("available"):
            return base_profile

        natal_text = format_natal_interpretation(
            natal_interpretation,
            language="en" if language == "en" else "fr",
        )

        if not natal_text:
            return base_profile

        # Titre du séparateur
        if language == "en":
            separator_title = "🌌 YOUR PERSONAL NATAL CHART"
        else:
            separator_title = "🌌 TON THÈME NATAL PERSONNALISÉ"

        # On assemble le tout
        final_profile = (
            base_profile
            + "\n\n"
            + separator_title
            + "\n\n"
            + natal_text
        )

        # --- TRADUCTION IA FINALE ---
        # Si la langue est l'espagnol, l'arabe ou le russe, on traduit TOUT le texte
        if language in ("es", "ar", "ru"):
            from personal_profile_engine import translate_text_with_ai
            print(f"Traduction du profil complet en {language}...")
            final_profile = translate_text_with_ai(final_profile, language)

        return final_profile

    except Exception as error:
        print(
            "AstroVibe natal profile fallback:",
            type(error).__name__,
            str(error),
        )

        return base_profile
