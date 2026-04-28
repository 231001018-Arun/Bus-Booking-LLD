class Bus:
    def __init__(self,busid,busno,type,totseat,mapseat):
        self.busid=busid
        self.busno=busno
        self.type=type
        self.totseat=totseat
        self.mapseat=mapseat
    def __str__(self):
        return f"Busid:{self.busid}| Bus Number: {self.busno} |Type of the bus: {self.type}| Total no of seats:{self.totseat}"
        