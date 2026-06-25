# Simulazione TdP - Chinook

Questa cartella e' una simulazione non ufficiale nello stile dei temi d'esame TdP Python.

## Struttura

- `UI/`: view e controller Flet
- `database/`: connessione e DAO
- `model/`: model NetworkX e classi dominio
- `main.py`: avvio dell'applicazione
- `Simulazione-Chinook.pdf`: testo d'esame
- `database/Chinook_MySql.sql`: script del database da importare

## Avvio

1. Importa `database/Chinook_MySql.sql` in MySQL/MariaDB.
2. Modifica user/password in `database/DB_connect.py`.
3. Installa le dipendenze: `pip install -r Requirements.txt`.
4. Esegui `python main.py`.

Il codice contiene volutamente alcuni TODO nella parte ricorsiva, cosi' puoi allenarti come in esame.
