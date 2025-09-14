"""
工具类 - 文件大小格式化
提供文件大小格式化的辅助功能
"""

def format_size(size_bytes: int) -> str:
    """
    将字节大小格式化为易读的字符串

    Arg上：
        size_bytes: 字节大小

    Returns:
        格式化后的字符串，如 "1.5 KB", "2.3 MB" 等
    """
    if size_bytes == 0:
        return "0 bytes"

    size_names = ["bytes", "KB", "MB", "GB"]
    i = 0
    size = float(size_bytes)

    while size >= 1024 and i < len(size_names) - 1:
        size /= 1024
        i += 1

    return f"{size:.2f} {size_names[i]}"

def format_size_detailed(size_bytes: int) -> str:
    """
    提供详细的格式化信息，同时显示字节和易读格式

    Args:
         size_bytes: 字节大小

    Returns:
        格式化的字符串，如 "1024 bytes (1.00 KB)"
    """
    readable = format_size(size_bytes)
    return f"{size_bytes} bytes ({readable})"