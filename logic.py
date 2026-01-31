from  data import verbs, animals, fruits

import random


def create_final_dict(valor1, valor2):
    CLASES = {
        "verbs": verbs,
        "animals": animals,
        "fruits": fruits
    }
    NIVELES = {
        "easy": 5,
        "medium": 10,
        "hard": 15
    }

    clase = CLASES[valor1]
    nivel = NIVELES[valor2]

    items = list(clase.items())
    random.shuffle(items)
    
    preguntas_list = []
    for spanish, english in items[:nivel]:
        preguntas_list.append({
            "pregunta": f"¿Cómo se dice '{spanish}' en inglés?",
            "respuesta": english
        })
    
    return preguntas_list



def score_quiz(diccionario_final):
    score = 0
    for palabra in diccionario_final:
        print(f"¿Cómo se dice {palabra} en inglés?: ")
        eleccion = input()
        if eleccion.strip().lower() == diccionario_final[palabra]:
            score += 1

    return score