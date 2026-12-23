def create_evidence(question, knowledge, data):
    evidence = []

    question = question.lower()

    for line in knowledge.split("\n"):
        if any(word in line.lower() for word in question.split()):
            evidence.append(line)

    for row in data:
        crop = row["crop"].lower()

        if crop in question:
            evidence.append(str(row))

    return evidence