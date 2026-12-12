import re
def f(array):
    ile_prawidlowych = 0
    for user in array:
        zgodnosc_ze_znakami = re.match("[a-z0-9_]*_[a-z0-9_]*",user) #[a-z0-9_]*_[a-z0-9_]*
        if len(user) > 12 or len(user) < 4:
            zgodnosc_ze_znakami = False
        if zgodnosc_ze_znakami:
            ile_prawidlowych += 1
           # print(user)
    return ile_prawidlowych

if __name__ == "__main__":
    print(f(["uek","water_7_x","anna.may","a_b_c_d_e_f"]))