<img width="1024" height="1024" alt="image_36a540f7" src="https://github.com/user-attachments/assets/19883f76-8fb9-45f3-97b4-54b04de0e905" />


🎧 The-Opus-Cleaner-Hi-Fi

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![FFmpeg](https://img.shields.io/badge/FFmpeg-Lossless%20Bitstream-007808?style=flat-square&logo=ffmpeg&logoColor=white)
![Codec](https://img.shields.io/badge/Codec-Opus%20%7C%20EBU%20R128-F26711?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)

================================================================================

The-Opus-Cleaner-Hi-Fi è un'utility grafica (GUI) sviluppata in Python/Tkinter progettata per la pulizia radicale e lossless (senza ricodifica) dei file audio nel formato .opus.

Rimuove qualsiasi informazione accessoria e azzera l'Output Gain nell'header dello stream Opus, permettendo un'analisi reale e non alterata della loudness secondo lo standard EBU R128 e garantendo la massima trasparenza del flusso audio originale.


⚠️ ATTENZIONE - AVVISO IMPORTANTE
--------------------------------------------------------------------------------
LO SCRIPT SOVRASCRIVE I FILE ORIGINALI E RIMUOVE QUALSIASI INFORMAZIONE ACCESSORIA, INCLUSE TUTTE LE COPERTINE (ALBUM ART / METADATI IMMAGINE) E I TAG!
Si consiglia vivamente di operare su una copia dei propri file se si desidera conservare i tag o le copertine.


✨ FUNZIONALITÀ PRINCIPALI
--------------------------------------------------------------------------------

1. 🧹 Pulizia Totale Metadati Globali e di Stream
  - Rimuove completamente ogni tag, commento Vorbis, informazione di codifica, ReplayGain e copertina incorporata tramite FFmpeg (-map_metadata -1 e -map_metadata:s:a -1).

2. 🎚️ Azzeramento Header Output Gain (EBU R128 Ready)
- Utilizza il bitstream filter nativo di FFmpeg (-bsf:a opus_metadata=gain=0) per riportare a 0 dB il guadagno scritto nell'header Opus, evitando alterazioni di volume applicate dai decoder e consentendo misurazioni EBU R128 reali.

3. ⚡ Copia Bitstream Lossless (-c:a copy)
- Nessuna ricodifica audio viene effettuata: il flusso compresso originale rimane intatto al 100%, garantendo velocità istantanea e zero perdita di qualità.

4. 📂 Elaborazione Singola o Massiva (Batch)
- Possibilità di selezionare singoli file .opus oppure un'intera cartella per elaborare in blocco tutta la libreria.

5. 📊 Interfaccia Reattiva Multi-Thread
- Elaborazione asincrona su thread separato con barra di avanzamento e finestra di log in tempo reale per monitorare l'esito di ogni singolo file.


🛠️ REQUISITI E INSTALLAZIONE
--------------------------------------------------------------------------------

Prerequisiti:
- Python 3 con libreria grafica tkinter installata:
  sudo apt update && sudo apt install python3-tk
- FFmpeg installato e accessibile nel PATH di sistema (con supporto a opus_metadata):
  sudo apt install ffmpeg

Avvio:
1. Clona il repository:
   git clone https://github.com/tuo-utente/The-Opus-Cleaner-Hi-Fi.git
   cd The-Opus-Cleaner-Hi-Fi

2. Avvia l'applicazione:
   python3 opus_cleaner.py


⚙️ COMANDO FFMPEG ESEGUITO INTERNAMENTE
--------------------------------------------------------------------------------

Per ogni file selezionato, lo script genera un file temporaneo sicuro tramite il comando:
ffmpeg -y -i input.opus -map_metadata -1 -map_metadata:s:a -1 -c:a copy -bsf:a opus_metadata=gain=0 temp.opus

Al termine dell'operazione, se il processo va a buon fine, il file pulito sostituisce automaticamente l'originale.
