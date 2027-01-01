"""추론 시험용 입력 이미지를 직접 그린다 (구 2개, 회색 배경, 저작권 문제 없음)."""
import numpy as np
from PIL import Image

SIZE = 512
ys, xs = np.mgrid[0:SIZE, 0:SIZE]
x = (xs - SIZE / 2) / (SIZE / 2)
y = (SIZE / 2 - ys) / (SIZE / 2)

image = np.full((SIZE, SIZE, 3), 0.5)
depth = np.full((SIZE, SIZE), -np.inf)
light = np.array([-0.5, 0.6, 0.62])
light /= np.linalg.norm(light)

for cy, radius, color in ((-0.3, 0.55, (0.85, 0.35, 0.25)), (0.45, 0.38, (0.25, 0.5, 0.85))):
    inside = x**2 + (y - cy) ** 2 < radius**2
    z = np.sqrt(np.clip(radius**2 - x**2 - (y - cy) ** 2, 0, None))
    front = inside & (z > depth)
    normal = np.stack([x, y - cy, z], axis=-1) / radius
    shade = 0.25 + 0.75 * np.clip(normal @ light, 0, 1)
    image[front] = shade[front, None] * np.array(color)
    depth[front] = z[front]

Image.fromarray((image * 255).round().astype(np.uint8)).save("examples/sample_input.png")
