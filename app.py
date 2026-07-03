import os
from flask import Flask, render_template, request
from google import genai
app = Flask(__name__)
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
@app.route('/', methods=['GET', 'POST'])
def index():
    corrected_text = ""
    original_text = ""
    
    if request.method == 'POST':
       
        original_text = request.form.get('user_text', '')
        
        if original_text.strip():
            try:
            
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=f"Correct the grammar, spelling, and punctuation of this text. Return ONLY the corrected sentence, with no extra conversation or explanations: {original_text}",
                )
                corrected_text = response.text
            except Exception as e:
                corrected_text = f"Error communicating with AI: {str(e)}"
                
    return render_template('index.html', original=original_text, result=corrected_text)

if __name__ == '__main__':
    app.run(debug=True)