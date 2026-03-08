import shutil
import os

def copiar_archivo(src, dst):
    shutil.copy(src, dst)
    return os.path.exists(dst)

def eliminar_archivo(path):
    if os.path.exists(path):
        os.remove(path)
        return True
    return False
