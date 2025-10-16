import cv2
import numpy as np
 
# Lendo a imagem em escala cinza
img = cv2.imread("Imagens/ruido.png", cv2.IMREAD_GRAYSCALE)

# Garantindo e convertendo a imagem para binaria
_, img_bin = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

# Carregando primeira imagem sem alteração
cv2.imshow("Sem abertura", img_bin)

# Carregando kernel que vai fazer as modificações
kernel = np.ones((3,3), np.uint8)

# Começando looping de realizar abertura e demonstrar 
img_dila = cv2.morphologyEx(img_bin, cv2.MORPH_OPEN, kernel, iterations=1)

cv2.imshow("Primeira abertura", img_dila)

img_dila = cv2.morphologyEx(img_bin, cv2.MORPH_OPEN, kernel, iterations=2)

cv2.imshow("Segunda abertura", img_dila)

img_dila = cv2.morphologyEx(img_bin, cv2.MORPH_OPEN, kernel, iterations=3)

cv2.imshow("Teceira abertura", img_dila)

img_dila = cv2.morphologyEx(img_bin, cv2.MORPH_OPEN, kernel, iterations=12)

cv2.imshow("Decima Segunda abertura", img_dila)

cv2.waitKey()