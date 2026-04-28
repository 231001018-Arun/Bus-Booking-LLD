class schedule:
    def __init__(self,scheid,busid,routeid,deptime,arrtime,fare):
        self.scheid=scheid
        self.busid=busid
        self.routeid=routeid
        self.deptime=deptime
        self.arrtime=arrtime
        self.fare=fare
    def __str__(self):
        return f"Schedule ID:{self.scheid}| Bus ID: {self.busid} |RouteID: {self.routeid}| Departure Time:{self.deptime}| Arrival Time:{self.arrtime}|Fare:{self.fare}"
        