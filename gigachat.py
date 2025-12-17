from langchain_core.messages import HumanMessage, AIMessage
from langchain_gigachat.chat_models import GigaChat



giga = GigaChat(
    credentials="my_key",
    verify_ssl_certs=False,

)

messages = [
    HumanMessage(
        content="Когда уже ИИ захватит этот мир?")
]


response = giga.invoke(messages)

print(response.content)