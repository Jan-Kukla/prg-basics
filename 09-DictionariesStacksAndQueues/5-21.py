import json
star_wars = {
"preequele": 13,
"oryginał": 46,
"seequele": 79,
"rebelianci": 34,
"wojny klonów": 23
}

with open("starwars.json", "w", encoding="utf-8") as plik:
    json.dump(star_wars,plik,ensure_ascii=False)