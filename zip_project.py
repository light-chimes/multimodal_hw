import shutil
import os

def zip_project():
    project_dir = "multimodal_hw_overleaf_project"
    output_filename = "multimodal_hw_overleaf_project"
    
    if not os.path.exists(project_dir):
        print(f"错误: 目录 {project_dir} 不存在。")
        return

    # shutil.make_archive 会自动添加 .zip 后缀
    print(f"正在将 {project_dir} 压缩为 {output_filename}.zip...")
    try:
        shutil.make_archive(output_filename, 'zip', project_dir)
        print(f"压缩成功: {output_filename}.zip")
    except Exception as e:
        print(f"压缩失败: {e}")

if __name__ == "__main__":
    zip_project()
