'''lists[] - ordered, changeable, we can use(.append, .remove,
 .pop(index),del list[index],.clear,.copy,.index[0],.reverse(list),
  .sort() # ascending, .sort(reverse=True) #descending)'''

#slicing [start:end:step] (end = n+1)

'''tuple()- ordered, non-changeable, tup =list(tup1), 
to modify 1st change tuple to list modify then convert again, 
'item1' in tuple(#true),del tuple'''

''' set {} - unordered, un-indexed and unmodifiable, but we can add new items to the set.
 Duplicate members are not allowed.'''

'''dict{} - unorderd,changeable,modifiable,No duplicate members.'''

bro = ('amaan','Zaid','Ajju')
sis = ('anam',)

siblings= bro + sis
no_of_sib = len(siblings)
print(no_of_sib)
fam = list(bro)
fam[0] = 'Abba'
tup = tuple(fam)
print(tup)

# syntax
tpl1 = ('item1', 'item2', 'item3')
tpl2 = ('item4', 'item5','item6')
tpl3 = tpl1 + tpl2
'''fam[0]= 'abba'
fam = tuple(fam)'''