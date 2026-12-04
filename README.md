<img width="374" height="374" alt="Logo" src="https://github.com/user-attachments/assets/b708d403-0bd6-41a0-93da-648c6818f0a3" />




🎧 The-Opus-Cleaner-Hi-Fi
The-Opus-Cleaner-Hi-Fi è un'utility grafica (GUI) sviluppata in Python/Tkinter progettata per la pulizia radicale e lossless (senza ricodifica) dei file audio nel formato .opus.

Rimuove qualsiasi informazione accessoria e azzera l'Output Gain nell'header dello stream Opus, permettendo un'analisi reale e non alterata della loudness secondo lo standard EBU R128 e garantendo la massima trasparenza del flusso audio originale.

⚠️ ATTENZIONE - AVVISO IMPORTANTE
LO SCRIPT SOVRASCRIVE I FILE ORIGINALI E RIMUOVE QUALSIASI INFORMAZIONE ACCESSORIA, INCLUSE TUTTE LE COPERTINE (ALBUM ART / METADATI IMMAGINE) E I TAG!

Si consiglia vivamente di operare su una copia dei propri file se si desidera conservare i tag o le copertine.

✨ FUNZIONALITÀ PRINCIPALI
🧹 Pulizia Totale Metadati Globali e di Stream

Rimuove completamente ogni tag, commento Vorbis, informazione di codifica, ReplayGain e copertina incorporata tramite FFmpeg (-map_metadata -1 e -map_metadata:s:a -1).

🎚️ Azzeramento Header Output Gain (EBU R128 Ready)

Utilizza il bitstream filter nativo di FFmpeg (-bsf:a opus_metadata=gain=0) per riportare a 0 dB il guadagno scritto nell'header Opus, evitando alterazioni di volume applicate dai decoder e consentendo misurazioni EBU R128 reali.

⚡ Copia Bitstream Lossless (-c:a copy)

Nessuna ricodifica audio viene effettuata: il flusso compresso originale rimane intatto al 100%, garantendo velocità istantanea e zero perdita di qualità.

📂 Elaborazione Singola o Massiva (Batch)

Possibilità di selezionare singoli file .opus oppure un'intera cartella per elaborare in blocco tutta la libreria.

📊 Interfaccia Reattiva Multi-Thread

Elaborazione asincrona su thread separato con barra di avanzamento e finestra di log in tempo reale per monitorare l'esito di ogni singolo file.

🛠️ REQUISITI E INSTALLAZIONE
Prerequisiti
Python 3 con libreria grafica tkinter installata:sudo apt update && sudo apt install python3-tk

FFmpeg installato e accessibile nel PATH di sistema (con supporto a opus_metadata):sudo apt install ffmpeg

Avvio
Clona il repository:git clone [https://github.com/turms303-web/The-Opus-Cleaner-Hi-Fi.git](https://github.com/turms303-web/The-Opus-Cleaner-Hi-Fi.git)cd The-Opus-Cleaner-Hi-Fi

Avvia l'applicazione:python3 opus_cleaner.py

⚙️ COMANDO FFMPEG ESEGUITO INTERNAMENTE
Per ogni file selezionato, lo script genera un file temporaneo sicuro tramite il comando:

ffmpeg -y -i input.opus -map_metadata -1 -map_metadata:s:a -1 -c:a copy -bsf:a opus_metadata=gain=0 temp.opus

Al termine dell'operazione, se il processo va a buon fine, il file pulito sostituisce automaticamente l'originale.

📄 LICENZA
Questo progetto è distribuito sotto Licenza MIT. Vedi il file LICENSE per i dettagli completi.
