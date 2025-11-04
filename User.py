
class User:

    def __init__(self, nickname, password):

        self.nickname = nickname
        self.password = password

    def get_nickname(self):
        return self.nickname

    def get_password(self):
        return self.password


    def to_mongo_dict(self):
        return {
            "nickname": self.nickname,
            "password": self.password 
        }