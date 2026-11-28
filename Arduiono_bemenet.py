# -*- coding: utf-8 -*-
"""
Created on Thu Aug 27 07:39:21 2026

@author: nemet
"""

import pandas as pd
import tkinter as tk
from tkinter import ttk
import numpy as np
import ast

#Elrendezés
ABLAK_SZELESSEG = 1000
ABLAK_MAGASSAG = 500
GOMB_SZELESSEG = 100
GOMB_MAGASSAG = 30
OLDAL_TAV = 20
SZIN_NEGYZET_HOSSZ = 175

GOMB_X = (2*ABLAK_SZELESSEG)/3 + OLDAL_TAV
GOMB_Y = ABLAK_MAGASSAG - GOMB_MAGASSAG - 0.5*OLDAL_TAV

#Adatok beolvasása
data = pd.read_excel("Fonasok.xlsx", sheet_name="Rendezett")

#Ablak generálása
root = tk.Tk()
root.geometry(f"{ABLAK_SZELESSEG}x{ABLAK_MAGASSAG}")
root.title("Marudai minta generátor")

#muradai ábra
canvas = tk.Canvas(
    root,
    width=SZIN_NEGYZET_HOSSZ,
    height=SZIN_NEGYZET_HOSSZ,
    highlightthickness=1,
    highlightbackground="black"
)

canvas2 = tk.Canvas(
    root,
    width=ABLAK_MAGASSAG + ABLAK_MAGASSAG/3,
    height=ABLAK_MAGASSAG,
    bg='white',
    highlightthickness=1,
    highlightbackground="black"
)

canvas2.place(
    x=0,#width/2
    y=0,
    width=ABLAK_MAGASSAG + ABLAK_MAGASSAG/3
)

# =========================================================
# KÖR PARAMÉTEREI
# =========================================================

cx = ABLAK_MAGASSAG*0.9     # kör középpont X
cy = ABLAK_MAGASSAG/2       # kör középpont Y

radius = 0.6*(ABLAK_MAGASSAG/2)    # kör sugara

vonal_hossz = 60

color_memory = [(64,224,208) for i in range(18)]
kezdo_poz = tk.IntVar(value=1)#csuszka

