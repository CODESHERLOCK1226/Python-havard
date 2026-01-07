def main():
    time=input("What time is it? ")
    time=convert(time)
    if time>=7.0 and time<=8.0:
        print("Breakfast Time")
    elif time>=12.0 and time<=13.0:
        print("Lunch Time")
    elif time>=18.0 and time<=19.0:
        print("Dinner Time")
def convert(time):
    if "am" in time:
        hours, minutes=time.split(":")
        minutes, M=minutes.split(" ")
        hours=int(hours)
        minutes=int(minutes)
        return hours+(minutes/60)
    elif "pm" in time:
        hours, minutes=time.split(":")
        minutes, M=minutes.split(" ")
        hours=int(hours)
        minutes=int(minutes)
        return (hours+12)+(minutes/60)
    else:
        hours, minutes = time.split(":")
        hours=int(hours)
        minutes=int(minutes)
        return hours+(minutes/60)

if __name__ == "__main__":
    main()