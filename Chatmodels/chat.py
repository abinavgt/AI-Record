from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
model = init_chat_model("groq:openai/gpt-oss-120b") # model_provider, temperature and max_tokens = n can also given

# temperature controls the creativity and randomness of the model response (0 to 0.3 - focused, predictable), (0.4 to 0.7 - balanced creativity and accuracy)
# maz tokens defines the number of output tokens the model can generate in a response
# top_p - controls token based on cumulative prbability

response = model.invoke("What is cricket?")
print(response.content) # content specifies the output 


# Frequency penalty - reduces the likelihood of repeation of token that already exist in the sequence+