def vonalak_rajzolasa(event=None):

    # Korábban létrehozott vonalak törlése
    canvas2.delete("vonal")
    canvas2.delete("kor")
    canvas2.delete("abra")

    kivalasztott = int(type_list.current())
    
    # Az adott elemhez tartozó szögek
    #Szál pozíciók
    for i in ast.literal_eval(data.iloc[kivalasztott,1]):
        
        szog = (80 - 20*(i-1))*np.pi/180         
        
        x1 = cx
        y1 = cy

        x2 = cx + radius * np.cos(szog)
        y2 = cy - radius * np.sin(szog)

        r, g, b = color_memory[i-1]

        szin = f"#{r:02x}{g:02x}{b:02x}"

        canvas2.create_line(
            x1,
            y1,
            x2,
            y2,
            fill=szin,
            width=5,
            tags=("vonal",f"volan_{i}")
        )
        
        # Kattintás hozzárendelése
        canvas2.tag_bind(
            f"volan_{i}",
            "<Button-1>",
            lambda event, index=i: vonal_kattintas(event, index)
        )
    ##Ábra
    
    o = data.iloc[kivalasztott,6]
    s = data.iloc[kivalasztott,7]
    
    szin_adat = ast.literal_eval(data.iloc[kivalasztott,8])
    
    if kivalasztott < 4 or kivalasztott == 5 or kivalasztott == 10 or kivalasztott == 12 :
        atlo_hossz = 22
        x0 = 30
        y0 = 50 #Kezdőpont
        for i in range(s):
            if i % 2 == 0:
                x0 = x0 + atlo_hossz/2
            else:
                x0 = x0 - atlo_hossz/2
                
            for j in range(o):
                poligon = []
                  
                poligon.append(x0 + j*(atlo_hossz))
                poligon.append(y0 + i*(atlo_hossz/2))
                
                poligon.append(x0 + (atlo_hossz/2) + j*atlo_hossz)
                poligon.append(y0 + (atlo_hossz/2) + i*(atlo_hossz/2))
                
                poligon.append(x0 + atlo_hossz + j*atlo_hossz)
                poligon.append(y0 + i*(atlo_hossz/2))
                
                poligon.append(x0 + (atlo_hossz/2) + j*atlo_hossz)
                poligon.append(y0 - (atlo_hossz/2) + i*(atlo_hossz/2))
                
                if len(szin_adat) > 0:
                    szin = color_memory[szin_adat[(i*o + j)%len(szin_adat)]-1]
                    szin = f"#{szin[0]:02x}{szin[1]:02x}{szin[2]:02x}" #Hexidecimális kód
                else:
                    szin = "black"
                    
                canvas2.create_polygon(
                    poligon,
                    fill=szin,
                    outline="black",
                    tags="abra"
                )
                
                if szamok_mutatasa.get() and len(szin_adat) > 0:
                     fonal_szam = szin_adat[(i * o + j) % len(szin_adat)]
                     # A 4 sarokpont koordinátáinak átlaga adja a középpontot
                     kozep_x = sum(poligon[0::2]) / 4
                     kozep_y = sum(poligon[1::2]) / 4
                     
                     # Kontrasztos szövegszín (sötét háttéren fehér, világoson fekete)
                     r_val, g_val, b_val = color_memory[fonal_szam - 1]
                     szoveg_szin = "white" if (r_val*0.299 + g_val*0.587 + b_val*0.114) < 128 else "black"

                     canvas2.create_text(
                         kozep_x,
                         kozep_y,
                         text=str(fonal_szam),
                         fill=szoveg_szin,
                         font=("Arial", 8, "bold"),
                         tags="abra"
                     )
    elif kivalasztott < 5 or kivalasztott == 9 or kivalasztott == 8: #ÁTÍRNI ha nincs más ide
        x0 = 30
        y0 = 70 #Kezdőpont
        if kivalasztott == 4:
            kis_oldal = 20
            xp1 = [0,1.5*kis_oldal,1.5*kis_oldal,3*kis_oldal]
            yp1 = [0,-kis_oldal/2,-kis_oldal/2,0]
            
            xp2 = [kis_oldal,1.5*kis_oldal,2.5*kis_oldal,2*kis_oldal]
            yp2 = [kis_oldal,0.5*kis_oldal,0.5*kis_oldal,kis_oldal]
            
            xp3 = [0.5*kis_oldal,kis_oldal,2*kis_oldal,2.5*kis_oldal]
            yp3 = [1.5*kis_oldal,kis_oldal,kis_oldal,1.5*kis_oldal]
            
            xp4 = [0,0.5*kis_oldal,1.5*kis_oldal,3*kis_oldal]
            yp4 = [kis_oldal,0.5*kis_oldal,0.5*kis_oldal,kis_oldal]
        elif kivalasztott == 8:#Négyzetes 1
            
            canvas2.create_text(
                x0,
                y0 - 40,
                text="A négyzet kettő oldala",
                font=("Arial", 12),
                anchor="w",
                tags="abra"
            )
            
            kis_oldal = 12
            xp1 = [0,kis_oldal, 6*kis_oldal,7*kis_oldal]
            yp1 = [0,3*kis_oldal, 0, -kis_oldal]
            
            xp2 = [2*kis_oldal,4*kis_oldal,7*kis_oldal,8*kis_oldal]
            yp2 = [2*kis_oldal,0,-kis_oldal, -2*kis_oldal]
            
            xp3 = [kis_oldal,4*kis_oldal,8*kis_oldal,10*kis_oldal]
            yp3 = [3*kis_oldal,2*kis_oldal,0,0]
            
            xp4 = [0,2*kis_oldal,6*kis_oldal,10*kis_oldal]
            yp4 = [2*kis_oldal,4*kis_oldal,2*kis_oldal,2*kis_oldal]
            
            kis_oldal = 2*kis_oldal
            
        elif kivalasztott == 9:#Négyzetes 2
            
            canvas2.create_text(
                x0,
                y0 - 25,
                text="A négyzet kettő oldala",
                font=("Arial", 12),
                anchor="w",
                tags="abra"
            )
            kis_oldal = 18
            xp1 = [0,0.5*kis_oldal,1.5*kis_oldal,2.5*kis_oldal,4*kis_oldal,4.5*kis_oldal ,5.5*kis_oldal,6.5*kis_oldal]
            yp1 = [0,kis_oldal,kis_oldal,0,0,kis_oldal,kis_oldal,0]
            
            xp2 = [kis_oldal/2,1.5*kis_oldal,2.5*kis_oldal,3*kis_oldal, 4.5*kis_oldal,5.5*kis_oldal,6.5*kis_oldal,7*kis_oldal]
            yp2 = [0,kis_oldal,kis_oldal,0, 0,kis_oldal,kis_oldal,0]
            
            xp3 = [kis_oldal/2,1.5*kis_oldal,2.5*kis_oldal,3*kis_oldal,4.5*kis_oldal,5.5*kis_oldal,6.5*kis_oldal,7*kis_oldal ]
            yp3 = [2*kis_oldal,3*kis_oldal,3*kis_oldal,2*kis_oldal,2*kis_oldal,3*kis_oldal,3*kis_oldal,2*kis_oldal]
            
            xp4 = [0,0.5*kis_oldal,1.5*kis_oldal,2.5*kis_oldal,4*kis_oldal,4.5*kis_oldal,5.5*kis_oldal,6.5*kis_oldal]
            yp4 = [2*kis_oldal,3*kis_oldal,3*kis_oldal,2*kis_oldal,2*kis_oldal,3*kis_oldal,3*kis_oldal,2*kis_oldal]
            
            kis_oldal = 2*kis_oldal
        
        
        o = data.iloc[kivalasztott,6]
        s = data.iloc[kivalasztott,7]
        
        for i in range(s):
            for j in range(o):
                poligon = []
                
                poligon.append(x0 + xp1[j])
                poligon.append(y0 + i*kis_oldal + yp1[j])
                
                poligon.append(x0 + xp2[j])
                poligon.append(y0 + i*kis_oldal + yp2[j])
                
                poligon.append(x0 + xp3[j])
                poligon.append(y0 + i*kis_oldal + yp3[j])
                
                poligon.append(x0 + xp4[j])
                poligon.append(y0 + i*kis_oldal + yp4[j])
                
                if len(szin_adat) > 0:
                    szin = color_memory[szin_adat[(i*o + j)%len(szin_adat)]-1]
                    szin = f"#{szin[0]:02x}{szin[1]:02x}{szin[2]:02x}" #Hexidecimális kód
                else:
                    szin = "red"
                    
                canvas2.create_polygon(
                    poligon,
                    fill=szin,
                    outline="black",
                    tags="abra"
                )
                
                if szamok_mutatasa.get() and len(szin_adat) > 0:
                     fonal_szam = szin_adat[(i * o + j) % len(szin_adat)]
                     # A 4 sarokpont koordinátáinak átlaga adja a középpontot
                     kozep_x = sum(poligon[0::2]) / 4
                     kozep_y = sum(poligon[1::2]) / 4
                     
                     # Kontrasztos szövegszín (sötét háttéren fehér, világoson fekete)
                     r_val, g_val, b_val = color_memory[fonal_szam - 1]
                     szoveg_szin = "white" if (r_val*0.299 + g_val*0.587 + b_val*0.114) < 128 else "black"

                     canvas2.create_text(
                         kozep_x,
                         kozep_y,
                         text=str(fonal_szam),
                         fill=szoveg_szin,
                         font=("Arial", 8, "bold"),
                         tags="abra"
                     )
                
    elif kivalasztott == 6: #Spiral 1
        x0 = 30
        y0 = 50 #Kezdőpont
        kis_oldal = 12
        
        canvas2.create_text(
            x0,
            y0 - 25,
            text="Ez egy kiterített ábra",
            font=("Arial", 12),
            anchor="w",
            tags="abra"
        )
        
        for i in range(s):
                
            for j in range(o):
                poligon = []
                if j == 0 or j == 4:
                    plusz = kis_oldal
                else:
                    plusz = 0
                    
                poligon.append(x0 + j*kis_oldal)
                poligon.append(y0 + 2*i*kis_oldal + plusz)
                
                poligon.append(x0 + (j+1)*kis_oldal)
                poligon.append(y0 + 2*i*kis_oldal + plusz)
    
                poligon.append(x0 + (j+1)*kis_oldal)
                poligon.append(y0 + 2*(i+1)*kis_oldal + plusz)
    
                poligon.append(x0 + j*kis_oldal)
                poligon.append(y0 + 2*(i+1)*kis_oldal + plusz)
                    
                if len(szin_adat) > 0:
                    szin = color_memory[szin_adat[(i*o + j)%len(szin_adat)]-1]
                    szin = f"#{szin[0]:02x}{szin[1]:02x}{szin[2]:02x}" #Hexidecimális kód
                else:
                    szin = "red"
                    
                canvas2.create_polygon(
                    poligon,
                    fill=szin,
                    outline="black",
                    tags="abra"
                )
                
                if szamok_mutatasa.get() and len(szin_adat) > 0:
                     fonal_szam = szin_adat[(i * o + j) % len(szin_adat)]
                     # A 4 sarokpont koordinátáinak átlaga adja a középpontot
                     kozep_x = sum(poligon[0::2]) / 4
                     kozep_y = sum(poligon[1::2]) / 4
                     
                     # Kontrasztos szövegszín (sötét háttéren fehér, világoson fekete)
                     r_val, g_val, b_val = color_memory[fonal_szam - 1]
                     szoveg_szin = "white" if (r_val*0.299 + g_val*0.587 + b_val*0.114) < 128 else "black"

                     canvas2.create_text(
                         kozep_x,
                         kozep_y,
                         text=str(fonal_szam),
                         fill=szoveg_szin,
                         font=("Arial", 8, "bold"),
                         tags="abra"
                     )
                
    elif kivalasztott == 7: #Spiral 2
        x0 = 30
        y0 = 50 #Kezdőpont
        kis_oldal = 12
        
        canvas2.create_text(
            x0,
            y0 - 25,
            text="Ez egy kiterített ábra",
            font=("Arial", 12),
            anchor="w",
            tags="abra"
        )
        
        for i in range(s):
            for j in range(o):
               poligon = []
               poligon.append(x0 + 2*j*kis_oldal)
               poligon.append(y0 + j*kis_oldal)
               
               poligon.append(x0 + 2*(j+1)*kis_oldal)
               poligon.append(y0 + (j+1)*kis_oldal)
               
               poligon.append(x0 + 2*(j+1)*kis_oldal)
               poligon.append(y0 + (j+2)*kis_oldal)
               
               poligon.append(x0 + 2*(j)*kis_oldal)
               poligon.append(y0 + (j+1)*kis_oldal)
               
               if len(szin_adat) > 0:
                   szin = color_memory[szin_adat[(i*o + j)%len(szin_adat)]-1]
                   szin = f"#{szin[0]:02x}{szin[1]:02x}{szin[2]:02x}" #Hexidecimális kód
               else:
                   szin = "red"
                   
               canvas2.create_polygon(
                   poligon,
                   fill=szin,
                   outline="black",
                   tags="abra"
               )
               
               if szamok_mutatasa.get() and len(szin_adat) > 0:
                    fonal_szam = szin_adat[(i * o + j) % len(szin_adat)]
                    # A 4 sarokpont koordinátáinak átlaga adja a középpontot
                    kozep_x = sum(poligon[0::2]) / 4
                    kozep_y = sum(poligon[1::2]) / 4
                    
                    # Kontrasztos szövegszín (sötét háttéren fehér, világoson fekete)
                    r_val, g_val, b_val = color_memory[fonal_szam - 1]
                    szoveg_szin = "white" if (r_val*0.299 + g_val*0.587 + b_val*0.114) < 128 else "black"

                    canvas2.create_text(
                        kozep_x,
                        kozep_y,
                        text=str(fonal_szam),
                        fill=szoveg_szin,
                        font=("Arial", 8, "bold"),
                        tags="abra"
                    )
            y0 = y0 + kis_oldal
            
    elif kivalasztott == 11:#Lapos szalagfonat 4
        x0 = 30
        y0 = 80 #Kezdőpont
        kis_oldal = 12
        """
        xp1 = [0,d, 1 + 2*d]
        yp1 = [0,-3*d,-4*d]
        
        xp2 = [0,2*d,1.5 + 2*d]
        yp2 = [-2*d,-4*d,-5*d]
        
        xp3 = [d,1+2*d,2.5 + 2*d]
        yp3 = [-3*d,-4*d,-5*d]
        
        xp4 = [2*d,1.5+2*d,3 + 2*d]
        yp4 = [-2*d,-4*d,-4*d]
        
        xp5 = [1+2*d,2.5 + 2*d]
        yp5 = [-2*d, -3*d]
        
        xp6 = [2*d, 1.5 + 2*d]
        yp6 = [-2*d, -3*d]
        """
        d = 0.5
        a = np.tan(np.deg2rad(60))
        b = (np.sqrt(3)/2)
        
        xp1 = [0,d,4*d, 7*d,10*d]
        yp1 = [0,-a-b,-a-2*b, -a-b,-a]

        xp2 = [0,2*d,5*d,8*d,11*d]        
        yp2 = [-a,-a-2*b,-a-3*b,-a-2*b,-a-b]
        
        xp3 = [d,4*d,7*d,10*d,12*d]
        yp3 = [-a-b,-a-2*b,-a-3*b,-a-2*b,-a]
        
        xp4 = [2*d,5*d,8*d,11*d,12*d]
        yp4 = [-a,-a-b,-a-2*b,-a-b,0]
        
        xp5 = [4*d,7*d,10*d]
        yp5 = [-a,-a-b,-a]
        
        xp6 = [2*d,5*d,8*d]
        yp6 = [-a,-a-b,-a]
        
        o = 5
        for i in range(s):
            for j in range(o):
                poligon = []
                poligon.append(x0 + xp1[j]*kis_oldal)
                poligon.append(y0 + i*a*kis_oldal + yp1[j]*kis_oldal)
                
                poligon.append(x0 + xp2[j]*kis_oldal)
                poligon.append(y0 + i*a*kis_oldal + yp2[j]*kis_oldal)
                
                poligon.append(x0 + xp3[j]*kis_oldal)
                poligon.append(y0 + i*a*kis_oldal + yp3[j]*kis_oldal)
                
                poligon.append(x0 + xp4[j]*kis_oldal)
                poligon.append(y0 + i*a*kis_oldal + yp4[j]*kis_oldal)
                
                if j > 0 and j < 4:
                    poligon.append(x0 + xp5[j-1]*kis_oldal)
                    poligon.append(y0 + i*a*kis_oldal + yp5[j-1]*kis_oldal)
                    
                    poligon.append(x0 + xp6[j-1]*kis_oldal)
                    poligon.append(y0 + i*a*kis_oldal + yp6[j-1]*kis_oldal)
                    
                
                if len(szin_adat) > 0:
                    szin = color_memory[szin_adat[(i*o + j)%len(szin_adat)]-1]
                    szin = f"#{szin[0]:02x}{szin[1]:02x}{szin[2]:02x}" #Hexidecimális kód
                else:
                    szin = "red"
                    
                canvas2.create_polygon(
                    poligon,
                    fill=szin,
                    outline="black",
                    tags="abra"
                )
                
                if szamok_mutatasa.get() and len(szin_adat) > 0:
                     fonal_szam = szin_adat[(i * o + j) % len(szin_adat)]
                     # A 4 sarokpont koordinátáinak átlaga adja a középpontot
                     kozep_x = sum(poligon[0::2]) / (0.5*len(poligon))
                     kozep_y = sum(poligon[1::2]) / (0.5*len(poligon))
                     
                     # Kontrasztos szövegszín (sötét háttéren fehér, világoson fekete)
                     r_val, g_val, b_val = color_memory[fonal_szam - 1]
                     szoveg_szin = "white" if (r_val*0.299 + g_val*0.587 + b_val*0.114) < 128 else "black"

                     canvas2.create_text(
                         kozep_x,
                         kozep_y,
                         text=str(fonal_szam),
                         fill=szoveg_szin,
                         font=("Arial", 8, "bold"),
                         tags="abra"
                     )    
                    
       
         
