

def clock_angle():
    hour = int(input("Enter hour:"))
    minute = int(input("Enter minute:"))
    hour_angle = (hour * 30) + (minute * 0.5)
    print(hour_angle)
    minutes_angle = (minute * 6)
    print(minutes_angle)
    angle = abs(hour_angle - minutes_angle)
    print(angle)

clock_angle()