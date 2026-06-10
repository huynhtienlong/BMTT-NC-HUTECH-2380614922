class CaesarCipher:
    def encrypt_text(self, text, shift):
        result = ""
        for ch in text:
            if ch.isalpha():
                base = ord('A') if ch.isupper() else ord('a')
                result += chr((ord(ch) - base + shift) % 26 + base)
            else:
                result += ch
        return result

    def decrypt_text(self, text, shift):
        return self.encrypt_text(text, -shift)
