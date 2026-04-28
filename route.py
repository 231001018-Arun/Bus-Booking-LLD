class Route:
    def __init__(self,routeid,source,destination,stops,dist,duration):
        self.routeid=routeid
        self.source=source
        self.destination=destination
        self.stops=stops
        self.dist=dist
        self.duration=duration
    def __str__(self):
        return f"Routeid :{self.routeid}| Source: {self.source}|Destination: {self.destination}"