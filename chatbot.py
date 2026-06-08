import google.generativeai as genai

genai.configure(api_key="GEMINI_API_KEY")

model = genai.GenerativeModel("gemini-2.5-flash")

print("Chatbot started! Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["quit", "exit", "bye"]:
        print("Chatbot: Goodbye!")
        break

    try:
        response = model.generate_content(user_input)
        print("Chatbot:", response.text)

    except Exception as e:
        print("Error:", e)