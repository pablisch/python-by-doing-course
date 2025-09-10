class MyCustomError(TypeError):
    pass

# raise MyCustomError("Shit happens.")

# Above, MyCustomError extends TypeError - pass does nothing but some code is required there - the calling of this error is commented as the more important example below would be unreachable if the error was raised.

# NOTE that TypeError receives a message as an argument but there is no need to manage this is nothing has changed in the implementation of the new custom error.

class MyCustomErrorWithCode(TypeError):
    def __init__(self, message, status_code):
        super().__init__(message)
        self.status_code = status_code

# raise MyCustomErrorWithCode("Shit happens.", 500)

# Above, a code has been added so now we must handle both the expected message (passed to the super class init method and the additional status_code argument.

class MyCustomErrorWithReportedCode(TypeError):
    def __init__(self, message, status_code):
        super().__init__(f"{message}.. and in this case it smelled like {status_code}.")
        self.status_code = status_code

raise MyCustomErrorWithReportedCode("Shit happens.", 500) # => MyCustomErrorWithReportedCode: Shit happens... and in this case it smelled like 500.

# Above, the reporting is improved by adapting the message to return the dynamic status code.