"""Picnic menu scaling, cooler ice sizing and danger-zone checks (stdlib only)."""
import math

DEMO = {
    "people": 6, "hours_out": 3, "ambient_c": 29, "cooler_liters": 24, "ice_kg": 6,
    "menu": [
        {"name": "sandwiches", "perishable": True, "grams_per_person": 180},
        {"name": "fruit salad", "perishable": True, "grams_per_person": 120},
        {"name": "chips", "perishable": False, "grams_per_person": 60},
        {"name": "cookies", "perishable": False, "grams_per_person": 50},
    ],
}


def _num(data, key, lo, hi):
    v = data.get(key)
    if not isinstance(v, (int, float)) or isinstance(v, bool) or not lo <= v <= hi:
        raise ValueError(f"{key} must be a number between {lo} and {hi}")
    return float(v)


def plan(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    people = int(_num(data, "people", 1, 200))
    hours = _num(data, "hours_out", 0, 24)
    ambient = _num(data, "ambient_c", -15, 50)
    cooler = _num(data, "cooler_liters", 1, 300)
    ice_have = _num(data, "ice_kg", 0, 200)
    menu = data.get("menu")
    if not isinstance(menu, list) or not menu:
        raise ValueError("menu must be a non-empty list")
    items, warnings = [], []
    food_g = perishable_g = 0.0
    for it in menu:
        if not isinstance(it, dict) or not str(it.get("name", "")).strip():
            raise ValueError("each menu item needs a name")
        gpp = _num(it, "grams_per_person", 1, 3000)
        total = round(gpp * people)
        food_g += total
        if it.get("perishable"):
            perishable_g += total
        items.append({"name": str(it["name"]), "perishable": bool(it.get("perishable")),
                      "total_g": total})
    food_kg = round(food_g / 1000, 2)
    # Rule of thumb: roughly 2 parts ice to 1 part food by volume; a full
    # cooler holds cold far better than a half-empty one.
    ice_needed = round(max(food_kg * 1.5, cooler * 0.3), 1)
    danger_limit_h = 1 if ambient > 32 else 2
    if ice_have < ice_needed:
        warnings.append(f"Ice shortfall: bring about {ice_needed} kg of ice "
                        f"(you listed {ice_have:g} kg) and pre-chill the cooler.")
    if perishable_g and hours > danger_limit_h:
        warnings.append(f"Perishables may sit out {hours:g} h, past the {danger_limit_h} h "
                        "danger-zone limit at this temperature: keep them in the cooler "
                        "until serving and discard leftovers left out beyond the limit.")
    if ambient > 32:
        warnings.append("Above 32 C the danger-zone limit drops to 1 hour; "
                        "shade the cooler and open it as rarely as possible.")
    water_l = math.ceil(people * max(0.5, hours * 0.25) * 2) / 2
    checklist = ["cooler pre-chilled, ice on top of food", "raw meat sealed and separate",
                 "thermometer in the cooler (target <= 4 C)", "hand-washing water and soap",
                 "trash bag", "shade for the cooler"]
    if perishable_g:
        checklist.append("serve perishables straight from the cooler, in small batches")
    return {
        "people": people, "hours_out": hours, "ambient_c": ambient,
        "menu_totals": items, "food_kg": food_kg,
        "perishable_kg": round(perishable_g / 1000, 2),
        "ice_needed_kg": ice_needed, "ice_have_kg": ice_have,
        "cooler_target_c": 4, "danger_limit_h": danger_limit_h,
        "drinking_water_l": water_l, "checklist": checklist, "warnings": warnings,
    }
