class Cancel:
    def __init__(self,hoursbefdep,refundper):
        self.hoursbefdep=hoursbefdep
        self.refundper=refundper*0.10
    def __str__(self):
        return f"Hours before departure is {self.hoursbefdep}|"
    
    def Cancel(self,refundper):
        if refundper!=0:
            print("Ticket is cancelled")
        