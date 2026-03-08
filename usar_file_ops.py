from file_ops import copiar_archivo, eliminar_archivo

src = "/home/black/Documentos/Black.txt"
dst = "/home/black/Escritorio/copia_Black.txt"

# Copiar archivo
#resultado_copia = copiar_archivo(src, dst)
#print("Copia exitosa:", resultado_copia)

# Eliminar archivo copiado
resultado_eliminar = eliminar_archivo(dst)
print("Archivo eliminado:", resultado_eliminar)