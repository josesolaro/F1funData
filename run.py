from telemetry import TelemetryData, Telemetry
from track import Track
import matplotlib.pyplot as plt
import math

def main():
    print("main")
    file = "./abu_dhabi.json"
    rival_file = "./rival_abu_dhabi.json"
    track_file = "./track.json"

    my_telemetry = Telemetry(file)
    my_telemetry.load()
    my_telemetry_data = my_telemetry.getData()

    rival_telemetry = Telemetry(rival_file)
    rival_telemetry.load()
    rival_telemetry_data = rival_telemetry.getData()
    
    track = Track(track_file)
    track.load()
    (x_track, z_track) = track.getTrack()

    x_rival_position = [val.position["x"] for val in rival_telemetry_data]
    z_rival_position = [val.position["z"] for val in rival_telemetry_data]

    x_my_position = [val.position["x"] for val in my_telemetry_data]
    z_my_position = [val.position["z"] for val in my_telemetry_data]

    fig, ax = plt.subplots()

    ax.plot(x_rival_position, z_rival_position,  color="red",  label="other")
    ax.plot(x_my_position, z_my_position,  color="green", label="me")
    ax.plot(x_track, z_track)
    ax.legend()

    #ax.invert_xaxis()
    ax.invert_yaxis()
    plt.show()


main()