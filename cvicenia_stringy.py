# ============================================================================
# CVIČENIA NA PRECVIČENIE STRINGOV V PYTHONE
# ============================================================================

# ============================================================================
# PRÍKLAD 1: Základné operácie so stringmi
# ============================================================================
"""
Vytvorte string s vašim menom a priezviskom.
Vypíšte ho veľkými písmenami, malými písmenami a s prvým veľkým písmenom.
"""

# Vaše riešenie:
meno=str("jakub")
print (meno.upper())
print (meno.lower())
print (meno.capitalize())




# ============================================================================
# PRÍKLAD 2: Zisťovanie dĺžky a počítanie znakov
# ============================================================================
"""
Máte vetu: "Python je skvelý programovací jazyk"
Zistite dĺžku vety a koľkokrát sa v nej vyskytuje písmeno 'a'.
Výsledky vypíšte vo formáte: "Dĺžka: X, Počet 'a': Y"
"""

# Vaše riešenie:
veta = "Python je skvelý programovací jazyk"
print("Dĺžka:",(len(veta)),"Počet a:",(veta.count("a")))




# ============================================================================
# PRÍKLAD 3: Hľadanie a nahrádzanie
# ============================================================================
"""
Máte string: "Učím sa Java. Java je záživná."
Nahraďte všetky výskyty "Java" slovom "Python".
Vypíšte pôvodný aj nový text.
"""

# Vaše riešenie:
text = "Učím sa Java. Java je záživná."
text2 = text.replace("Java","Python")
text2= text2.replace("záživná","záživný")
print (text)
print(text2)




# ============================================================================
# PRÍKLAD 4: Rozdeľovanie stringov
# ============================================================================
"""
Máte email: "jan.novak@example.com"
Rozdeľte ho na používateľské meno a doménu pomocou split().
Vypíšte vo formáte: "Používateľ: XXX, Doména: YYY"
"""

# Vaše riešenie:
email = "jan.novak@example.com"
slova=email.split("@")
meno=slova[0]
domena=slova[1]
print("meno je:",(meno),"domena je:",(domena))




# ============================================================================
# PRÍKLAD 5: Práca s medzerami
# ============================================================================
"""
Máte string: "   Python   "
Odstráňte medzery na začiatku, na konci a na oboch stranách.
Vypíšte všetky tri varianty (každú v apostrofoch aby boli vidieť medzery).
"""

# Vaše riešenie:
text = "   Python   "
lava_medzera= text.lstrip()
prava_medzera=text.rstrip()
print("Medzery zľava:", f"|{prava_medzera}|")
print("Medzery zprava:", f"|{lava_medzera}|")
bez_medzier = text.replace(" ", "")
print("Bez medzier:", f"|{bez_medzier}|")




# ============================================================================
# PRÍKLAD 6: Overovanie obsahu stringu
# ============================================================================
"""
Napíšte program, ktorý overí, či string obsahuje iba číslice.
Otestujte na týchto stringoch: "12345", "123abc", "3.14"
Pre každý vypíšte, či je číselný alebo nie.
"""

# Vaše riešenie:
test1 = "12345"
test2 = "123abc"
test3 = "3.14"
print("je číselný?:",test1.isdigit())
print("je číselný?:",test2.isdigit())
print("je číselný?:",test3.isdigit())




# ============================================================================
# PRÍKLAD 7: Spájanie stringov
# ============================================================================
"""
Máte zoznam slov: ["Python", "je", "super"]
Spojte ich do jednej vety pomocou join() (oddelené medzerami).
Bonus: Spojte ich aj pomocou pomlčky "-".
"""

# Vaše riešenie:
slova = ["Python", "je", "super"]
veta=" ".join(slova)
print (veta)
veta2="-".join(slova)
print(veta2)




# ============================================================================
# PRÍKLAD 8: Hľadanie pozície podreťazca
# ============================================================================
"""
V stringu "Programovanie v Pythone je zábavné"
Nájdite pozíciu slova "Python" pomocou find() a index().
Vypíšte obe pozície.
Bonus: Skúste nájsť slovo "Java" pomocou find() - čo sa stane?
"""

# Vaše riešenie:
text = "Programovanie v Pythone je zábavné"
slovo=text.find("Python")
print("pozicia:",slovo)
index=text.index("Python")
print("index:",index)
java=text.find("java")
print(java)




# ============================================================================
# PRÍKLAD 9: Kontrola začiatku a konca stringu
# ============================================================================
"""
Máte názov súboru: "dokument.pdf"
Skontrolujte, či sa končí príponou .pdf.
Skontrolujte, či sa začína slovom "dokument".
Vypíšte výsledky oboch kontrol.
"""

# Vaše riešenie:
nazov = "dokument.pdf"
rozdelenie=nazov.split(".")
if rozdelenie [0]=="dokument":
    print ("zacina sa slovom dokument")
    if rozdelenie [1]=="pdf":
        print("konci sa priponou pdf")
else:
    print("je to zle")




# ============================================================================
# PRÍKLAD 10: Formátovanie stringov
# ============================================================================
"""
Vytvorte vizitku s týmito údajmi:
Meno: "Anna Kováčová", Vek: 25, Mesto: "Bratislava"

Použijte f-stringy na vytvorenie pekne formátovaného výstupu.
Vizitka by mala vyzerať takto:

========================================
Meno: Anna Kováčová
Vek: 25 rokov
Mesto: Bratislava
========================================
"""

# Vaše riešenie:
meno = "Anna Kováčová"
vek = 25
mesto = "Bratislava"
vizitka=f"""
=============================
meno:{meno}
vek:{vek}
mesto:{mesto}
=============================
"""
print (vizitka)




# ============================================================================
# KONIEC CVIČENÍ
# ============================================================================
print("\n" + "="*50)
print("Všetky cvičenia dokončené!")
print("="*50)
