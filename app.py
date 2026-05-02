from flask import Flask, request, jsonify, render_template
import flask_cors
import jarvis
import os
import google.generativeai as genai

app = Flask(__name__)
flask_cors.CORS(app)

# Initialize Gemini AI (if API key is set)
# To use the advanced AI features, the user needs to set GEMINI_API_KEY environment variable.
gemini_available = False
api_key = os.environ.get("GEMINI_API_KEY")
if api_key:
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-pro')
        gemini_available = True
        print("Gemini AI loaded successfully.")
    except Exception as e:
        print(f"Error loading Gemini AI: {e}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/command', methods=['POST'])
def handle_command():
    data = request.json
    query = data.get('query', '').lower()
    
    if not query:
        return jsonify({"response": "I didn't catch that."})

    print(f"Received query: {query}")
    
    # Try the legacy jarvis matching commands
    response, action_taken = jarvis.process_command(query)
    
    if action_taken:
        # If the jarvis backend matched a hardcoded action (like open youtube or wikipedia)
        return jsonify({"response": response})
    
    # If no hardcoded action matched, we fallback to our AI brain
    if gemini_available:
        try:
            prompt = f"You are Jarvis, a helpful AI Voice Assistant. Respond concisely to the following user query: '{query}'"
            ai_response = model.generate_content(prompt)
            return jsonify({"response": ai_response.text})
        except Exception as e:
            print(f"Gemini API error: {e}")
            return jsonify({"response": "I'm having trouble connecting to my AI brain at the moment."})
    else:
        return jsonify({
            "response": "I don't have a specific response for that command, and my advanced AI features are not activated. Please set the GEMINI API KEY to unlock full capabilities."
        })

if __name__ == '__main__':
    # Running web server
    app.run(debug=True, port=5000)
