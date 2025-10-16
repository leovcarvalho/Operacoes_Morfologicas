import cv2
import numpy as np
 
# Lendo a imagem em escala cinza
img = cv2.imread("Imagens/numero.png", cv2.IMREAD_GRAYSCALE)

# Garantindo e convertendo a imagem para binaria
_, img_bin = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

# Carregando primeira imagem sem alteração
cv2.imshow("Sem dilatação", img_bin)

# Carregando kernel que vai fazer as modificações
kernel = np.ones((3,3), np.uint8)

# Começando looping de realizar dilatação e demonstrar 
img_dila = cv2.dilate(img_bin, kernel, iterations=1)

cv2.imshow("Primeira dilatação", img_dila)

img_dila = cv2.dilate(img_bin, kernel, iterations=2)

cv2.imshow("Segunda dilatação", img_dila)

img_dila = cv2.dilate(img_bin, kernel, iterations=3)

cv2.imshow("Teceira dilatação", img_dila)

img_dila = cv2.dilate(img_bin, kernel, iterations=12)

cv2.imshow("Decima Segunda dilatação", img_dila)

cv2.waitKey()