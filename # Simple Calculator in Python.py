# ================== HISTORY BOX ==================
history_label_frame = tk.Frame(scrollable_frame, bg="#121212")
history_label_frame.pack(fill="x", pady=5)

tk.Label(history_label_frame, text="History", font=("Arial", int(screen_height*0.035)),
         fg="white", bg="#121212").pack(side="left", padx=10)

def copy_history():
    root.clipboard_clear()
    root.clipboard_append(history_box.get("1.0", tk.END))
    root.update()
    
def clear_history():
    history_box.config(state='normal')
    history_box.delete("1.0", tk.END)
    history_box.config(state='disabled')

tk.Button(history_label_frame, text="Copy", font=("Arial", int(screen_height*0.025)),
          bg="#2196f3", fg="white", command=copy_history).pack(side="right", padx=5)
tk.Button(history_label_frame, text="Clear", font=("Arial", int(screen_height*0.025)),
          bg="#f44336", fg="white", command=clear_history).pack(side="right", padx=5)

history_box = scrolledtext.ScrolledText(scrollable_frame, width=40, height=10, font=("Arial", int(screen_height*0.025)),
                                        bg="#1e1e1e", fg="white", state='disabled')
history_box.pack(pady=5, fill="both", padx=20, expand=True)

