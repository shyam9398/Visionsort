import google.generativeai as genai
from app.config.settings import settings


class GeminiService:

    def __init__(self):
        genai.configure(api_key=settings.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    def explain(self, waste_type):

        try:
            prompt = f"""
            Explain this waste in simple words.

            Waste Type: {waste_type}

            Give:
            1. Description
            2. Whether recyclable
            3. Disposal method

            Keep the answer under 100 words.
            """

            response = self.model.generate_content(prompt)

            if response.text:
                return response.text

            return "No explanation available."

        except Exception as e:
            print("Gemini Error:", e)
            return "AI explanation unavailable."


gemini_service = GeminiService()