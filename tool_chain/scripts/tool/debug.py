
debugging = 1

def enable_debugging():
    debugging = 1

def probe( var, debugging = 1, text = "test: " ):
    if debugging:
        print( text, var)
    