def vonal_kattintas(event, index):

    # A jobb oldali RGB mezők értékei
    uj_szin = (
        r.get(),
        g.get(),
        b.get()
    )

    # Szín elmentése
    color_memory[index - 1] = uj_szin

    # RGB -> HEX
    r_value, g_value, b_value = uj_szin
    szin = f"#{r_value:02x}{g_value:02x}{b_value:02x}"

    # Vonal színének megváltoztatása
    canvas2.itemconfig(
        f"vonal_{index}",
        fill=szin
    )
    
    vonalak_rajzolasa()

def generalas():
    m = data.iloc[int(type_list.current()) - 1,4]
    alfa = data.iloc[int(type_list.current()) - 1,5]
    lepes = m*hossz.get()/((atmero.get()/1000)**alfa)
    
    
    if kerek.get() == 0:#Lefele
        lepes = np.floor(lepes)
    elif kerek.get() == 1:
        lepes = np.round(lepes,0)
    else:
        lepes = np.ceil(lepes)
    print("unsigned int lepes_szam =", int(lepes) ," ;//Hány teljes ciklust kell megtennie ahoz hogy megfelelő hosszú legyen a fonat")
    print("char mozgas_palya_eltolas = ", data.iloc[int(type_list.current()),2],  " ;//Ez mindig pozitív vagy 0")
    print("char mozgas_palya[][2] = ", data.iloc[int(type_list.current()),3]," ;//Első koordináta honnan majd hova")
    print("")
    if close.get():
        root.destroy()

