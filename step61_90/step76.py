import os
import shutil
from datetime import datetime

UPLOAD_DIR = "uploads"

def create_upload_dir():
    if not os.path.exists(UPLOAD_DIR):
        os.makedirs(UPLOAD_DIR)

def save_file(source_path):
    if not os.path.exists(source_path):
        print("파일이 존재하지 않습니다.")
        return

    filename = os.path.basename(source_path)
    name, ext = os.path.splitext(filename)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    new_filename = f"{name}_{timestamp}{ext}"

    destination = os.path.join(UPLOAD_DIR, new_filename)

    shutil.copy(source_path, destination)

    print("파일 저장 완료")
    print("저장 경로:", destination)

def main():
    create_upload_dir()

    # 테스트용 파일 경로 (여기만 수정)
    test_file = "jwy.jpg"

    save_file(test_file)

if __name__ == "__main__":
    main()