import os
import queue
import shutil
import subprocess
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk


class FFmpegMetadataCleaner:

  def __init__(self, root):
    self.root = root
    self.root.title("FFmpeg Opus Metadata & Header Gain Cleaner")
    self.root.geometry("720x500")
    self.files = []
    self.queue = queue.Queue()

    self.create_widgets()
    self.process_queue()

  def create_widgets(self):
    # Frame Superiore: Pulsanti e Contatore
    top_frame = tk.Frame(self.root, padx=10, pady=10)
    top_frame.pack(fill=tk.X)

    self.btn_load = tk.Button(
        top_frame,
        text="Seleziona File Opus",
        command=self.load_files,
        bg="#4CAF50",
        fg="white",
        font=("Arial", 10, "bold"),
        padx=10,
        pady=5,
    )
    self.btn_load.pack(side=tk.LEFT)

    self.btn_load_dir = tk.Button(
        top_frame,
        text="Seleziona Cartella",
        command=self.load_directory,
        bg="#FF9800",
        fg="white",
        font=("Arial", 10, "bold"),
        padx=10,
        pady=5,
    )
    self.btn_load_dir.pack(side=tk.LEFT, padx=5)

    self.lbl_count = tk.Label(
        top_frame, text="Nessun file selezionato", font=("Arial", 10)
    )
    self.lbl_count.pack(side=tk.LEFT, padx=10)

    # Frame Centrale: Log delle operazioni
    middle_frame = tk.Frame(self.root, padx=10, pady=5)
    middle_frame.pack(fill=tk.BOTH, expand=True)

    lbl_log = tk.Label(
        middle_frame,
        text="Finestra di log operazioni:",
        font=("Arial", 9, "bold"),
    )
    lbl_log.pack(anchor=tk.W, pady=2)

    self.log_area = scrolledtext.ScrolledText(
        middle_frame, wrap=tk.WORD, height=15, font=("Consolas", 9)
    )
    self.log_area.pack(fill=tk.BOTH, expand=True)
    self.log_area.config(state=tk.DISABLED)

    # Frame Inferiore: Barra di progresso e Pulsante Avvia
    bottom_frame = tk.Frame(self.root, padx=10, pady=10)
    bottom_frame.pack(fill=tk.X)

    self.progress = ttk.Progressbar(
        bottom_frame, orient="horizontal", length=100, mode="determinate"
    )
    self.progress.pack(fill=tk.X, pady=5)

    self.btn_start = tk.Button(
        bottom_frame,
        text="Avvia Pulizia Metadati e Header Gain",
        command=self.start_cleaning_thread,
        bg="#2196F3",
        fg="white",
        font=("Arial", 10, "bold"),
        state=tk.DISABLED,
        pady=5,
    )
    self.btn_start.pack(fill=tk.X, pady=5)

  def log(self, message):
    self.queue.put(("log", message))

  def process_queue(self):
    try:
      while True:
        msg_type, data = self.queue.get_nowait()
        if msg_type == "log":
          self.log_area.config(state=tk.NORMAL)
          self.log_area.insert(tk.END, data + "\n")
          self.log_area.see(tk.END)
          self.log_area.config(state=tk.DISABLED)
        elif msg_type == "progress":
          self.progress["value"] = data
        elif msg_type == "max_progress":
          self.progress["maximum"] = data
        elif msg_type == "done":
          success_count, total = data
          self.log(
              f"\n=== Operazione completata! Successi: {success_count}/{total} ==="
          )
          messagebox.showinfo(
              "Fatto", "La pulizia completa è terminata con successo!"
          )
          self.btn_load.config(state=tk.NORMAL)
          self.btn_load_dir.config(state=tk.NORMAL)
          self.btn_start.config(state=tk.NORMAL)
    except queue.Empty:
      pass
    self.root.after(100, self.process_queue)

  def load_files(self):
    file_paths = filedialog.askopenfilenames(
        title="Seleziona i file Opus",
        filetypes=[("File Opus", "*.opus"), ("Tutti i file", "*.*")],
    )
    if file_paths:
      self.files = list(file_paths)
      self.lbl_count.config(text=f"{len(self.files)} file selezionati")
      self.btn_start.config(state=tk.NORMAL)
      self.log(
          f"Caricati {len(self.files)} file. Pronti per la pulizia completa."
      )

  def load_directory(self):
    dir_path = filedialog.askdirectory(
        title="Seleziona la cartella con i file Opus"
    )
    if dir_path:
      self.files = [
          os.path.join(dir_path, f)
          for f in os.listdir(dir_path)
          if f.lower().endswith(".opus")
      ]
      if self.files:
        self.lbl_count.config(text=f"{len(self.files)} file selezionati")
        self.btn_start.config(state=tk.NORMAL)
        self.log(
            f"Trovati {len(self.files)} file Opus nella cartella. Pronti."
        )
      else:
        messagebox.showwarning(
            "Attenzione", "Nessun file .opus trovato nella cartella selezionata."
        )

  def start_cleaning_thread(self):
    if not self.files:
      return
    self.btn_load.config(state=tk.DISABLED)
    self.btn_load_dir.config(state=tk.DISABLED)
    self.btn_start.config(state=tk.DISABLED)
    threading.Thread(target=self.process_files, daemon=True).start()

  def process_files(self):
    total = len(self.files)
    self.queue.put(("max_progress", total))
    self.queue.put(("progress", 0))

    success_count = 0
    for i, file_path in enumerate(self.files):
      filename = os.path.basename(file_path)
      self.log(f"In elaborazione: {filename}...")

      dir_name = os.path.dirname(file_path)
      temp_file = os.path.join(
          dir_name, f"temp_{os.urandom(4).hex()}_{filename}"
      )

      # Comando FFmpeg: rimozione metadati globali + stream audio + azzeramento Output Gain
      cmd = [
          "ffmpeg",
          "-y",
          "-i",
          file_path,
          "-map_metadata",
          "-1",
          "-map_metadata:s:a",
          "-1",
          "-c:a",
          "copy",
          "-bsf:a",
          "opus_metadata=gain=0",
          temp_file,
      ]

      try:
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if result.returncode == 0:
          shutil.move(temp_file, file_path)
          self.log(f"  [OK] Metadati e Output Gain azzerati su {filename}")
          success_count += 1
        else:
          self.log(
              f"  [ERRORE] Impossibile elaborare {filename}:"
              f" {result.stderr.strip()}"
          )
          if os.path.exists(temp_file):
            os.remove(temp_file)
      except Exception as e:
        self.log(f"  [ERRORE CRITICO] {filename}: {str(e)}")
        if os.path.exists(temp_file):
          os.remove(temp_file)

      self.queue.put(("progress", i + 1))

    self.queue.put(("done", (success_count, total)))


if __name__ == "__main__":
  root = tk.Tk()
  app = FFmpegMetadataCleaner(root)
  root.mainloop()
