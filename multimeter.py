from vpython import*


ball = sphere(
    pos = vector(0,0,0),
    radius = 0.6,
    color = color.red
)

pin = arrow(
    pos = vector(0,0,0.2),
    axis = vector(-5,0,0),
    radius = 0.3,
    color = color.red
)

frame1 = box(
    pos = vector(0,0,-0.5),
    size = vector(19,17,-0.8),
    color = color.white
)

frame2 = box(
    pos = vector(0,0,-0.4),
    size = vector(17,15,-0.9),
    color = color.gray(0.8),
    opacity = 30
)

frame3 = box(
    pos=vector(0,2.7,0.5),
    size=vector(16, 9, 0.9),
    color=color.cyan,
    opacity=0.25
)

voltage_text = label(
    pos=vector(0, -4.5, 0.3),
    text="Voltage: 0 V",
    height=20,
    color=color.blue,
    box=False,
    opacity=0
)




radius = 6.1

for angle in range(0,181,10):

    theta = pi*angle/180

    x = -radius*cos(theta)
    y = radius*sin(theta)

    tick_length = 0.25

    x1 = -(radius - tick_length)*cos(theta)
    y1 = (radius - tick_length)*sin(theta)


    curve(
        pos = [vector(x,y,0.6),vector(x1,y1,0.6)],
        color = color.black,
        radius = 0.025
    )

    if angle%30 == 0:
        label(
            pos = vector(-6.1*cos(theta),6.1*sin(theta),0.4),
            text = str(angle//3),
            color = color.black,
            radius = 0.25,
            height=15,
            box = False,
            opacity=0
        )

    



while True:
    for voltage in range(0,61):
        rate(10)

        angle = voltage*3

        theta = pi*angle/180

        pin.axis = vector(
            -radius*cos(theta),
            radius*sin(theta),
            0
        )

        voltage_text.text = "Voltage " + str(voltage) + "V"

    for voltage in range(61,-1,-1):
        rate(10)

        angle = voltage*3

        theta = pi*angle/180

        pin.axis = vector(
            -radius*cos(theta),
            radius*sin(theta),
            0
        )

        voltage_text.text = "Voltage " + str(voltage) + "V"
