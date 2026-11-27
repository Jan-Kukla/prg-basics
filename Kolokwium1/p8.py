def f(speed1,speed2):
    drugi_radar_na_pierwsza_skale = speed2 * 3600 / 1000
    if speed1 == drugi_radar_na_pierwsza_skale:
        return True
    else:
        return False

#if __name__ == "__main__":
#    print(f(36,10))
#    print(f(20,20))