from django.contrib import admin
from .models import ClienteGlobal, Pedido

# ====== CLIENTE ======
admin.site.register(ClienteGlobal)

# ====== PEDIDO ======
admin.site.register(Pedido)
