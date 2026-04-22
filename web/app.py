from flask import Flask, request, jsonify, send_file
import os
import subprocess
import bcrypt
import json

app = Flask(__name__)

CERT_DIR = '/app/certs'
USER_FILE = '/app/users.json'

os.makedirs(CERT_DIR, exist_ok=True)

def load_users():
    if os.path.exists(USER_FILE):
        with open(USER_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USER_FILE, 'w') as f:
        json.dump(users, f)

def hash_password(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def check_password(password, hashed):
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

@app.route('/add_user', methods=['POST'])
def add_user():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400
    
    users = load_users()
    if username in users:
        return jsonify({'error': 'User exists'}), 400
    
    # Gerar cert com easy-rsa (assumindo instalado)
    try:
        subprocess.run(['easyrsa', 'build-client-full', username, 'nopass'], cwd=CERT_DIR, check=True)
    except subprocess.CalledProcessError:
        return jsonify({'error': 'Cert generation failed'}), 500
    
    users[username] = hash_password(password)
    save_users(users)
    return jsonify({'message': f'User {username} added'}), 201

@app.route('/delete_user', methods=['DELETE'])
def delete_user():
    data = request.json
    username = data.get('username')
    password = data.get('password')  # Verificar senha para segurança
    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400
    
    users = load_users()
    if username not in users or not check_password(password, users[username]):
        return jsonify({'error': 'Invalid credentials'}), 401
    
    # Revogar cert
    try:
        subprocess.run(['easyrsa', 'revoke', username], cwd=CERT_DIR, check=True)
        subprocess.run(['easyrsa', 'gen-crl'], cwd=CERT_DIR, check=True)
    except subprocess.CalledProcessError:
        return jsonify({'error': 'Cert revoke failed'}), 500
    
    del users[username]
    save_users(users)
    return jsonify({'message': f'User {username} deleted'}), 200

@app.route('/download_config/<username>', methods=['GET'])
def download_config(username):
    password = request.args.get('password')
    users = load_users()
    if username not in users or not check_password(password, users[username]):
        return jsonify({'error': 'Invalid credentials'}), 401
    
    config_path = f'/tmp/{username}.ovpn'
    # Gerar .ovpn simples (exemplo; ajuste com certs)
    with open(config_path, 'w') as f:
        f.write(f'client\nremote {os.getenv("PUBLIC_IP", "localhost")} 1194\n...')  # Placeholder
    return send_file(config_path, as_attachment=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)