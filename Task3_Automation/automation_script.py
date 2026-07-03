# Handle file-related errors gracefully
try:

    # Get the source and destination file names from the user
    before_email_addresses = str(input("Enter the Name of File the Data is Fetched from : "))
    after_email_addresses = str(input("Enter the Name of File the Data is Transferred to : "))

    # Open the source file in read mode
    with open(file=f"{before_email_addresses}.txt", mode="r") as file:

        # List to store email records
        read_email = []

        # Read all lines from the file
        lines = file.readlines()

        # Check if the file is empty
        if not lines:
            print("File is Empty\nProgram is Exiting...")
            exit()

        else:
            # Remove newline characters and split each record by commas
            for line in lines:
                read_email.append(line.strip().split(","))

            # Open the destination file in write mode
            with open(file=f"{after_email_addresses}.txt", mode="w") as file:

                # List to store formatted records before writing
                write_email = []

                # Convert each list back into a comma-separated string
                for data in read_email:
                    write_email.append(",".join(data) + "\n")

                # Write all records to the destination file
                file.writelines(write_email)

# Handle the case where the destination file already exists
except FileExistsError as e:
    print(f"2.Error : {e}")

# Handle the case where the source file cannot be found
except FileNotFoundError as e:
    print(f"3.Error : {e}")

# Handle any unexpected errors
except Exception as e:
    print(f"1.Error : {e}")