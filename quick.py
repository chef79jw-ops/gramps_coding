# A 'Quick Sort' algorithm is a complex sorting algorithm that also employs the divide and conquer
# stategy.It chooses an element to act as a pivot point. The algorithm repeatedly devides the array
# into two 'partitions' one containing values less than the pivot and one containing values higher
# than the pivot. Once the partitioning operation is completed the final pivot places everything into
# its correct order and a single sorted list
array = []# left blank here as this is being called into another script to run there
#print('Quick sort...\nArray :')
def quick_sort(array):
    if len(array)>1:
        pivot = int(len(array)-1)
        less = [] ; more = []
        for element in range(len(array)):
            value = array[element]
            if element!= pivot:
                if value < array[pivot]:
                    less.append(value)
                else:
                    more.append(value)
        quick_sort(less);quick_sort(more)
 #       print('\tLess: ',less, '\tPivot: ',array[pivot], '\tMore :',more)
        array[:] = less+[array[pivot]]+more
 #       print('\t\t...Merged:',array)
quick_sort(array)

