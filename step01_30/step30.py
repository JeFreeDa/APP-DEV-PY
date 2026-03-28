# step30.py

def calculate_clr(core_population, total_population):
    if total_population == 0:
        return 0
    return core_population / total_population


total = int(input("전체 인구 입력: "))
core = int(input("20~40대 인구 입력: "))

clr = calculate_clr(core, total)

print("CLR 지수:", round(clr, 3))
print("CLR 비율:", round(clr * 100, 1), "%")