from PIL import Image, ImageDraw

def create_mac_icon():
    # 创建基础图像
    size = 512
    img = Image.new('RGB', (size, size), color='white')
    draw = ImageDraw.Draw(img)
    
    # 画一个简单的时钟图案
    margin = size // 8
    draw.ellipse([margin, margin, size-margin, size-margin], outline='black', width=size//32)
    
    # 画指针
    center = size // 2
    # 分针
    draw.line([center, center, center, margin*2], fill='black', width=size//32)
    # 时针
    draw.line([center, center, size-margin*2, center], fill='black', width=size//32)
    
    # 保存为不同尺寸的图标
    icon_sizes = [16, 32, 64, 128, 256, 512]
    icons = []
    
    for icon_size in icon_sizes:
        resized = img.resize((icon_size, icon_size), Image.Resampling.LANCZOS)
        icons.append(resized)
    
    # 保存为 icns 文件
    img.save('app_icon.png', 'PNG')
    
    try:
        import iconutil
        import os
        
        # 创建 iconset 目录
        if not os.path.exists('app.iconset'):
            os.makedirs('app.iconset')
            
        # 保存不同尺寸的图标
        for size, icon in zip(icon_sizes, icons):
            icon.save(f'app.iconset/icon_{size}x{size}.png')
            if size < 512:  # 对于 Retina 显示器
                icon.save(f'app.iconset/icon_{size//2}x{size//2}@2x.png')
                
        # 使用 iconutil 转换为 icns
        os.system('iconutil -c icns app.iconset')
        
        # 清理临时文件
        os.system('rm -rf app.iconset')
        
    except ImportError:
        print("无法创建 .icns 文件，将使用 .png 文件替代")

if __name__ == "__main__":
    create_mac_icon() 