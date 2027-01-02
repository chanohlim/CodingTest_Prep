def solution(arr1, arr2):

    i1, i2 = 0, 0
    sorted_list = []

    while i1 < len(arr1) and i2 < len(arr2):

        if arr1[i1] < arr2[i2]:
            sorted_list.append(arr1[i1])
            i1 += 1
        else:
            sorted_list.append(arr2[i2])
            i2 += 1


    sorted_list.extend(arr1[i1:])
    sorted_list.extend(arr2[i2:])
    return sorted_list


arr1 = [1,2,3]
arr2 = [4,5,6]

print(solution(arr1, arr2))
