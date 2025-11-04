from cryptography.fernet import Fernet

class SecurityManager:

    @staticmethod
    def generate_key():

        return Fernet.generate_key().decode() 

    @staticmethod
    def encrypt_message(message_text: str, key_str: str) -> bytes:

        try:
            key_bytes = key_str.encode()
            f = Fernet(key_bytes)
            
            encrypted_msg = f.encrypt(message_text.encode())

            return encrypted_msg 
        except Exception as e:
            print(f"Erro durante a criptografia: {e}")
            return b"" 

    @staticmethod
    def decrypt_message(encrypted_msg_bytes: bytes, key_str: str) -> str:

        try:
            key_bytes = key_str.encode()
            f = Fernet(key_bytes)
            
            decrypted_msg = f.decrypt(encrypted_msg_bytes).decode()
            
            return decrypted_msg
        
        except Exception as e:

            print(f"Erro ao decifrar: {e}")
            return "[MENSAGEM NÃO PODE SER DECIFRADA - CHAVE INVÁLIDA]"