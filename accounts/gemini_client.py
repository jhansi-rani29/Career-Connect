from django.conf import settings #for django configuration
from google import genai #importing genai from the google SDK
client = genai.Client(api_key=settings.GEMINI_API_KEY) #we are creating client through the api key , it establish the client configuration

def generate_response(prompt):
    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = prompt
    )
    return response.text