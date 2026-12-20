lst = [10, 20, 30]
tpl = (10, 20, 30)

lst[0] = 100
tpl[0] = 100

#tuples are immutable,so it will throw error as TypeError while appending the elements.
#list element will get updated as it is mutable.