from ollama import chat

def get_completion_from_messages(messages, tools = None, model = "llama3.2:3b", temperature = 0):

    response = chat(model = model, messages = messages, tools = tools, options = {"temperature": temperature})

    return response