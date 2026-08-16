import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT']}/openai/v1",
    api_key=os.environ["AZURE_OPENAI_API_KEY"]
)
while True:
    user_input = input("You:")

    if user_input.lower() == "exit":
        print("GoodBye!")
        break
    response = client.responses.create(
        model=os.environ["DEPLOYMENT_NAME"],
        input=user_input,
        reasoning={"effort": "low"},
        max_output_tokens=1500
    )

    print("AI:", response.output_text)