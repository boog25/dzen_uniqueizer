import subprocess
import os
import random
import string

def generate_random_name(length=10):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def uniqueize_video(input_path, output_folder):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    random_name = generate_random_name()
    output_path = os.path.join(output_folder, f"dzen_{random_name}.mp4")
    
    # Параметры уникализации:
    # 1. Смена частоты кадров (r=29.97)
    # 2. Легкий зум и кроп (crop)
    # 3. Изменение яркости и контрастности (eq)
    # 4. Изменение Pitch звука (rubberband/asetrate)
    # 5. Очистка метаданных (-map_metadata -1)
    
    zoom_val = random.uniform(1.01, 1.03)
    brightness = random.uniform(-0.02, 0.02)
    contrast = random.uniform(1.0, 1.05)
    
    cmd = [
        'ffmpeg', '-i', input_path,
        '-vf', f"scale=iw*{zoom_val}:-1,center_crop=iw/{zoom_val}:ih/{zoom_val},eq=brightness={brightness}:contrast={contrast},fps=30",
        '-af', "asetrate=44100*1.01,atempo=1/1.01", # Микро-изменение питча
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22',
        '-c:a', 'aac', '-b:a', '128k',
        '-map_metadata', '-1',
        output_path, '-y'
    ]
    
    print(f"--- Processing {input_path} ---")
    try:
        subprocess.run(cmd, check=True)
        print(f"✅ Success: {output_path}")
        return output_path
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        return None

if __name__ == "__main__":
    # Тестовый запуск
    input_dir = "/home/node/all_projects/YouTube_Shorts/raw_videos"
    output_dir = "/home/node/all_projects/DZEN_SCOUT/unique_videos"
    
    if os.path.exists(input_dir):
        for file in os.listdir(input_dir):
            if file.endswith((".mp4", ".mov")):
                uniqueize_video(os.path.join(input_dir, file), output_dir)
    else:
        print(f"Directory {input_dir} not found. Create it and put some videos there.")
