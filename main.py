import tkinter as tk
from datetime import datetime
import random
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

META_TICKET=500
VENDEDORES=["Ana","Carlos","Pedro","Maria","Joao","Lucas","Paula","Jose","Fernanda","Bruno","Claudia","Rafael"]
root=tk.Tk(); root.title("Dashboard Comercial"); root.geometry("1400x800")
relogio=tk.Label(root,font=("Segoe UI",20,"bold")); relogio.pack()
info=tk.Label(root,font=("Segoe UI",14)); info.pack()
fig=Figure(figsize=(10,4)); ax=fig.add_subplot(111)
canvas=FigureCanvasTkAgg(fig,master=root); canvas.get_tk_widget().pack(fill='both',expand=True)

def atualiza_relogio():
 relogio.config(text=datetime.now().strftime('%d/%m/%Y %H:%M:%S'))
 root.after(1000,atualiza_relogio)

def atualizar_dados():
 faturamento_dia=random.randint(80000,180000)
 faturamento_mes=random.randint(1800000,4500000)
 ticket=random.randint(350,650)
 info.config(text=f'Faturamento Dia: R$ {faturamento_dia:,} | Mes: R$ {faturamento_mes:,} | Ticket Medio: R$ {ticket}')
 vals=[random.randint(250,700) for _ in VENDEDORES]
 ax.clear(); ax.bar(VENDEDORES,vals,color=['green' if v>=META_TICKET else 'red' for v in vals])
 ax.axhline(META_TICKET,color='blue',linestyle='--')
 ax.set_title('Ticket Medio por Vendedor')
 canvas.draw()
 root.after(60000, atualizar_dados)

atualiza_relogio(); atualizar_dados(); root.mainloop()
