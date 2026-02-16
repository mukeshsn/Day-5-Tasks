class UpdateManager:
    def update(self):
        pass
class ManualUpdate(UpdateManager):
    def update(self):
        print("Manual update applied")
class AutoUpdate(UpdateManager):
    def update(self):
        print("Automatic update applied")
AutoUpdate().update()
