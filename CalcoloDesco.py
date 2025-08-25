import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
from datetime import datetime

# === DATABASE SETUP ===
conn = sqlite3.connect("ore_giornaliere.db")
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS presenze (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                giorno INTEGER,
                mese INTEGER,
                anno INTEGER,
                tipo TEXT
            )''')
conn.commit()

def aggiungi_record():
    try:
        giorno = int(entry_giorno.get())
        mese = int(entry_mese.get())
        anno = int(entry_anno.get())
        tipo = entry_tipo.get()

        
        datetime(anno, mese, giorno)

        c.execute("INSERT INTO presenze (giorno, mese, anno, tipo) VALUES (?, ?, ?, ?)",
                  (giorno, mese, anno, tipo))
        conn.commit()
        aggiorna_tabella()
        pulisci_campi()
        messagebox.showinfo("Successo", f"Record aggiunto: {giorno}/{mese}/{anno} ({tipo})")
    except ValueError:
        messagebox.showerror("Errore", "Inserisci una data valida")

def calcola_ore():
    c.execute("SELECT COUNT(*) FROM presenze")
    totale_giorni = c.fetchone()[0]
    totale_ore = totale_giorni * 8
    messagebox.showinfo("Totale Ore", f"Totale giorni: {totale_giorni}\nTotale ore: {totale_ore}")

def aggiorna_tabella():
    for row in tabella.get_children():
        tabella.delete(row)
    c.execute("SELECT id, giorno, mese, anno, tipo FROM presenze ORDER BY anno, mese, giorno")
    for row in c.fetchall():
        tabella.insert("", "end", values=row)

def elimina_record():
    selezione = tabella.selection()
    if not selezione:
        messagebox.showwarning("Attenzione", "Seleziona un record da eliminare")
        return
    item = tabella.item(selezione)
    record_id = item["values"][0]

    c.execute("DELETE FROM presenze WHERE id=?", (record_id,))
    conn.commit()
    aggiorna_tabella()
    messagebox.showinfo("Eliminato", "Record eliminato con successo")

def carica_record():
    selezione = tabella.selection()
    if not selezione:
        messagebox.showwarning("Attenzione", "Seleziona un record da modificare")
        return
    item = tabella.item(selezione)
    record = item["values"]

    entry_giorno.delete(0, tk.END)
    entry_giorno.insert(0, record[1])

    entry_mese.delete(0, tk.END)
    entry_mese.insert(0, record[2])

    entry_anno.delete(0, tk.END)
    entry_anno.insert(0, record[3])

    entry_tipo.delete(0, tk.END)
    entry_tipo.insert(0, record[4])

    global record_corrente
    record_corrente = record[0]

def modifica_record():
    global record_corrente
    if record_corrente is None:
        messagebox.showwarning("Attenzione", "Nessun record selezionato per la modifica")
        return
    try:
        giorno = int(entry_giorno.get())
        mese = int(entry_mese.get())
        anno = int(entry_anno.get())
        tipo = entry_tipo.get()

        datetime(anno, mese, giorno)

        c.execute("UPDATE presenze SET giorno=?, mese=?, anno=?, tipo=? WHERE id=?",
                  (giorno, mese, anno, tipo, record_corrente))
        conn.commit()
        aggiorna_tabella()
        pulisci_campi()
        record_corrente = None
        messagebox.showinfo("Modifica", "Record aggiornato con successo")
    except ValueError:
        messagebox.showerror("Errore", "Inserisci una data valida")

def pulisci_campi():
    entry_giorno.delete(0, tk.END)
    entry_mese.delete(0, tk.END)
    entry_anno.delete(0, tk.END)
    entry_tipo.delete(0, tk.END)

root = tk.Tk()
root.title("Gestione Presenze")

record_corrente = None

tk.Label(root, text="Giorno:").grid(row=0, column=0)
entry_giorno = tk.Entry(root)
entry_giorno.grid(row=0, column=1)

tk.Label(root, text="Mese:").grid(row=1, column=0)
entry_mese = tk.Entry(root)
entry_mese.grid(row=1, column=1)

tk.Label(root, text="Anno:").grid(row=2, column=0)
entry_anno = tk.Entry(root)
entry_anno.grid(row=2, column=1)

tk.Label(root, text="Tipo:").grid(row=3, column=0)
entry_tipo = tk.Entry(root)
entry_tipo.grid(row=3, column=1)

btn_aggiungi = tk.Button(root, text="Aggiungi Giornata", command=aggiungi_record)
btn_aggiungi.grid(row=4, column=0, columnspan=2, pady=5)

btn_totale = tk.Button(root, text="Calcola Totale Ore", command=calcola_ore)
btn_totale.grid(row=5, column=0, columnspan=2, pady=5)

btn_elimina = tk.Button(root, text="Elimina Giornata Selezionata", command=elimina_record)
btn_elimina.grid(row=6, column=0, columnspan=2, pady=5)

btn_carica = tk.Button(root, text="Carica Giornata per Modifica", command=carica_record)
btn_carica.grid(row=7, column=0, columnspan=2, pady=5)

btn_modifica = tk.Button(root, text="Salva Modifica", command=modifica_record)
btn_modifica.grid(row=8, column=0, columnspan=2, pady=5)

colonne = ("ID", "Giorno", "Mese", "Anno", "Tipo")
tabella = ttk.Treeview(root, columns=colonne, show="headings")
for col in colonne:
    tabella.heading(col, text=col)
    tabella.column(col, width=80)
tabella.grid(row=9, column=0, columnspan=2, pady=10)

aggiorna_tabella()

root.mainloop()

conn.close()
