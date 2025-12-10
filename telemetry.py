import json
class TelemetryData:
    def __init__(self, millis: int, brake: float, speed: float, steering: float, position):
        self.millis = millis
        self.brake = brake
        self.speed = speed
        self.steering = steering
        self.position = position

class Telemetry:
    def __init__(self, file: str):
        self.file = file
       
    def load(self):
        self.telemetryData = []
        with open(self.file, 'r') as file:
            content = json.load(file)
            data = content["data"]
            zipped = zip(data["millis"], data["brake"], data["speed"], data["steering"], data["position"])
            self.telemetryData = [TelemetryData(value[0], value[1], value[2], value[3], value[4]) for value in list(zipped)]

    def getData(self):
        return self.telemetryData

    def getBrakingPoints(self) -> list[TelemetryData]:
        brakingPoints = []
        braking = False
        for data in self.telemetryData:
            if(data.brake == 0):
                braking = False
                continue
            if(braking == False):
                brakingPoints.append(data)
            braking = True
        return brakingPoints