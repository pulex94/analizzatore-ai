# ============================================
# PROGETTO ANALIZZATORE AI
# validatore.py
# ============================================

# Valida Testo
def valida_testo(testo):
    if len(testo.strip()) == 0: 
        print("Inserire Testo")
        return False
    if len(testo) < 20:
        print("Testo troppo corto")
        return False
    if len(testo) > 5000:
        print("Testo troppo lungo")
        return False
    else:   
        return True

# Valida Comandi
def valida_comando(comando):
    comando = comando.strip().lower()
    comandiValidi = ["riassumi", "analizza", "traduci", "correggi"]
    comandiPuliti = ", ".join(comandiValidi)

    if comando not in comandiValidi:
        print(f"Comando non Riconosciuto. Comandi disponibili: {comandiPuliti}")
        return False
    return True

# Valida Input Completo
def valida_input_completo(testo, comando):
    risultato_testo = valida_testo(testo)
    risultato_comando = valida_comando(comando)
    
    if risultato_testo and risultato_comando:
        print("Input Valido")
        return True
    else:
        print("Input Non Valido")
        return False

# Analizza Testo Base
def analizza_testo_base(testo):
    counterTesto = {"parole": 0, "caratteri": 0, "frasi": 0}
    counterTesto["caratteri"] = len(testo)
    counterTesto["parole"] = len(testo.split())
    frasi = [frase for frase in testo.split(".") if frase.strip() != ""]
    counterTesto["frasi"] = len(frasi)
    return counterTesto