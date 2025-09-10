import tkinter as tk
from tkinter import ttk, font
import time
import sys
import os
import logging

# 设置日志目录
log_dir = os.path.expanduser('~/.cursor-tutor/20min')
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

log_path = os.path.join(log_dir, 'restify98.log')
logging.basicConfig(
    filename=log_path,
    level=logging.DEBUG,
    format='%(asctime)s - %(message)s'
)

# 添加调试信息
def show_error(e):
    print(f"错误: {str(e)}")  # 添加控制台输出
    import tkinter.messagebox as messagebox
    messagebox.showerror("错误", f"程序启动失败：\n{str(e)}")

def debug_print(msg):
    print(f"[DEBUG] {msg}", flush=True)
    logging.debug(msg)  # 同时写入日志文件

try:
    from screen_timer import ScreenTimer
except Exception as e:
    show_error(e)
    sys.exit(1)

class MainApp:
    def __init__(self):
        try:
            debug_print("启动应用...")
            self.root = tk.Tk()
            
            # 直接使用 Press Start 2P 字体
            self.pixel_font = ('Press Start 2P', 14)
            debug_print("字体设置完成")
            
            # 初始化窗口原始几何属性
            self.original_geometry = None
            
            self.setup_main_window()
            
            # 初始化计时器
            debug_print("初始化计时器...")
            self.screen_timer = ScreenTimer(self.show_rest_screen)
            
            # 确保窗口显示在最前面
            self.root.lift()
            self.root.attributes('-topmost', True)
            self.root.after_idle(self.root.attributes, '-topmost', False)
            
            # 在 Mac 上特别处理，确保窗口显示
            if sys.platform == 'darwin':
                os.system('''/usr/bin/osascript -e 'tell app "Finder" to set frontmost of process "Python" to true' ''')
                
        except Exception as e:
            show_error(e)
            sys.exit(1)
        
    def setup_main_window(self):
        # 设置窗口标题和大小
        self.root.title("～★ピコピコ☆ブレイク★～")
        self.root.geometry("300x150")
        self.root.resizable(False, False)
        
        # 设置Windows 98风格，使用蓝色背景
        main_frame = tk.Frame(
            self.root, 
            bg='#000080',  # Windows 98 蓝色
            relief='raised',
            bd=1
        )
        main_frame.pack(fill='both', expand=True)
        
        # 创建时间显示标签，居中显示
        self.time_label = tk.Label(
            main_frame,
            text="ETA:20分00秒",
            font=('Press Start 2P', 18),  # 使用更大的字号
            bg='#000080',
            fg='white',
        )
        self.time_label.pack(expand=True)
        
        # 创建状态栏，居中显示
        status_frame = tk.Frame(main_frame, relief='sunken', bd=1, bg='#c0c0c0')
        status_frame.pack(fill='x', side='bottom', pady=(10, 2))
        
        status_label = tk.Label(
            status_frame,
            text="☆★ただいま絶好調に作動中★☆",
            font=('Press Start 2P', 12),  # 使用较小的字号
            bg='#c0c0c0',
            width=40
        )
        status_label.pack(expand=True)
        
        # 设置窗口位置在屏幕中央
        self.center_window()
        
    def center_window(self):
        # 获取屏幕尺寸
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # 计算窗口位置
        x = (screen_width - 300) // 2
        y = (screen_height - 150) // 2
        
        # 设置窗口位置
        self.root.geometry(f"300x150+{x}+{y}")
        
    def show_rest_screen(self):
        debug_print("开始显示休息屏幕...")
        try:
            # 停止主计时器
            debug_print("停止主计时器")
            self.screen_timer.stop()
            
            # 记录初始状态
            debug_print(f"当前窗口几何信息: {self.root.geometry()}")
            debug_print(f"当前窗口背景颜色: {self.root.cget('bg')}")
            
            # 隐藏主窗口内容
            debug_print("隐藏主窗口组件")
            self.main_frame = self.root.winfo_children()[0]
            self.main_frame.pack_forget()
            
            # 保存窗口原始状态
            debug_print("保存窗口原始状态")
            self.original_geometry = self.root.geometry()
            debug_print(f"保存的几何信息: {self.original_geometry}")
            
            # 设置全屏
            debug_print("设置全屏黑色背景")
            self.root.attributes('-fullscreen', True)  # 使用 fullscreen 属性
            self.root.configure(bg='black')
            self.root.attributes('-topmost', True)
            
            # 记录全屏状态
            debug_print(f"全屏后窗口几何信息: {self.root.geometry()}")
            debug_print(f"全屏后背景颜色: {self.root.cget('bg')}")
            
            # 强制更新窗口
            self.root.update()
            
            # 创建倒计时标签
            debug_print("创建休息屏幕界面元素")
            self.rest_label = tk.Label(
                self.root,
                text="60",
                font=('Press Start 2P', 48),
                fg='white',
                bg='black'
            )
            self.rest_label.pack(expand=True)
            
            # 创建中止按钮（使用 Label 代替 Button）
            self.abort_button = tk.Label(
                self.root,
                text="STOP",
                font=('Press Start 2P', 14),
                bg='black',  # 黑色背景
                fg='#00ff00',  # 亮绿色文字
                padx=20,
                pady=10,
                cursor='hand2',  # 鼠标悬停时显示手型光标
                highlightthickness=2,
                highlightbackground='#00ff00',  # 亮绿色边框
                highlightcolor='#00ff00'
            )
            
            self.abort_button.pack(side='bottom', pady=20)
            
            # 修改悬停效果
            def on_enter(e):
                # 只改变边框颜色
                self.abort_button.config(
                    highlightbackground='#00ff33',
                    highlightcolor='#00ff33'
                )
            
            def on_leave(e):
                # 恢复原始边框颜色
                self.abort_button.config(
                    highlightbackground='#00ff00',
                    highlightcolor='#00ff00'
                )
                
            def on_click(e):
                self.finish_rest()
            
            # 绑定鼠标事件
            self.abort_button.bind('<Enter>', on_enter)
            self.abort_button.bind('<Leave>', on_leave)
            self.abort_button.bind('<Button-1>', on_click)  # 点击事件
            
            # 再次强制更新窗口
            self.root.update()
            debug_print(f"界面元素创建后窗口几何信息: {self.root.geometry()}")
            
            # 开始休息倒计时
            debug_print("开始休息倒计时")
            self.rest_remaining = 60
            self.update_rest_countdown()
            
        except Exception as e:
            logging.error(f"显示休息屏幕时发生错误: {e}")
            self.finish_rest()
            
    def update_rest_countdown(self):
        if self.rest_remaining > 0:
            self.rest_label.config(text=str(self.rest_remaining))
            self.rest_remaining -= 1
            self.root.after(1000, self.update_rest_countdown)
        else:
            self.finish_rest()
            
    def finish_rest(self):
        try:
            debug_print("结束休息模式...")
            
            # 退出全屏
            self.root.attributes('-fullscreen', False)
            
            # 恢复原始窗口状态
            self.root.geometry(self.original_geometry)
            
            # 移除休息界面元素
            if hasattr(self, 'rest_label'):
                self.rest_label.destroy()
            if hasattr(self, 'abort_button'):
                self.abort_button.destroy()
            
            # 恢复主界面
            self.main_frame.pack(fill='both', expand=True)
            
            # 重置并重启计时器
            self.screen_timer.reset()
            self.screen_timer.start(self.root)  # 传入 root 窗口
            
            debug_print("休息模式结束，恢复正常显示")
            
        except Exception as e:
            logging.error(f"休息模式恢复时发生错误: {e}")
        
    def update_display(self):
        remaining = self.screen_timer.get_remaining_time()
        minutes = remaining // 60
        seconds = remaining % 60
        self.time_label.config(
            text=f"ETA:{minutes:02d}\'{seconds:02d}\""

            
        )
        self.root.after(1000, self.update_display)
        
    def run(self):
        debug_print("开始运行计时器...")
        self.screen_timer.start(self.root)  # 传入 root 窗口
        self.update_display()
        self.root.mainloop()

    def start_move(self, event):
        self.x = event.x
        self.y = event.y

    def on_move(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")

if __name__ == "__main__":
    try:
        app = MainApp()
        app.run()
    except Exception as e:
        show_error(e)
        sys.exit(1) 