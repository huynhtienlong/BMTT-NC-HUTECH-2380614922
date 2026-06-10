from flask import Flask, render_template, request, jsonify
from cipher.caesar import CaesarCipher
from cipher.transposition import TranspositionCipher
from cipher.playfair import PlayFairCipher   # dòng này là đủ
from cipher.railfence import RailFenceCipher
from cipher.vigenere import VigenereCipher

app = Flask(__name__)

# Khởi tạo các cipher object
caesar_cipher = CaesarCipher()
transposition_cipher = TranspositionCipher()
playfair_cipher = PlayFairCipher()
railfence_cipher = RailFenceCipher()
vigenere_cipher = VigenereCipher()

# ================= TRANG CHỦ =================
@app.route("/")
def home():
    return render_template('index.html')

# ================= CAESAR =================
@app.route("/caesar")
def caesar():
    return render_template('caesar.html')

@app.route("/encrypt", methods=['POST'])
def caesar_encrypt():
    text = request.form['inputPlainText']
    key = int(request.form['inputKeyPlain'])
    encrypted = caesar_cipher.encrypt_text(text, key)
    return f"text: {text}<br/>key: {key}<br/>encrypted: {encrypted}"

@app.route("/decrypt", methods=['POST'])
def caesar_decrypt():
    text = request.form['inputCipherText']
    key = int(request.form['inputKeyCipher'])
    decrypted = caesar_cipher.decrypt_text(text, key)
    return f"text: {text}<br/>key: {key}<br/>decrypted: {decrypted}"

# ================= API CAESAR CHO CLIENT QT =================
@app.route('/api/caesar/encrypt', methods=['POST'])
def api_caesar_encrypt():
    data = request.get_json()
    plain_text = data.get('plain_text', '')
    key = data.get('key', 0)
    encrypted = caesar_cipher.encrypt_text(plain_text, int(key))
    return jsonify({'encrypted_message': encrypted})

@app.route('/api/caesar/decrypt', methods=['POST'])
def api_caesar_decrypt():
    data = request.get_json()
    cipher_text = data.get('cipher_text', '')
    key = data.get('key', 0)
    decrypted = caesar_cipher.decrypt_text(cipher_text, int(key))
    return jsonify({'decrypted_message': decrypted})

# ================= CÁC TRANG CLIENT-SIDE =================
@app.route("/rsa")
def rsa():
    return render_template('rsa.html')

@app.route("/aes")
def aes():
    return render_template('aes.html')

@app.route("/des")
def des():
    return render_template('des.html')

@app.route("/vigenere")
def vigenere_page():
    return render_template('vigenere.html')

@app.route("/blowfish")
def blowfish():
    return render_template('blowfish.html')

# ================= API TRANSPOSITION =================
@app.route('/api/transposition/encrypt', methods=['POST'])
def transposition_encrypt():
    data = request.get_json()
    encrypted = transposition_cipher.encrypt(data['plain_text'], int(data['key']))
    return jsonify({'encrypted_text': encrypted})

@app.route('/api/transposition/decrypt', methods=['POST'])
def transposition_decrypt():
    data = request.get_json()
    decrypted = transposition_cipher.decrypt(data['cipher_text'], int(data['key']))
    return jsonify({'decrypted_text': decrypted})

# ================= API PLAYFAIR =================
@app.route('/api/playfair/creatematrix', methods=['POST'])
def playfair_matrix():
    data = request.json
    matrix = playfair_cipher.create_playfair_matrix(data['key'])
    return jsonify({'playfair_matrix': matrix})

@app.route('/api/playfair/encrypt', methods=['POST'])
def playfair_encrypt():
    data = request.json
    matrix = playfair_cipher.create_playfair_matrix(data['key'])
    encrypted = playfair_cipher.playfair_encrypt(data['plain_text'], matrix)
    return jsonify({'encrypted_text': encrypted})

@app.route('/api/playfair/decrypt', methods=['POST'])
def playfair_decrypt():
    data = request.json
    matrix = playfair_cipher.create_playfair_matrix(data['key'])
    decrypted = playfair_cipher.playfair_decrypt(data['cipher_text'], matrix)
    return jsonify({'decrypted_text': decrypted})

# ================= API RAILFENCE =================
@app.route('/api/railfence/encrypt', methods=['POST'])
def railfence_encrypt():
    data = request.json
    encrypted = railfence_cipher.rail_fence_encrypt(data['plain_text'], int(data['key']))
    return jsonify({'encrypted_text': encrypted})

@app.route('/api/railfence/decrypt', methods=['POST'])
def railfence_decrypt():
    data = request.json
    decrypted = railfence_cipher.rail_fence_decrypt(data['cipher_text'], int(data['key']))
    return jsonify({'decrypted_text': decrypted})

# ================= API VIGENERE =================
@app.route('/api/vigenere/encrypt', methods=['POST'])
def vigenere_encrypt():
    data = request.json
    encrypted = vigenere_cipher.vigenere_encrypt(data['plain_text'], data['key'])
    return jsonify({'encrypted_text': encrypted})

@app.route('/api/vigenere/decrypt', methods=['POST'])
def vigenere_decrypt():
    data = request.json
    decrypted = vigenere_cipher.vigenere_decrypt(data['cipher_text'], data['key'])
    return jsonify({'decrypted_text': decrypted})

# ================= MAIN =================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)