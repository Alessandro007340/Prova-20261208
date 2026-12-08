print("Algoritmo para verificar a qual estado um DDD pertence")
print()
SP = ["11","12","13","14","15","16","17","18","19"]
RJ = ["21","22", "24"]
ES = ["27", "28"]
MG = ["31", "32", "33", "34", "35", "37", "38"]
PR = ["41", "42", "43", "44", "45", "46"]
SC = ["47", "48", "49"]
RS = ["51", "53", "54", "55"]
DF = ["61"]
GO = ["62", "64"]
TO = ["63"]
MT = ["65", "66"]
MS = ["67"]
AC = ["68"]
RO = ["69", "95"]
BA = ["71", "73", "74", "75", "77"]
SE = ["79"]
PE = ["81"]
AL = ["82"]
PB = ["83"]
RN = ["84"]
CE = ["88"]
PI = ["89"]
PA = ["91", "93", "94"]
AM = ["92", "97"]
AP = ["96"]
MA = ["98", "99"]

ddd = str(input("Informe o DDD a ser pesquisado: "))
if ddd in RJ:
    print("O estado do seu DDD é Rio de Janeiro")
elif ddd in SP:
    print("O estado do seu DDD é São Paulo")
elif ddd in ES:
    print("O estado do seu DDD é Espírito Santo")
elif ddd in MG:
    print("O estado do seu DDD é Minas Gerais")
elif ddd in PR:
    print("O estado do seu DDD é Paraná")
elif ddd in SC:
    print("O estado do seu DDD é Santa Catarina")
elif ddd in RS:
    print("O estado do seu DDD é Rio Grande do Sul")
elif ddd in DF:
    print("O estado do seu DDD é Distrito Federal")
elif ddd in GO:
    print("O estado do seu DDD é Goiás")
elif ddd in TO:
    print("O estado do seu DDD é Tocantins")
elif ddd in MT:
    print("O estado do seu DDD é Mato Grosso")
elif ddd in MS:
    print("O estado do seu DDD é Mato Grosso do Sul")
elif ddd in AC:
    print("O estado do seu DDD é Acre")
elif ddd in RO:
    print("O estado do seu DDD é Rondônia")
elif ddd in BA:
    print("O estado do seu DDD é Bahia")
elif ddd in SE:
    print("O estado do seu DDD é Sergipe")
elif ddd in PE:
    print("O estado do seu DDD é Pernambuco")
elif ddd in AL:
    print("O estado do seu DDD é Alágoas")
elif ddd in PB:
    print("O estado do seu DDD é Paraíba")
elif ddd in RN:
    print("O estado do seu DDD é Rio Grande do Norte")
elif ddd in CE:
    print("O estado do seu DDD é Ceará")
elif ddd in PI:
    print("O estado do seu DDD é Piauí")
elif ddd in PA:
    print("O estado do seu DDD é Pará")
elif ddd in AM:
    print("O estado do seu DDD é Amazonas")
elif ddd in AP:
    print("O estado do seu DDD é Amapá")
elif ddd in MA:
    print("O estado do seu DDD é Maranhão")
else:
    print("Informe um DDD válido")