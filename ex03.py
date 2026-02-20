def do_twice(function):
   function()
   function()


def print_spam():
   print('спам')


do_twice(print_spam)

def right_justify(s):
    spaces = 60 - len(s)
    if spaces > 0:
        print(' ' * spaces + s)
    else:
        print(s)
       
