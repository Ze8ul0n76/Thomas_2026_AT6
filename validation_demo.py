from user_input_validator import UserInputValidator

# Create two instances of UserInputValidator.
validator1 = UserInputValidator()
validator2 = UserInputValidator()

# Define two lists containing valid and invalid values.
values1 = ["10", "-5", "hello", "20", "0", "3.5"]
values2 = ["7", "abc", "15", "-2", "0", "30"]

# Validate and display results for the first instance.
results1 = validator1.validate_positive_integers(values1)
print("Validator 1 results:", results1)
validator1.display_validation_message(results1)

# Validate and display results for the second instance.
results2 = validator2.validate_positive_integers(values2)
print("Validator 2 results:", results2)
validator2.display_validation_message(results2)