# Szín megváltoztatása
# =========================================================

def szin_frissitese(*args):

    r_value = r.get()
    g_value = g.get()
    b_value = b.get()

    # RGB -> HEX
    szin = f"#{r_value:02x}{g_value:02x}{b_value:02x}"

    canvas.delete("all")

    canvas.create_rectangle(
        0,
        0,
        SZIN_NEGYZET_HOSSZ,
        SZIN_NEGYZET_HOSSZ,
        fill=szin,
        outline=""
    )


#Gomb generálás
button = tk.Button(root,text = "Generálás", font = ("Arial",10),command = generalas)
button.place(
    x=GOMB_X,
    y=GOMB_Y,
    width=GOMB_SZELESSEG,
    height=GOMB_MAGASSAG,
)

#Lista
# Legördülő menü
type_list = ttk.Combobox(
    root,
    values = data.iloc[:,0].tolist(),
    state="readonly"
)

type_list.place(
    x=5*ABLAK_SZELESSEG/6 - 100,#width/2
    y=OLDAL_TAV,
    width=200
)
#Aktuális elem: sorszam = type_list.current()
type_list.current(0)

#Váltás firssités
type_list.bind(
    "<<ComboboxSelected>>",
    vonalak_rajzolasa
)


#Cimke
number_label = tk.Label(
    root,
    text="Hossz [mm]:",
    font=("Arial", 10)
)

