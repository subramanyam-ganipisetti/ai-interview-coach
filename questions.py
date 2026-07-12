question_bank = {

    "Python": [
        "What is Python?",
        "Difference between List and Tuple?",
        "Explain Dictionary.",
        "What are Functions?"
    ],

    "SQL": [
        "What is SQL?",
        "Difference between WHERE and HAVING?",
        "Explain INNER JOIN.",
        "What is GROUP BY?"
    ],

    "Machine Learning": [
        "What is Machine Learning?",
        "Difference between Supervised and Unsupervised Learning?",
        "Explain Overfitting.",
        "What is Linear Regression?"
    ],

    "Pandas": [
        "What is Pandas?",
        "What is DataFrame?",
        "Difference between loc and iloc?",
        "How do you read a CSV file?"
    ],

    "Java": [
        "What is JVM?",
        "Explain OOP concepts.",
        "Difference between JDK and JRE?",
        "What is Inheritance?"
    ],

    "DSA": [
        "What is a Stack?",
        "Difference between Stack and Queue?",
        "Explain Binary Search.",
        "What is Time Complexity?"
    ]
}

def generate_questions(skills):

    import random

    questions = []

    for skill in skills:

        if skill in question_bank:
            questions.extend(question_bank[skill])

    random.shuffle(questions)

    return questions[:5]

    questions = []

    for skill in skills:
        if skill in question_bank:
            questions.extend(question_bank[skill])

    return questions