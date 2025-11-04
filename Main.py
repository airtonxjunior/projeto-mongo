import datetime
import os
import sys
from User import User
from DBManager import DBManager
from Security import SecurityManager


db_manager = DBManager()

if db_manager.db is not None: 
    messages_col = db_manager.get_messages_collection()
    users_col = db_manager.get_users_collection()
else:
    sys.exit(1)



def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def find_user_by_nickname(nickname):
    if users_col is None: return None

    user_data = users_col.find_one({"nickname": nickname})
    if user_data:
        return User(user_data['nickname'], user_data['password'])
    return None



def register_user():
    clear_screen()
    print("--- 👤 NOVO CADASTRO ---")
    
    nickname = input("Nickname (login): ").strip()
    password = input("Senha: ").strip()

    if users_col.find_one({"nickname": nickname}):
        print("\n❌ Este nickname já está em uso.")
        input("\nPressione ENTER para continuar...")
        return

    new_user = User(nickname, password)
    users_col.insert_one(new_user.to_mongo_dict())
    print("\n✅ Usuário cadastrado com sucesso!")
    input("\nPressione ENTER para continuar...")

def send_message():
    clear_screen()
    print("--- 📧 ENVIAR MENSAGEM ---")
    

    sender_nickname = input("Seu Nickname (Remetente): ").strip()
    sender_user = find_user_by_nickname(sender_nickname)
    if not sender_user:
        print("\n❌ Remetente não encontrado.")
        input("\nPressione ENTER para continuar...")
        return
    

    receiver_nickname = input("Nickname do Destinatário: ").strip()
    receiver_user = find_user_by_nickname(receiver_nickname)
    if not receiver_user:
        print("\n❌ Destinatário não encontrado.")
        input("\nPressione ENTER para continuar...")
        return


    message_content = input("Digite sua mensagem: ").strip()
    

    message_key = SecurityManager.generate_key() 
    

    encrypted_bytes = SecurityManager.encrypt_message(message_content, message_key)
    

    message_data = {
        "from": sender_user.get_nickname(),
        "to": receiver_user.get_nickname(),
        "msg_encrypted": encrypted_bytes.decode(), 
        "key": message_key,                          
        "timestamp": datetime.datetime.now()
    }
    
    messages_col.insert_one(message_data)
    print("\n📩 Mensagem enviada e criptografada com sucesso!")
    input("\nPressione ENTER para continuar...")


def check_inbox():
    clear_screen()
    print("--- 📩 CAIXA DE ENTRADA SEGURA ---")
    

    user_nickname = input("Seu Nickname: ").strip()
    user_password = input("Sua Senha: ").strip() 
 
    
    user = find_user_by_nickname(user_nickname)
    
    if not user:
        print("\n❌ Usuário não encontrado.")
        input("\nPressione ENTER para continuar...")
        return
    

    if user_password != user.get_password(): 
        print("\n❌ Senha incorreta. Acesso negado.")
        input("\nPressione ENTER para continuar...")
        return
    

    inbox = messages_col.find({"to": user_nickname}).sort("timestamp", -1)
    
    messages_found = list(inbox)
    if not messages_found:
        print(f"\nCaixa de entrada de @{user_nickname} está vazia.")
        input("\nPressione ENTER para continuar...")
        return

    print(f"\n--- Mensagens para @{user_nickname} ({len(messages_found)} no total) ---")
    
    for i, msg_record in enumerate(messages_found):
        
        try:

            decrypted_text = SecurityManager.decrypt_message(
                msg_record["msg_encrypted"].encode(), 
                msg_record["key"]                    
            )
            
            print(f"\n[{i+1}] De: @{msg_record['from']} | Data: {msg_record['timestamp'].strftime('%d/%m/%Y %H:%M')}")
            print(f"    Conteúdo Decifrado: **{decrypted_text}**")
            
        except Exception:
            print(f"\n[{i+1}] De: @{msg_record['from']} | Data: {msg_record['timestamp'].strftime('%d/%m/%Y %H:%M')}")
            print("    ⚠️ ERRO AO DECIFRAR: Mensagem corrompida ou chave inválida.")
        
    print("\n--- Fim da Caixa de Entrada ---")
    input("\nPressione ENTER para continuar...")


def main_menu():
   
    while True:
        clear_screen()
        print("=========================================")
        print(" Sistema de Mensagens Seguras ")
        print("=========================================")
        print("1. 👤 Cadastrar Novo Usuário")
        print("2. 📧 Enviar Mensagem Criptografada")
        print("3. 📩 Checar Caixa de Entrada")
        print("0. 🚪 Sair")
        print("=========================================")

        choice = input("Escolha uma opção: ").strip()

        if choice == '1':
            register_user()
        elif choice == '2':
            send_message()
        elif choice == '3':
            check_inbox()
        elif choice == '0':
            print("\nFechando a conexão com o banco e saindo...")
            db_manager.close_connection()
            break
        else:
            print("\nOpção inválida. Tente novamente.")
            input("\nPressione ENTER para continuar...")

if __name__ == "__main__":
    main_menu()