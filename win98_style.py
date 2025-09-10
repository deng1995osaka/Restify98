def apply_win98_style(button):
    """应用Windows 98风格到按钮"""
    button.configure(
        relief='raised',
        borderwidth=2,
        background='#c0c0c0',
        activebackground='#d4d0c8'
    )
    
    def on_enter(e):
        button['background'] = '#d4d0c8'
        
    def on_leave(e):
        button['background'] = '#c0c0c0'
        
    def on_press(e):
        button.configure(relief='sunken')
        
    def on_release(e):
        button.configure(relief='raised')
        
    button.bind('<Enter>', on_enter)
    button.bind('<Leave>', on_leave)
    button.bind('<Button-1>', on_press)
    button.bind('<ButtonRelease-1>', on_release) 