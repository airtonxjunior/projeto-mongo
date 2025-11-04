from pymongo import MongoClient
import sys


CONNECTION_STRING = "mongodb+srv://airtonjunior889_db_user:Antonio123%40@clustermensagem.cbebkqo.mongodb.net/?appName=ClusterMensagem"
DATABASE_NAME = "BD2_Mensagens_Seguras" 


class DBManager:

    def __init__(self):
        self.client = None 
        self.db = None
        try:

            self.client = MongoClient(CONNECTION_STRING, serverSelectionTimeoutMS=5000)
            self.client.admin.command('ping') 
            

            self.db = self.client[DATABASE_NAME]
            print("✅ Conexão com o MongoDB Atlas estabelecida.")
        except Exception as e:
            print(f"❌ Erro ao conectar ao MongoDB. Verifique a string, IP e credenciais: {e}")


    def get_users_collection(self):
        if self.db is not None:
            return self.db["users"]
        return None

    def get_messages_collection(self):
        if self.db is not None:
            return self.db["messages"]
        return None
        
    def close_connection(self):
        if self.client is not None:
            self.client.close()