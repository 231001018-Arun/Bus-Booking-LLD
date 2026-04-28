class Passenger:
    def __init__(self,pid,name,phone,email,proof):
        self.pid=pid
        self.name=name
        self.phone=phone
        self.email=email
        self.proof=proof
    def __str__(self):
        return f"name:{self.name}|phone: {self.phone}|email: {self.email}"
    