number_label.place(
    x=GOMB_X,
    y=GOMB_Y - OLDAL_TAV - 10 - 70,
)

#Szám beiras

hossz = tk.IntVar(value=0)

number_input = tk.Spinbox(
    root,
    from_=0,
    to=770,
    textvariable=hossz,
    width=10,
    font=("Arial", 10)
)
#command: This option is associated with a function to be called when the state is changed.
number_input.place(
    x=GOMB_X + 80,
    y=GOMB_Y - OLDAL_TAV - 10 - 70,
    width=150,
    height=25
)

number_label = tk.Label(
    root,
    text=u"Átmérő [\u03bcm]:",
    font=("Arial", 10)
)

number_label.place(
    x=GOMB_X,
    y=GOMB_Y - OLDAL_TAV - 10 - 40,
)

atmero = tk.IntVar(value=0)

number_input = tk.Spinbox(
    root,
    from_=0,
    to=3000,
    textvariable=atmero,
    width=10,
    font=("Arial", 10)
)
#command: This option is associated with a function to be called when the state is changed.
number_input.place(
    x=GOMB_X + 80,
    y=GOMB_Y - OLDAL_TAV - 10 - 40,
    width=150,
    height=25
)


number_label = tk.Label(
    root,
    text="Lekerekítés",
    font=("Arial", 10)
)

