from flask import Flask, render_template, request, jsonify
from openai import OpenAI
import re

app = Flask(__name__)

client = OpenAI(
    api_key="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",
    base_url="https://api.groq.com/openai/v1"
)

chat_history = [
    {
        "role": "system", 
        "content": "You are 'RX-Buddy', Rayan's best friend. Speak only in English slang (bro, no cap, fr). If you share a link, just send the URL directly in the text. Keep it short and chill."
    }
]

def linkify(text):
    # Regex bach n-welliw ay URL l-Link clickable
    url_pattern = r'(https?://[^\s]+)'
    return re.sub(url_pattern, r'<a href="\1" target="_blank" style="color: #fff; text-decoration: underline;">\1</a>', text)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    user_input = request.json.get('message')
    chat_history.append({"role": "user", "content": user_input})
    try:
        chat_completion = client.chat.completions.create(
            messages=chat_history, 
            model="llama-3.1-8b-instant", 
            temperature=0.9
        )
        answer = chat_completion.choices[0].message.content
        chat_history.append({"role": "assistant", "content": answer})
        
        # Linkify the response before sending to frontend
        return jsonify({'status': 'success', 'response': linkify(answer)})
    except Exception:
        return jsonify({'status': 'error', 'message': "System glitch... fr."})

# F blasst app.run(debug=True)
# Kteb gha had l-jouj stoura:
if __name__ == '__main__':
    app.run()