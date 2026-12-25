"""В Python написать генератор batch_generator(iterable, size), который 
разбивает список на подсписки заданного размера (лениво)"""
def batch_generator(iterable, size):
    """Генератор, который разбивает список на подсписки заданного размера."""
    for i in range(0, len(iterable), size):
        yield iterable[i:i + size]

batches = batch_generator([1, 2, 3, 4, 5, 6, 7, 8, 9], 3) #размерность и сам список
for batch in batches:
    print(batch)
    