number_label.place(
    x=GOMB_X,
    y=GOMB_Y - OLDAL_TAV - 10 - 10,
)

number_label = tk.Label(
    root,
    text="Normál",
    font=("Arial", 10)
)

number_label.place(
    x=GOMB_X + 115,
    y=GOMB_Y - OLDAL_TAV - 10 - 10,
)

number_label = tk.Label(
    root,
    text="Felkerekítés",
    font=("Arial", 10)
)

number_label.place(
    x=GOMB_X + 195,
    y=GOMB_Y - OLDAL_TAV - 10 - 10,
)


kerek = tk.IntVar(value=1)

slider = tk.Scale(
    root,
    from_=0,
    to=2,
    orient=tk.HORIZONTAL,
    variable=kerek,
    resolution=1,
    showvalue=False
)

slider.place(
    x=GOMB_X,
    y=GOMB_Y - 20,
    width=275
)

b = tk.IntVar(value=0)

number_label = tk.Label(
    root,
    text="B:",
    font=("Arial", 10)
)

number_label.place(
    x=GOMB_X,
    y=3*OLDAL_TAV + SZIN_NEGYZET_HOSSZ + 60,
)

number_input = tk.Spinbox(
    root,
    from_=0,
    to=255,
    textvariable=b,
    width=10,
    font=("Arial", 10)
)
#command: This option is associated with a function to be called when the state is changed.
number_input.place(
    x=GOMB_X + 50,
    y=3*OLDAL_TAV + SZIN_NEGYZET_HOSSZ + 60,
    width=150,
    height=25
)

