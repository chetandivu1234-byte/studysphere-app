# Android entry point. python-for-android always starts main.py, so this
# simply launches the app defined in app.py.
from app import EducationApp

if __name__ == '__main__':
    EducationApp().run()
