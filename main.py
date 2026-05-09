
from validatore import valida_input_completo, valida_comando, valida_testo, analizza_testo_base
from ai_core import chiama_ai

testo = input("Inserisci il testo da analizzare: ")
comando = input("Inserisci il comando (riassumi, analizza, traduci, correggi): ")

valida_testo(testo)
valida_comando(comando)
risposta = ""
analisi = analizza_testo_base(testo)
print(f"Testo inviato: Parole = {analisi['parole']}, Caratteri = {analisi['caratteri']}, Frasi = {analisi['frasi']}")
if valida_input_completo(testo, comando) == True:
    risposta = chiama_ai(testo, comando)
    print(risposta)
