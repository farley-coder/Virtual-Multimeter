from vpython import*
import serial
import time

arduino = serial.Serial("COM5", 9600, timeout=1)
time.sleep(2)

scene = canvas(
    title="Multimeter",
    height=470,
    width=1000,
    background=color.black
)

ball = sphere(
    pos=vector(0,0,0),
    radius=0.6,
    color=color.red
)

pin = arrow(
    pos=vector(0,0,0.2),
    axis=vector(-5,0,0),
    radius=0.3,
    color=color.red
)

frame1 = box(
    pos=vector(0,0,-0.5),
    size=vector(19,17,-0.8),
    color=color.white
)

frame2 = box(
    pos=vector(0,0,-0.4),
    size=vector(17,15,-0.9),
    color=color.gray(0.8),
    opacity=0.3
)

frame3 = box(
    pos=vector(0,2.7,0.5),
    size=vector(16,9,0.9),
    color=color.cyan,
    opacity=0.25
)

frame4 = box(
    pos=vector(0,-4.5,0.3),
    size=vector(6.1,1.8,0.26),
    color=color.white
)

knob1 = cylinder(
    pos=vector(6.1,-4.5,0.3),
    axis=vector(0,0,1),
    radius=0.8,
    color=color.blue
)

knob2 = cylinder(
    pos=vector(-6.1,-4.5,0.3),
    axis=vector(0,0,1),
    radius=0.8,
    color=color.red
)

screen = box(
    pos=vector(0,-4.5,0.3),
    size=vector(5.8,1.5,0.3),
    color=color.black
)

voltage_text = label(
    pos=vector(0,-4.5,0.5),
    text="Voltage: 0 V",
    height=20,
    color=color.red,
    box=False,
    opacity=0
)

radius = 6.1

for angle in range(0,181,10):

    theta = pi*angle/180

    x = -radius*cos(theta)
    y = radius*sin(theta)

    tick_length = 0.25

    x1 = -(radius-tick_length)*cos(theta)
    y1 = (radius-tick_length)*sin(theta)

    curve(
        pos=[vector(x,y,0.6),vector(x1,y1,0.6)],
        color=color.black,
        radius=0.025
    )

    if angle%20 == 0:
        label(
            pos=vector(-6.5*cos(theta),6.5*sin(theta),0.4),
            text=str(angle//15),
            color=color.black,
            height=15,
            box=False,
            opacity=0
        )

try:
    while True:

        rate(60)

        data = arduino.readline().decode().strip()

        if data:

            try:
                voltage = float(data.split(":")[1])

                angle = max(0, min(180, (voltage / 12) * 180))

                theta = pi * angle / 180

                pin.axis = vector(
                    -radius * cos(theta),
                    radius * sin(theta),
                    0
                )

                voltage_text.text = f"Voltage: {voltage:.2f} V"

                print("Voltage:", voltage)

            except (ValueError, IndexError):
                print("Invalid data:", data)

except KeyboardInterrupt:
    print("Program stopped")

finally:
    arduino.close()