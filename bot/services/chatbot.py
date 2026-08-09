from .llm import get_completion_from_messages
from .prompts import SYSTEM_PROMPT
from .tools import TOOLS, buscar_platos

import json


def responder(mensaje_usuario):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": mensaje_usuario
        }
    ]

    response = get_completion_from_messages(
        messages,
        tools=TOOLS
    )

    assistant_message = response.message

    if assistant_message.tool_calls:

        tool_call = assistant_message.tool_calls[0]

        argumentos = tool_call.function.arguments

        if isinstance(argumentos, str):
            argumentos = json.loads(argumentos)
            
            
        if not any(v is not None for v in argumentos.values()):
            return ("Antes de recomendarte un plato, " "¿tienes alguna restricción alimentaria, " "un presupuesto máximo o prefieres un plato ligero o contundente?")

        resultado = buscar_platos(**argumentos)

        messages.append(assistant_message)

        messages.append(
            {
                "role": "tool",
                "content": json.dumps(
                    resultado,
                    ensure_ascii=False
                )
            }
        )

        response = get_completion_from_messages(messages)

        return response.message.content

    return assistant_message.content