class Booking:
    def __init__(self,pid,pnr,sid,seats,fare,status,boardpass):
        self.pid=pid
        self.pnr=pnr
        self.sid=sid
        self.seats=seats
        self.fare=fare
        self.status=False
        self.boardpass=boardpass
    def __str__(self):
        return f"Fare is :{self.fare}| Status of Booking is :{self.status}| happy journey!!"
    