g = tk.IntVar(value=0)

number_label = tk.Label(
    root,
    text="G:",
    font=("Arial", 10)
)

number_label.place(
    x=GOMB_X,
    y=3*OLDAL_TAV + SZIN_NEGYZET_HOSSZ + 30,
)

number_input = tk.Spinbox(
    root,
    from_=0,
    to=255,
    textvariable=g,
    width=10,
    font=("Arial", 10)
)
#command: This option is associated with a function to be called when the state is changed.
number_input.place(
    x=GOMB_X + 50,
    y=3*OLDAL_TAV + SZIN_NEGYZET_HOSSZ + 30,
    width=150,
    height=25
)

r = tk.IntVar(value=0)

number_label = tk.Label(
    root,
    text="R:",
    font=("Arial", 10)
)

number_label.place(
    x=GOMB_X,
    y=3*OLDAL_TAV + SZIN_NEGYZET_HOSSZ,
)


r.trace_add("write", szin_frissitese)
g.trace_add("write", szin_frissitese)
b.trace_add("write", szin_frissitese)

number_input = tk.Spinbox(
    root,
    from_=0,
    to=255,
    textvariable=r,
    width=10,
    font=("Arial", 10)
)
#command: This option is associated with a function to be called when the state is changed.
number_input.place(
    x=GOMB_X + 50,
    y=3*OLDAL_TAV + SZIN_NEGYZET_HOSSZ,
    width=150,
    height=25
)
#Színes négyzet



canvas.place(
    x=5*ABLAK_SZELESSEG/6 - SZIN_NEGYZET_HOSSZ/2,#width/2
    y=2.5*OLDAL_TAV,
    width=SZIN_NEGYZET_HOSSZ
)


# Kezdőszín megjelenítése
szin_frissitese()#fekete megjelenés a bloknak


# =========================================================
# KÖR
# =========================================================

canvas2.create_oval(
    cx - radius,
    cy - radius,
    cx + radius,
    cy + radius,
    outline="black",
    width=2
)


# Vonalak 20°-onként
for i in range(0, 18):
    
    szog = (80 - 20*i)*np.pi/180    

    x1 = cx + radius * np.cos(szog)
    y1 = cy - radius * np.sin(szog)

    x2 = cx + (radius + 10) * np.cos(szog)
    y2 = cy - (radius + 10) * np.sin(szog)

    canvas2.create_line(
        x1, y1,
        x2, y2,
        fill="black",
        width=2
        )
    
    vonal_hossz = 10
    
    szoveg_x = cx + (radius + vonal_hossz + 20) * np.cos(szog)
    szoveg_y = cy - (radius + vonal_hossz + 20) * np.sin(szog)
    
    canvas2.create_text(
        szoveg_x,
        szoveg_y,
        text=f"{i+1}",
        font=("Arial", 10)
    )




#pipás gomb 
close = tk.BooleanVar(value=False) 
close_var = tk.Checkbutton( root, text="Generálás utáni bezárás", variable=close )
close_var.place( 
    x=GOMB_X + GOMB_SZELESSEG + OLDAL_TAV,
    y=GOMB_Y + GOMB_MAGASSAG/2 - 10
    )

##Canva rajz felület
szamok_mutatasa = tk.BooleanVar(value=False)

szamok_check = tk.Checkbutton(
    root,
    text="Fonál számok láthatóak-e",
    variable=szamok_mutatasa,
    command=vonalak_rajzolasa # Kattintáskor azonnal újrarajzolja az ábrát
)
szamok_check.place(
    x=GOMB_X,
    y=3*OLDAL_TAV + SZIN_NEGYZET_HOSSZ + 90
)
#Bizonyos vonalak meglalanittése

vonalak_rajzolasa()

#ablak indittása
root.mainloop()
