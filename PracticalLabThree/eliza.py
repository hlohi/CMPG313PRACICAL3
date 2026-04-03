def eliza_chat(user_input):
    user_input = user_input.lower()

    if "mother" in user_input:
        return "Tell me more about your mother."
    elif "stress" in user_input:
        return "Why do you feel stressed?"
    elif "tired" in user_input:
        return "How long have you been tired?"
    else:
        return "Tell me more."