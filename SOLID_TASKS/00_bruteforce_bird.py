class Bird:
    def __init__(self,bird):
        self.bird=bird

    def make_sound(self):
        if self.bird=="Pigeon":
            print("Pigeon make sound")

        elif self.bird=="Crow":
            print("Crow make sound")

    def fly(self):
        if self.bird=="Eagle":
            print("Eagle can fly")

    def save(self):
        print(f"Saved {self.bird} to the database")

    def logger(self,message):
        print(f"[LOG] {message}")


def main():
    pigeon=Bird("Pigeon")
    crow=Bird("Crow")
    eagle=Bird("Eagle")

    pigeon.make_sound()
    crow.make_sound()
    eagle.make_sound()

    pigeon.fly()
    crow.fly()
    eagle.fly()

    pigeon.save()
    crow.save()
    eagle.save()

    pigeon.logger("pegion saved")

if __name__=="__main__":
    main()