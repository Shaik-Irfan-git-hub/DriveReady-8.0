class Processor:
    def __init__(self,brand):
        self.brand=brand
    def process(self):
        print(f"{self.brand} processor is processing")

class Memory:
    def __init__(self,size):
        self.size=size
    def load(self):
        print(f"{self.size} memory is loading data")

class Computer:
    def __init__(self,name,processor,memory):
        self.name=name
        self.processor=processor
        self.memory=memory

    def start(self):
        self.processor.process()
        self.memory.load()
        print(f"{self.name} started successfully")

def main():
    processor = Processor("Intel i7")
    memory = Memory(16)

    computer = Computer("My PC", processor, memory)

    computer.start()


if __name__ == "__main__":
    main()