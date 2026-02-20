def do_twice(function):
   function()
   function()


def print_spam():
   print('спам')


do_twice(print_spam)
