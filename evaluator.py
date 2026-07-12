# evaluator.py

expected_keywords = {

    "What is Python?": [
        "programming",
        "language",
        "interpreted",
        "high-level",
        "object"
    ],

    "Difference between List and Tuple?": [
        "mutable",
        "immutable",
        "list",
        "tuple"
    ],

    "What is SQL?": [
        "database",
        "query",
        "language",
        "data"
    ],

    "Explain INNER JOIN.": [
        "join",
        "matching",
        "rows",
        "tables"
    ],

    "What is Machine Learning?": [
        "algorithm",
        "data",
        "learn",
        "prediction"
    ],

    "Explain Overfitting.": [
        "training",
        "testing",
        "model",
        "accuracy"
    ],

    "What is Pandas?": [
        "library",
        "dataframe",
        "analysis",
        "python"
    ],

    "What is NumPy?": [
        "array",
        "numerical",
        "python",
        "matrix"
    ],

    "What is OOP?": [
        "object",
        "class",
        "inheritance",
        "polymorphism",
        "encapsulation"
    ],

    "Explain Encapsulation.": [
        "data",
        "class",
        "private",
        "access"
    ],

    "What is Inheritance?": [
        "class",
        "parent",
        "child",
        "reuse"
    ],

    "What is Polymorphism?": [
        "many",
        "methods",
        "override",
        "overload"
    ]
}


def evaluate(question, answer):

    answer = answer.lower()

    keywords = expected_keywords.get(question, [])

    if len(keywords) == 0:
        return 0.0, [], []

    found = []
    missing = []

    for keyword in keywords:

        if keyword.lower() in answer:
            found.append(keyword)
        else:
            missing.append(keyword)

    score = round((len(found) / len(keywords)) * 10, 1)

    return score, found, missing