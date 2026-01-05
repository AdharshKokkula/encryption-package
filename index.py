# Install: pip install dil-gcm-envelope flask requests
from flask import Flask, request, jsonify
from dil_gcm_envelope import encrypt, decrypt
import json
import os
import requests

app = Flask(__name__)

# Shared secret with Node.js backend
SHARED_SECRET = os.getenv('ENCRYPTION_KEY', 'shared-secret-key-2024')

# ============================================================================
# Example 1: Receive encrypted request from Node.js
# ============================================================================
@app.route('/ai/process', methods=['POST'])
def process_ai_request():
    try:
        data = request.json
        payload = data['payload']
        iv = data['iv']
        tag = data['tag']
        
        print('📥 Received encrypted request from Node.js')
        print(f'  payload: {payload[:60]}...')
        print(f'  iv: {iv}')
        print(f'  tag: {tag}')
        
        # Decrypt request
        decrypted_bytes = decrypt(SHARED_SECRET, payload, iv, tag)
        decrypted_data = json.loads(decrypted_bytes.decode())
        
        print('🔓 Decrypted request:', decrypted_data)
        
        # Process with AI (simulate)
        ai_result = {
            "analysis": f"AI processed: {decrypted_data['text']}",
            "sentiment": "positive",
            "confidence": 0.95,
            "model_used": decrypted_data.get('model', 'default'),
            "processed_at": decrypted_data.get('timestamp')
        }
        
        print('🤖 AI processing complete:', ai_result)
        
        # Encrypt response
        encrypted = encrypt(SHARED_SECRET, ai_result)
        
        print('🔒 Sending encrypted response')
        
        # Return encrypted response
        return jsonify({
            'payload': encrypted['payload'],
            'iv': encrypted['iv'],
            'tag': encrypted['tag']
        })
        
    except Exception as e:
        print(f'❌ Error: {str(e)}')
        return jsonify({'error': str(e)}), 400

# ============================================================================
# Example 2: Send encrypted request to Node.js
# ============================================================================
@app.route('/ai/notify', methods=['POST'])
def notify_nodejs():
    try:
        # Prepare data to send to Node.js
        notification_data = {
            "event": "ai_training_complete",
            "model": "sentiment-v2",
            "accuracy": 0.97,
            "timestamp": "2024-12-08T10:30:00Z"
        }
        
        print('📤 Sending notification to Node.js:', notification_data)
        
        # Encrypt request
        encrypted = encrypt(SHARED_SECRET, notification_data)
        
        # Send to Node.js backend
        response = requests.post('http://localhost:3000/api/callback', json={
            'payload': encrypted['payload'],
            'iv': encrypted['iv'],
            'tag': encrypted['tag']
        })
        
        # Decrypt Node.js response
        response_data = response.json()
        decrypted_bytes = decrypt(
            SHARED_SECRET,
            response_data['payload'],
            response_data['iv'],
            response_data['tag']
        )
        decrypted_response = json.loads(decrypted_bytes.decode())
        
        print('📥 Received response from Node.js:', decrypted_response)
        
        return jsonify({
            'success': True,
            'nodejs_response': decrypted_response
        })
        
    except Exception as e:
        print(f'❌ Error: {str(e)}')
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print('🚀 Python AI service running on port 5000')
    print(f'🔑 Using encryption key: {SHARED_SECRET[:10]}...')
    app.run(host='0.0.0.0', port=5000, debug=True)