import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT']}/openai/v1",
    api_key=os.environ["AZURE_OPENAI_API_KEY"]
)
previous_response_id = None
while True:
    user_input = input("You:")

    if user_input.lower() == "exit":
        print("GoodBye!")
        break
    request = {
        "model":os.environ["DEPLOYMENT_NAME"],
        "input":user_input,
        "max_output_tokens":1500
    }
    if previous_response_id:
        request["previous_response_id"] = previous_response_id

    response = client.responses.create(**request)

    print("AI:", response.output_text)

    previous_response_id = response.id