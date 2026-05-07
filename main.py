jmeno = str(input("Jak se jmenujete? "))
vyska = float(input("Zadejte svou výšku v centimetrech: "))
vaha = float(input("Zadejte svou hmotnost v kilogramech: "))
bmi = vaha / ((vyska / 100) ** 2)

kategorie = ""
zprava = ""

if bmi <= 18.5:
    kategorie = "Podvýživa"
    zprava = "Podle BMI indexu jste podvyživený/á, měl/a byste se občas trochu najíst!"
elif bmi <= 24.9:
    kategorie = "Zdravá váha"
    zprava = "Gratuluji, podle BMI indexu máte ideální váhu."
elif bmi <= 29.9:
    kategorie = "Mírná nadváha"
    zprava = "Podle BMI indexu máte mírnou nadváhu, žádná hrůza, ale chtělo by to více cvičit!"
elif bmi <= 39.9:
    kategorie = "Obezita"
    zprava = "Podle BMI indexu trpíte obezitou, je čas začít cvičit a ubrat kalorie."
else:
    kategorie = "Těžká obezita"
    zprava = "Dle BMI indexu trpíte těžkou obezitou. Je potřeba začít cvičit a ubrat kalorie. S obezitou je spojené množství civilizačních chorob a zkrácená délka života."

print(f"Drahý/á: {jmeno}\nVáš BMI index je: {round(bmi, 1)}\nTo vás zařazuje do kategorie: {kategorie}\n--------------------------------\n{zprava}")