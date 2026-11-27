def f(time1,time2):
    czas1 = 0
    czas2 = 0
    znak_czasu_1 = time1.find(":")
    znak_czasu_2 = time2.find(":")

    if time1[-2:] == "pm":
        czas1 = int(time1[0:znak_czasu_1]) + 12 + int(time1[znak_czasu_1+1:znak_czasu_1+3]) / 100
    elif time1[-2:] == "am":
        czas1 = int(time1[0:znak_czasu_1]) + int(time1[znak_czasu_1+1:znak_czasu_1+3]) / 100
    else:
        czas1 = int(time1[0:2]) + int(time1[3:5]) / 100

    if time2[-2:] == "pm":
        czas2 = int(time2[0:znak_czasu_2]) + 12 + int(time2[znak_czasu_2+1:znak_czasu_2+3]) / 100
    elif time2[-2:] == "am":
        czas2 = int(time2[0:znak_czasu_2]) + int(time2[znak_czasu_2+1:znak_czasu_2+3]) / 100
    else:
        czas2 = int(time2[0:2]) + int(time2[3:5]) / 100

    if czas1 <= czas2:
        return time1
    else:
        return time2

#if __name__ == "__main__":
#    print(f("13:06","13:12"))
#    print(f("1:38pm","13:31"))
#    print(f("08:08","8:01am"))
#    print(f("6:00pm","18:00"))
    

