import os
import shutil

src = "dataset/health"
dst = "dataset/health_fixed"

os.makedirs(os.path.join(dst, "Healthy"), exist_ok=True)
os.makedirs(os.path.join(dst, "Diseased"), exist_ok=True)


# Move Healthy images
healthy_src = os.path.join(src, "Healthy")

for plant in os.listdir(healthy_src):
    plant_path = os.path.join(healthy_src, plant)

    for img in os.listdir(plant_path):
        shutil.copy(
            os.path.join(plant_path, img),
            os.path.join(dst, "Healthy", img)
        )


# Move Diseased images
diseased_src = os.path.join(src, "Diseased")

for disease in os.listdir(diseased_src):
    disease_path = os.path.join(diseased_src, disease)

    for img in os.listdir(disease_path):
        shutil.copy(
            os.path.join(disease_path, img),
            os.path.join(dst, "Diseased", img)
        )

print("Dataset fixed!")