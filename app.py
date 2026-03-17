from flask import Flask, render_template, request, jsonify
import language_tool_python
from deep_translator import GoogleTranslator

app = Flask(__name__)

# Grammar tool
try:
    tool = language_tool_python.LanguageTool('en-US')
except:
    tool = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_text = data.get('message')
    language = data.get('language', 'en')

    response = {}

    # Translate to English for grammar checking if needed
    if language != 'en':
        translated_text = GoogleTranslator(source='auto', target='en').translate(user_text)
    else:
        translated_text = user_text

    # Grammar Check
    mistakes = []
    corrected_text = translated_text

    if tool:
        matches = tool.check(translated_text)
        for match in matches:
            mistakes.append({
                'message': match.message,
                'incorrect': translated_text[match.offset:match.offset + match.errorLength],
                'suggestions': match.replacements
            })
        corrected_text = language_tool_python.utils.correct(translated_text, matches)

    # Translate back to selected language
    if language != 'en':
        final_response = GoogleTranslator(source='en', target=language).translate(corrected_text)
    else:
        final_response = corrected_text

    response['original'] = user_text
    response['corrected'] = final_response
    response['mistakes'] = mistakes

    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True)

