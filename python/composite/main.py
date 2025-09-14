"""
主程序入口
演示组合模式的使用
"""
from composite.components.directory import Directory
from composite.components.file import File
from composite.utils.size_formatter import format_size_detailed


def create_sample_file_system():
    """
    创建示例文件系统结构

    Returns:
         配置好的根目录对象
    """
    # 创建文件
    file1 = File("document.txt", 1500)
    file2 = File("image.jpg", 2500)
    file3 = File("video.mp4", 10240)
    file4 = File("readme.md", 500)
    file5 = File("script.py", 3000)
    file6 = File("config.json", 800)

    # 创建文件夹
    root_dir = Directory("Root")
    document_dir = Directory("Document")
    images_dir = Directory("Images")
    video_dir = Directory("Videos")
    code_dir = Directory("Code")
    config_dir = Directory("Config")

    # 构建树形结构
    root_dir.add(document_dir)
    root_dir.add(images_dir)
    root_dir.add(video_dir)
    root_dir.add(config_dir)

    # 向文件夹添加文件
    document_dir.add(file1)
    document_dir.add(file4)
    document_dir.add(code_dir)

    images_dir.add(file2)

    video_dir.add(file3)

    code_dir.add(file5)

    config_dir.add(file6)

    return root_dir


def main():
    """主函数，演示组合模式的使用"""
    print("=" * 50)
    print("组合模式(Composite Pattern) Demo - 文件系统模拟")
    print("=" * 50)

    # 创建文件系统
    root_dir = create_sample_file_system()

    # 显示整个文件系统结构
    print("\n📂 文件系统结构:")
    print("-" * 30)
    root_dir.display()

    # 计算并显示总大小
    total_size = root_dir.get_size()
    print(f"\n📊 根目录总大小: {format_size_detailed(total_size)}")

    # 显示特定文件夹的内容
    print("\n📁 Documents文件夹详细内容:")
    print("-" * 40)
    documents = root_dir.get_children()[0]  # 获取第一个子文件夹（Documents）
    if isinstance(documents, Directory):
        documents.display(1)
        print(f"📊 Documents文件夹大小: {format_size_detailed(documents.get_size())}")

    # 演示统一处理接口
    print("\n🎯 演示统一处理接口:")
    print("-" * 30)
    components = [root_dir, root_dir.get_children()[0], root_dir.get_children()[0].get_children()[0]]

    for i, component in enumerate(components, 1):
        print(f"{i}. {component.__class__.__name__}:")
        print(f"   名称: {getattr(component, 'name', 'N/A')}")
        print(f"   大小: {format_size_detailed(component.get_size())}")
        print()

if __name__ == "__main__":
    main()