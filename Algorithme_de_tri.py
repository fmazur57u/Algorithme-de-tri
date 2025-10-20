from typing import List

# Examen 1 : Tri à Bulles (Bubble Sort)


def bubble_sort(list_to_sort: List[int]) -> List[int]:
    has_echange = 1
    while has_echange == 1:
        has_echange = 0
        for i in range(len(list_to_sort)):
            if i == len(list_to_sort) - 1:
                print("fin de la liste")
                if has_echange == 0:
                    return list_to_sort
            elif list_to_sort[i] > list_to_sort[i + 1]:
                has_echange = 1
                list_to_sort_copy = list_to_sort.copy()
                list_to_sort[i] = list_to_sort_copy[i + 1]
                list_to_sort[i + 1] = list_to_sort_copy[i]
            else:
                continue


list_to_sort = [5, 3, 8, 6, 2]

print(bubble_sort(list_to_sort))

# Examen 2 : Tri Rapide (Quick Sort)


def quick_sort(list_to_sort: List[int]) -> List[int]:
    if len(list_to_sort) <= 1:
        return list_to_sort
    pivot = list_to_sort[-1]
    petits = [number for number in list_to_sort[:-1] if number <= pivot]
    grands = [number for number in list_to_sort[:-1] if number > pivot]
    return quick_sort(petits) + [pivot] + quick_sort(grands)


print(quick_sort([7, 2, 8, 1, 5]))
