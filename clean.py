import os
import shutil

def clean():
    # 要删除的目录
    dirs_to_remove = [
        'build',
        'dist',
        '__pycache__',
        'app.iconset',
        '*.egg-info',
        '*.dist-info'
    ]
    
    # 要删除的文件
    files_to_remove = [
        '*.pyc',
        'app_icon.*'
    ]
    
    # 删除目录
    for dir_pattern in dirs_to_remove:
        for item in os.listdir('.'):
            if (item.endswith('.egg-info') or 
                item.endswith('.dist-info') or 
                item == dir_pattern):
                try:
                    shutil.rmtree(item)
                    print(f"已删除目录: {item}")
                except Exception as e:
                    print(f"删除 {item} 时出错: {e}")
    
    # 删除文件
    for file_pattern in files_to_remove:
        os.system(f"rm -f {file_pattern}")
        print(f"已删除匹配 {file_pattern} 的文件")

if __name__ == "__main__":
    clean() 