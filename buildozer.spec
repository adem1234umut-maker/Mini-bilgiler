[app]

# (str) Title of your application
title = Mini-Bilgiler

# (str) Package name
package.name = minibilgiler

# (str) Package domain; replace with your own domain before publishing
package.domain = org.minibilgiler

# (str) Source code directory
source.dir = .

# (list) Source files to include
source.include_exts = py,png,jpg,jpeg,webp,kv,atlas

# (list) Application requirements
requirements = python3,kivy==2.3.1,plyer

# (str) Application version
version = 1.0.0

# (str) Supported orientation
orientation = portrait

# (bool) Display full screen
fullscreen = 0

# (str) Android permissions
android.permissions = INTERNET

# (int) Android API used to compile the application
android.api = 35

# (int) Minimum supported Android API
android.minapi = 23

# (str) Android architectures
android.archs = arm64-v8a

# (bool) Accept Android SDK licenses automatically
android.accept_sdk_license = True

# (bool) Use AndroidX
android.enable_androidx = True

# (str) Bootstrap
p4a.bootstrap = sdl2

[buildozer]

# (int) Log level
log_level = 2

# (bool) Warn when running as root
warn_on_root = 1
