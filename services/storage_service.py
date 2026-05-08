import os
import shutil

class StorageService:
    @staticmethod
    def rename_folder(base_path, old_name, new_name):
        old_path = os.path.join(base_path, old_name)
        new_path = os.path.join(base_path, new_name)
        if os.path.exists(new_path):
            for file in os.listdir(old_path):
                shutil.move(os.path.join(old_path, file), os.path.join(new_path, file))
            shutil.rmtree(old_path)
        else:
            os.rename(old_path, new_path)

    @staticmethod
    def rename_file(folder_path, old_name, new_base_name):
        ext = os.path.splitext(old_name)[1]
        timestamp = old_name.split('_')[0]
        new_name = f"{timestamp}_{new_base_name}{ext}"
        os.rename(os.path.join(folder_path, old_name), os.path.join(folder_path, new_name))

    @staticmethod
    def move_file(base_path, current_folder, target_folder, file_name):
        src = os.path.join(base_path, current_folder, file_name)
        dst = os.path.join(base_path, target_folder, file_name)
        shutil.move(src, dst)

    @staticmethod
    def delete_resource(path, is_folder=False):
        if is_folder:
            shutil.rmtree(path)
        else:
            os.remove(path)