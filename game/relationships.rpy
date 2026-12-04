default relationships = {
    "diego": 20,
    "ramon": 20,
    "juliano": 20
}

# Pontuações que já desbloquearam cenas.
default relationship_unlocks = {
    "diego": [],
    "ramon": [],
    "juliano": []
}

init python:

    # Tags das imagens dos personagens e seus relacionamentos.
    # None significa que o personagem não possui termômetro.
    CHARACTER_RELATIONSHIPS = {
        "diego": "diego",
        "ramon": "ramon",
        "juliano": "juliano",
    }

    # Limites que desbloqueiam cenas.
    RELATIONSHIP_THRESHOLDS = {
        "diego": (25, 50, 75),
        "ramon": (25, 50, 75),
        "juliano": (25, 50, 75)
    }

    RELATIONSHIP_INFO = {
        "diego": {
            "name": "Diego",
            "color": "#12534d"
        },
        "ramon": {
            "name": "Ramón",
            "color": "#4046a9"
        },
        "juliano": {
            "name": "Juliano",
            "color": "#d26573"
        }
    }

    def sum_relationship(character, amount):

        if character not in relationships:
            raise ValueError("Relacionamento inexistente: " + character)

        old_value = relationships[character]

        new_value = max(0, min(100, old_value + amount))
        # Eu fiz no meme, mas seria interessante ter uma mecânica de relacionamento negativo.
        # Ai a HUD do loveômetro ficaria com um coração quebrado e barra comecaria a encher ao contrário.
        # new_value = old_value + amount

        relationships[character] = new_value

        # Desbloqueia os marcos que foram alcançados.
        for threshold in RELATIONSHIP_THRESHOLDS.get(character, ()):

            if old_value < threshold <= new_value:
                if threshold not in relationship_unlocks[character]:
                    relationship_unlocks[character].append(threshold)

    def get_active_relationship():

        showing = renpy.get_showing_tags("master")

        # Personagens presentes, ignorando Guilherme.
        present = [
            tag for tag in CHARACTER_RELATIONSHIPS
            if tag != "g" and tag in showing
        ]

        # O termômetro só aparece quando existe exatamente um.
        if len(present) != 1:
            return None

        return CHARACTER_RELATIONSHIPS[present[0]]

    def get_highest_relationship(exclude=None):
        exclude = exclude or []

        candidates = {
            character: score
            for character, score in relationships.items()
            if character not in exclude
        }

        if not candidates:
            return None

        character = max(candidates, key=candidates.get)

        return {
            "id": character,
            **RELATIONSHIP_INFO[character],
            "score": relationships[character]
        }