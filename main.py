from saveData import load
from AppController import AppController
from OnboardingController import OnboardingController
from views.OnboardingView import OnboardingView
import customtkinter as ctk


def launchApp(user):
    app = AppController(user)
    app.mainloop()

def launchOnboarding():
    root = ctk.CTk()
    root.geometry("700x650")
    root.title("StudentBudget - Setup")

    controller = OnboardingController()
    view = OnboardingView(root, controller)

    # when onboarding finishes, destroy this window and launch main app
    view.onComplete = lambda user: (root.destroy(), launchApp(user))

    root.mainloop()


user = load()

if user is None:
    launchOnboarding()
else:
    launchApp(user)