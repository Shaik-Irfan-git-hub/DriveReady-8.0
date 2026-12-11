class Developer:
    def work(self):
        print("developer is coding")

class Designer:
    def work(self):
        print("Designer is designing")

class TechLead(Designer,Developer):
    pass


def main():
    lead = TechLead()

    lead.work()

    print(TechLead.mro())


if __name__ == "__main__":
    main()