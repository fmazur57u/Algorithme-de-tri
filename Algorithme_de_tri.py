from typing import List
from random import randint

# Examen 1 : Tri à Bulles (Bubble Sort)


def bubble_sort(list_to_sort: List[int]) -> List[int]:
    has_echange = 1
    while has_echange == 1:
        has_echange = 0
        for i in range(len(list_to_sort)):
            if i == len(list_to_sort) - 1:
                if has_echange == 0:
                    return list_to_sort
            elif list_to_sort[i] > list_to_sort[i + 1]:
                has_echange = 1
                list_to_sort_copy = list_to_sort.copy()
                list_to_sort[i] = list_to_sort_copy[i + 1]
                list_to_sort[i + 1] = list_to_sort_copy[i]
            else:
                continue


print("=== Bubble Sort ===")
print(bubble_sort([5, 3, 8, 6, 2]))  # cas "mélangé"
print(bubble_sort([1, 2, 3, 4, 5]))  # cas "déjà trié"
print(bubble_sort([5, 4, 3, 2, 1]))

# Examen 2 : Tri Rapide (Quick Sort)


def quick_sort(list_to_sort: List[int]) -> List[int]:
    if len(list_to_sort) <= 1:
        return list_to_sort
    pivot = list_to_sort[-1]
    petits = [number for number in list_to_sort[:-1] if number <= pivot]
    grands = [number for number in list_to_sort[:-1] if number > pivot]
    return quick_sort(petits) + [pivot] + quick_sort(grands)


print("=== Quick Sort ===")
liste_random = [randint(1, 50) for _ in range(10)]
print("Liste aléatoire avant : ", liste_random)
print("Après Quick Sort     : ", quick_sort(liste_random))

liste_strings = ["banana", "apple", "cherry", "mango", "blueberry"]
print("Liste de chaînes avant : ", liste_strings)
print("Après Quick Sort       : ", quick_sort(liste_strings))


# Examen 3 : Tri par Insertion (Insertion Sort)
def insetion_sort(list_to_sort: List[int]) -> List[int]:

    for i in range(1, len(list_to_sort)):
        while list_to_sort[i] < list_to_sort[i - 1]:
            if i == 0:
                break
            list_to_sort[i], list_to_sort[i - 1] = (
                list_to_sort[i - 1],
                list_to_sort[i],
            )
            i -= 1
    return list_to_sort


print(insetion_sort([5, 3, 8, 6, 2]))  # mélange
print(insetion_sort([1, 2, 3, 5, 4]))  # presque trié
print(insetion_sort([3, 1, 2, 2, 5, 2]))
