from vpython import *

import os
import shutil
import subprocess
import tkinter as tk
import webbrowser

# 1. Get screen dimensions
root = tk.Tk()
screen_w = root.winfo_screenwidth()
screen_h = root.winfo_screenheight()
root.destroy()

# 2. Launch Chrome/Edge cleanly without a fresh-profile wizard
browser_path = (
    shutil.which("chrome")
    or shutil.which("msedge")
    or shutil.which("google-chrome")
   
)

class AppWindowBrowser:
    def open(self, url, new=0, autoraise=True):
        subprocess.Popen([browser_path, f"--app={url}", "--start-fullscreen"])
        return True

if browser_path and os.path.exists(browser_path):
    webbrowser.register("app_window", None, AppWindowBrowser(), preferred=True)
def projectile_calculator(angle, velocity):
    scene.width = 1920
    scene.height = 1080
    scene.append_to_caption("""
<style>
  html, body {
    margin: 0 !important;
    padding: 0 !important;
    width: 100vw !important;
    height: 100vh !important;
    overflow: hidden !important;
    background: black !important;
  }
  #glowscript, .glowscript, .glowscript > div, canvas {
    position: fixed !important;
    top: 0 !important;
    left: 0 !important;
    width: 100vw !important;
    height: 100vh !important;
    max-width: 100vw !important;
    max-height: 100vh !important;
    margin: 0 !important;
    padding: 0 !important;
  }
</style>
""")
    
    ground = box(pos=vector(0, 0, 0), size=vector(1000, 1, 10), color=color.green)

    ball = sphere(pos=vector(0, 1, 0), radius=0.5, color=color.red, make_trail=True)
    u = vector(velocity*cos(radians(angle)), velocity*sin(radians(angle)), 0)
    a = vector(0,-9.81,0)
    dt = 0.01
    t = 0
    range_of_motion = vector(0,0,0)

    while ball.pos.y >= 0:
        rate(100)
        t+=dt
        range_of_motion.y = u.y*t+0.5*a.y*t**2
        range_of_motion.x = u.x*t+0.5*a.x*t**2
        
        ball.pos = range_of_motion
   
    highest_height = abs((u.y**2)/(2*a.y))
    print("The time of flight is "+str(round(t, 2)))
    print("The maximum height is "+str(round(highest_height, 2)))
    print("The range of motion is "+str(round(range_of_motion.x, 2)))
    
   



while True:
    rate(10)





