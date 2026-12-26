
from learning_content import learning_modules


def generate_learning_path(level, skills, goal):

    completed = set(skills)
    learning_path = []

    if goal == "Artificial Intelligence":
        relevant = learning_modules

    elif goal == "Machine Learning":
        relevant = [
            module for module in learning_modules
            if module["category"] in [
                "Programming", "Data Science",
                "Mathematics", "AI"
            ]
        ]

    elif goal == "Data Science":
        relevant = [
            module for module in learning_modules
            if module["category"] in [
                "Programming", "Data Science",
                "Mathematics"
            ]
        ]

    elif goal == "Deep Learning":
        relevant = [
            module for module in learning_modules
            if module["category"] in [
                "Programming", "Mathematics", "AI"
            ]
        ]

    else:
        relevant = [
            module for module in learning_modules
            if module["category"] == "Programming"
        ]

    added = set()

    def add_module(module):
        name = module["name"]

        if name in added or name in completed:
            return

        for prerequisite in module["prerequisite"]:
            prerequisite_module = next(
                (m for m in learning_modules
                 if m["name"] == prerequisite),
                None
            )

            if prerequisite_module:
                add_module(prerequisite_module)

        if name not in completed:
            learning_path.append(module)
            added.add(name)

    for module in relevant:
        add_module(module)

    return learning_path
