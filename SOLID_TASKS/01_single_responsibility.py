class Bird:
    def __init__(self,bird,bird_type):
        self.bird=bird
        self.bird_type=bird_type

    def flies(self):
        print(f"{self.bird_type} flies")

class BirdRepository:
    def saves(self,bird):
        print(f"{bird.bird} saved to the database")

class Logger:
    def info(self,message):
        print(f"[LOG] {message}")



# Object creation
kaalu = Bird("Kaalu", "Pigeon")

# Calling methods
kaalu.flies()

repository = BirdRepository()
repository.saves(kaalu)

logger = Logger()
logger.info("Kaalu saved")
