import cv2
import numpy as np
from skimage.metrics import structural_similarity as ssim

def evaluate_steganography(orig_path, stego_path):
    img_orig = cv2.imread(orig_path)
    img_stego = cv2.imread(stego_path)
    
    if img_orig is None or img_stego is None:
        raise ValueError("Lỗi đường dẫn ảnh!")
    if img_orig.shape != img_stego.shape:
        raise ValueError("Kích thước ảnh không khớp!")

    # 1. Tính MSE
    mse = np.mean((img_orig.astype("float") - 
                   img_stego.astype("float")) ** 2)
    
    # 2. Tính PSNR (dB)
    if mse == 0:
        psnr = float('inf')
    else:
        psnr = 20 * np.log10(255.0 / np.sqrt(mse))
        
    # 3. Tính SSIM
    gray_orig = cv2.cvtColor(img_orig, cv2.COLOR_BGR2GRAY)
    gray_stego = cv2.cvtColor(img_stego, cv2.COLOR_BGR2GRAY)
    score_ssim, _ = ssim(gray_orig, gray_stego, full=True)
    
    print(f"MSE: {mse:.4f}")
    print(f"PSNR: {psnr:.4f} dB")
    print(f"SSIM: {score_ssim:.4f}")

evaluate_steganography("anhgoc.jpg", "anhstego.jpg")
