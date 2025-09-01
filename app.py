import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from exa_py import Exa

app = Flask(__name__)
# Enable CORS for all routes to allow the frontend to connect
CORS(app)

# Load API key from environment variable for security
EXA_API_KEY = os.environ.get('EXA_API_KEY', '28678293-5228-444e-89fe-e8c371ed0bd9')

exa = Exa(EXA_API_KEY)

# --- New endpoint for general, multi-platform search ---
@app.route('/search', methods=['POST'])
def search_social_sphere():
    data = request.json
    query = data.get('query')
    domains = data.get('domains', []) # Get domains from frontend, with a default empty list

    if not query:
        return jsonify({"error": "Query parameter is missing"}), 400
    
    # Use default domains if none are provided
    if not domains:
        domains = ['https://www.instagram.com', 'https://x.com/home', 'https://www.youtube.com']
    
    try:
        # Pass the dynamic list of domains to the Exa search function
        response = exa.search(
            query,
            num_results=10,
            type='keyword',
            include_domains=domains,
        )
        
        results = []
        for result in response.results:
            results.append({
                "title": getattr(result, 'title', 'No Title Available'),
                "url": getattr(result, 'url', '#'),
                "snippet": getattr(result, 'snippet', 'No snippet available.')
            })
        
        return jsonify(results)
    except Exception as e:
        print(f"Error during search: {e}")
        return jsonify({"error": "Failed to perform search"}), 500

if __name__ == '__main__':
    # Use environment variable for API key if available
    if not EXA_API_KEY:
        print("Warning: EXA_API_KEY not found. Please set it in your environment.")
    app.run(debug=True, port=5000)
