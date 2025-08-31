import os
import google.generativeai as genai
from dotenv import load_dotenv

# --- 1. LOAD ENVIRONMENT VARIABLES ---
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

# --- 2. CONFIGURE THE API KEY AT THE MODULE LEVEL ---
# We check for the key's existence right away.
if API_KEY:
    genai.configure(api_key=API_KEY)
else:
    # This print statement is for your debugging on the local terminal.
    print("WARNING: GOOGLE_API_KEY not found in .env file or environment variables. The AI Assistant will be disabled.")


# --- 3. DEFINE THE FUNCTION TO CALL GEMINI ---
def get_ai_suggestion(topic: str):
    """
    Gets a witty meme caption suggestion from the Google Gemini API.
    """
    # Check if the API key was successfully configured.
    # If not, return an error message immediately.
    if not API_KEY:
        return "Error: The Gemini API key is not configured on the server."

    # This is the prompt for Gemini
    prompt = f"""You are a witty meme expert for an Indian audience.
    Generate one short, funny, one-line caption in Hinglish for a meme about '{topic}'.
    Do not explain the caption. Just give the caption.
    Caption:"""
    
    try:
        # Initialize the Gemini Pro model
        # Using the Flash model is fast and cost-effective for this use case.
        model = genai.GenerativeModel('gemini-1.5-flash-latest') 
        
        # Send the prompt to the model
        response = model.generate_content(prompt)
        
        # Extract and return the text part of the response, removing any asterisks
        caption = response.text.strip().replace('*', '')
        return caption

    except Exception as e:
        # Catch any other errors during the API call (e.g., network issues, invalid key)
        print(f"An error occurred with the Gemini API: {e}")
        return "Error: The AI service failed. Please check the API key and connection."