#using gemini api for demonstrating the usage of langchain for closed source models
#  like OpenAI, Cluade or Gemini. We are just using the Gemini API here, 
# you can use any other closed source model by changing the import and the model 
# initialization. But the OpenAI and Cluade models are not available in the free tier of the API, 
# so we are using Gemini for this demonstration.
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash",temperature=1.0,max_output_tokens=2048)

result = model.invoke("what is the main reason of recession in India?")

print(result.content)
