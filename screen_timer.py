import time
import logging

def debug_print(msg):
    print(f"[DEBUG] {msg}", flush=True)
    logging.debug(msg)

class ScreenTimer:
    def __init__(self, callback):
        self.callback = callback
        self.running = False
        self.interval = 1200  # 20分钟 = 20 * 60 秒
        self.start_time = None
        self.root = None
        
    def start(self, root=None):
        if not self.running:
            debug_print("启动计时器...")
            self.running = True
            self.start_time = time.time()
            self.root = root
            self._check_timer()
        
    def _check_timer(self):
        if not self.running:
            return
            
        current_time = time.time()
        elapsed = current_time - self.start_time
        
        if elapsed >= self.interval:
            debug_print("时间到，触发休息屏幕")
            self.callback()
            self.running = False
        else:
            # 每秒检查一次
            self.root.after(1000, self._check_timer)
                
    def get_remaining_time(self):
        if not self.running or not self.start_time:
            return self.interval
        elapsed = time.time() - self.start_time
        remaining = self.interval - int(elapsed)
        return max(0, remaining)
        
    def reset(self):
        debug_print("重置计时器")
        self.start_time = time.time()
        self.running = True
        if self.root:
            self._check_timer()  # 重新开始检查
        
    def stop(self):
        debug_print("停止计时器")
        self.running = False