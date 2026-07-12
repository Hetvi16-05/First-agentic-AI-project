from flask import Flask, render_template, request, jsonify
from agent import run_agent, clear_history

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_input = data.get('message', '')
    
    if not user_input:
        return jsonify({'error': 'No message provided'}), 400

    try:
        response = run_agent(user_input)
        return jsonify({'response': response})
    except Exception as e:
        print(f"Error running agent: {e}")
        return jsonify({'error': 'An error occurred while generating response.'}), 500

@app.route('/clear', methods=['POST'])
def clear():
    clear_history()
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    app.run(debug=True, port=5001)
