->exceptions
    errors occur during program while running
    eg:1/0 we get zeroDivisionerrorException
    we handle these exceptions to overcome program breakgae
    we use try: except
    syntax:
        try:

        except Exception as e:
    note:
         to handle exception specifcally, intally do Exception as e, and identify exception type, then change the Exception with that specfic Exception name
         use type(e).__name__ to find type of exception(name)   