import os
import sys
import subprocess

def is_local():
    """Mendeteksi apakah environment berjalan di lokal atau di cloud (Colab/Kaggle)."""
    if 'google.colab' in sys.modules or os.path.exists('/content'):
        return False
    if 'KAGGLE_KERNEL_RUN_TYPE' in os.environ:
        return False
    return True

def init_env():
    """Inisialisasi environment sebelum memuat library AI."""
    if is_local():
        print("💻 Mendeteksi environment Lokal...")
        
        # 1. Pindahkan Cache Hugging Face ke Drive D
        cache_path = r"D:\HF_Cache"
        os.environ["HF_HOME"] = cache_path
        os.makedirs(cache_path, exist_ok=True)
        print(f"✅ Hugging Face Cache dipindahkan ke: {cache_path}")
        
        # 2. Cek dan Instalasi PyTorch CUDA
        try:
            import torch
            if torch.cuda.is_available():
                print(f"✅ PyTorch dengan CUDA sudah siap.")
            else:
                print("⚠️ PyTorch terinstal tetapi TANPA dukungan CUDA!")
        except ImportError:
            print("⚙️ Menginstal PyTorch versi CUDA otomatis (Mohon tunggu, progress akan muncul)...")
            process = subprocess.Popen(
                [sys.executable, "-m", "pip", "install", "torch", "torchvision", "--index-url", "https://download.pytorch.org/whl/cu124", "--progress-bar", "on"],
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1
            )
            for line in process.stdout:
                print(line, end='', flush=True)
            process.wait()
            if process.returncode != 0:
                raise subprocess.CalledProcessError(process.returncode, process.args)
            
        # 3. Instal sisanya dari requirements.txt
        print("⚙️ Mengecek/Menginstal dependensi lainnya dari requirements.txt...")
        process = subprocess.Popen(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt", "--progress-bar", "on"],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1
        )
        for line in process.stdout:
            print(line, end='', flush=True)
        process.wait()
        if process.returncode != 0:
            raise subprocess.CalledProcessError(process.returncode, process.args)
        print("✅ Semua dependensi lokal siap.")
            
    else:
        print("☁️ Mendeteksi environment Cloud (Colab/Kaggle)...")
        print("⚙️ Menginstal dependensi di Cloud...")
        process = subprocess.Popen(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt", "--progress-bar", "on"],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1
        )
        for line in process.stdout:
            print(line, end='', flush=True)
        process.wait()
        print("✅ Semua dependensi cloud siap.")

if __name__ == "__main__":
    init_env()
