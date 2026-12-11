from singleton_config_manager import FileBasedConfigurationManager


def main():
    # 1. Get the first Configuration Manager instance
    config1 = FileBasedConfigurationManager.get_instance()

    # 2. Store configuration values
    config1.set_configuration("app.name", "MyApplication")
    config1.set_configuration("max.connections", "100")
    config1.set_configuration("timeout", "30.5")
    config1.set_configuration("database.url", "localhost:5432")
    config1.set_configuration("debug", "true")

    # 3. Read configuration values
    print("App Name:", config1.get_configuration("app.name"))
    print("Max Connections:",config1.get_configuration("max.connections", int))
    print("Timeout:",config1.get_configuration("timeout", float))

    # 4. Get the Singleton instance again
    config2 = FileBasedConfigurationManager.get_instance()

    # 5. Verify both are the same object
    print("\nSame instance:", config1 is config2)

    # 6. Remove timeout
    config1.remove_configuration("timeout")

    print("\nTimeout after removal:",config1.get_configuration("timeout"))

    # 7. Clear all configurations
    config1.clear()

    print("\nApp Name after clear:",config1.get_configuration("app.name"))

    # 8. Reset the Singleton
    FileBasedConfigurationManager.reset_instance()

    # 9. Get a new Configuration Manager
    config3 = FileBasedConfigurationManager.get_instance()

    # 10. Check whether old and new objects are same
    print("\nNew instance after reset:", config1 is config3)




    # TODO 1:
    # Get the first Configuration Manager instance.
    
    
    # print(config1 is config2)

    


    
    


    # TODO 2:
    # Store configuration values.
    #
    # config1.set_configuration("app.name", "MyApplication")
    # config1.set_configuration("max.connections", 100)
    # config1.set_configuration("timeout", 30.5)
    
    # TODO 3:
    # Read the configuration values.
    #
    # print("App Name:", ...)
    # print("Max Connections:", ...)
    # print("Timeout:", ...)

    # TODO 4:
    # Get the Singleton instance again.
    # config2 = None

    # TODO 5:
    # Verify that config1 and config2 are the same object.
    #
    # print("Same instance:", ...)

    # TODO 6:
    # Remove the timeout configuration.
    #
    # config1.remove_configuration("timeout")
    # print("Timeout after removal:", ...)

    # TODO 7:
    # Clear all configurations.
    #
    # config1.clear()
    # print("App Name after clear:", ...)

    # TODO 8:
    # Reset the Singleton.
    #
    # FileBasedConfigurationManager.reset_instance()

    # TODO 9:
    # Get the Configuration Manager again.
    config3 = None

    # TODO 10:
    # Verify that config1 and config3 are different objects.
    #
    # print("New instance after reset:", ...)


if __name__ == "__main__":
    main()