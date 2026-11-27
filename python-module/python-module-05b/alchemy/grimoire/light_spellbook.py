def light_spell_allowed_ingredients():
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str):
    from .light_validator import validate_ingredients

    validation = validate_ingredients(ingredients)

    if validation.endswith(" - VALID"):
        return f"Spell recorded: {spell_name} ({validation})"

    return f"Spell rejected: {spell_name} ({validation})"
