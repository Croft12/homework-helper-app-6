
def get_answer(question):
    # Placeholder logic for demo purposes
    # In real application, you could call an LLM API or a trained RNN model
    if "photosynthesis" in question.lower():
        return "Photosynthesis is the process by which green plants use sunlight to synthesize food from carbon dioxide and water."
    elif "pythagorean theorem" in question.lower():
        return "The Pythagorean Theorem states that a² + b² = c² in a right-angled triangle."
    else:
        return "Sorry, I don't have an answer for that yet. Try rephrasing or asking something else."
