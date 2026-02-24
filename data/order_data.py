INGREDIENT_BUN_ID = '61c0c5a71d1f82001bdaaa6d'
INGREDIENT_MAIN_ID = '61c0c5a71d1f82001bdaaa71'
FAKE_INGREDIENT_ID = '1234567890abcdefghijklmn'


def get_order_with_ingredients():
    return {
        "ingredients": [
            INGREDIENT_BUN_ID,
            INGREDIENT_MAIN_ID,
            INGREDIENT_BUN_ID,
        ]
    }


def get_empty_ingredients():
    return {"ingredients": []}


def get_fake_ingredients():
    return {"ingredients": [FAKE_INGREDIENT_ID]}
