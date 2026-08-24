import tkinter as tk

Dark_Theme = {
    "bg": "#1F242A",
    "button_bg": "#132950",
    "operation_fg": "#3B82F6",
    "special_fg": "#19D081",
    "equal_fg": "#FFFFFF",
    "equal_bg": "#2563EB",
    "entry_bg": "#62666E",
    "entry_fg": "#FFFFFF"
}

pencere = tk.Tk() 
pencere.title("---HESAP MAKİNESİ---") 
pencere.geometry("350x400") 
pencere.configure(bg=Dark_Theme["bg"]) 
pencere.resizable(False, False) 

ekran = tk.Entry( 
    pencere, 
    font=("Segoe UI", 28, "bold"), 
    bg=Dark_Theme["entry_bg"], 
    fg=Dark_Theme["entry_fg"], 
    bd=0, 
    justify="right", 
    insertbackground="white" 
) 
ekran.grid(row=0, column=0, columnspan=4, padx=20, pady=(30, 20), sticky="nsew") 

def tusa_bas(deger): 
    ekran.insert(tk.END, deger) 

def parantez_yaz():
    ifade = ekran.get()
    acik_sayisi = ifade.count("(")
    kapali_sayisi = ifade.count(")")
    
    if acik_sayisi > kapali_sayisi:
        ekran.insert(tk.INSERT, ")")
    else:
        if ifade and (ifade[-1].isdigit() or ifade[-1] == ")"):
            ekran.insert(tk.INSERT, "*(")
        else:
            ekran.insert(tk.INSERT, "(")

def c_yaz(): 
    ekran.delete(0, tk.END) 

def geri_al(): 
    mevcut = ekran.get() 
    if mevcut: 
        ekran.delete(len(mevcut) - 1, tk.END) 

def hesapla():
    try:
        ifade = ekran.get()
        if "%" in ifade:
            parts = ifade.split("%")
            if len(parts) == 2 and parts[1] == "":
                ifade = parts[0] + "/100"
            elif len(parts) == 2 and parts[1] != "":
                sol = parts[0]
                oran = parts[1]
                if any(op in sol for op in ['+', '-']):
                    import re
                    match = re.search(r'([\+\-])\s*([0-9\.]+)$', sol)
                    if match:
                        op, ana_sayi = match.groups()
                        temiz_sol = sol[:match.start()]
                        if temiz_sol == "":
                            temiz_sol = "0"
                        ifade = f"{temiz_sol} {op} ({ana_sayi} * {oran} / 100)"
                    else:
                        ifade = f"({sol} * {oran} / 100)"
                else:
                    ifade = f"({sol} * {oran} / 100)"

        sonuc = eval(ifade)
            
        ekran.delete(0, tk.END)
        ekran.insert(tk.END, sonuc)

    except ZeroDivisionError:
        ekran.delete(0, tk.END)
        ekran.insert(tk.END, "Tanimsiz")
    except Exception:
        ekran.delete(0, tk.END)
        ekran.insert(tk.END, "Hata")

for i in range(4): 
    pencere.columnconfigure(i, weight=1) 

for i in range(1, 6): 
    pencere.rowconfigure(i, weight=1) 

tuslar = [ 
    [ "C", "⌫", "%", "/" ], 
    [ "7", "8", "9", "*" ], 
    [ "4", "5", "6", "-" ], 
    [ "1", "2", "3", "+" ], 
    [ "()", "0", ".", "="] 
] 

for r, row in enumerate(tuslar):
    for c, txt in enumerate(row):

        if txt == "C":
            cmd = c_yaz
        elif txt == "⌫":
            cmd = geri_al
        elif txt == "=":
            cmd = hesapla
        elif txt == "()":
            cmd = parantez_yaz
        else:
            cmd = lambda x=txt: tusa_bas(x)

        bg_renk = Dark_Theme["button_bg"]
        
        if txt in ["/", "*", "-", "+", "%", "."]:
            fg_renk = Dark_Theme["operation_fg"]
        elif txt in ["C", "⌫", "()"]:
            fg_renk = Dark_Theme["special_fg"]
        else:
            fg_renk = Dark_Theme["entry_fg"]
  
        btn = tk.Button( 
            pencere, 
            text=txt, 
            command=cmd, 
            font=("Segoe UI", 14, "bold"), 
            bg=bg_renk, 
            fg=fg_renk, 
            bd=0, 
            activebackground="#6A6D72", 
            activeforeground=fg_renk 
        ) 
        btn.grid(row=r+1, column=c, sticky="nsew", padx=2, pady=2) 

pencere.mainloop()