from typing import List
from langchain_openai import AzureChatOpenAI
from langchain.schema import HumanMessage, SystemMessage, BaseMessage

class CAMELAgent:
    def __init__(self, system_message: SystemMessage, model: AzureChatOpenAI):
        self.system_message = system_message
        self.model = model
        self.init_messages()

    def init_messages(self):
        self.stored_messages = [self.system_message]

    def update_messages(self, message: BaseMessage) -> List[BaseMessage]:
        self.stored_messages.append(message)
        return self.stored_messages

    def step(self, input_message: HumanMessage) -> BaseMessage:
        messages = self.update_messages(input_message)
        output_message = self.model.invoke(messages)
        self.update_messages(output_message)
        return output_message