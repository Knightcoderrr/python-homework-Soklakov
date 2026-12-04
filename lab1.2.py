# TODO Найдите количество книг, которое можно разместить на дискете
disksize = 1.44 * 1024 * 1024
booksize = (100 * 50 * 25) * 4
bookscount = int(disksize // booksize)
print("Количество книг, помещающихся на дискету:", bookscount)
