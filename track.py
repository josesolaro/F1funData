import json

class Track:
    def __init__(self, file):
        self.file = file

    def load(self):
        gates = []
        with open(self.file) as file:
            content = json.load(file)
            gates = content["track"]["gates"]["gate"]

        track = []
        for gate in gates:
            if(gate["name"].startswith("ai_gate_track_")):
                track.append(gate["position"])
        self.track = track

    def getTrack(self):
        x = []
        z = []
        for val in self.track:
            x.append(val["x"])
            z.append(val["z"])
        return (x,z)

