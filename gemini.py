from google import genai

client = genai.Client(
    api_key = "AIzaSyAvsUzgX3lCalJITJ5P32I6Wyx2OeZ9t98"
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain how AI works in a few words",
)

print(response.text)