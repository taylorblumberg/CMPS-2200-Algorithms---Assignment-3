# assignment-03

# no other imports needed
from collections import defaultdict
import math
#

### PART 1: SEARCHING UNSORTED LISTS

# search an unordered list L for a key x using iterate
# return True or False
def isearch(L, x): #done
    found = lambda a,b: a or x==b
    return(iterate(found, False, L)) #x = 3; iterate(found, False, [1, 2, 3]) = iterate(found, False or 3==1 = False, [2, 3]) = iterate(found, False or 3== 2 = False) = iterate(found, False or 3==3 = True, []) = True
    #x = 4; iterate(found, False, [1, 2, 3]) = iterate(found, False or 4==1 = False, [2, 3]) = iterate(found, False or 4==2 = False) = iterate(found, False or 4==3 = False, []) = False

def iterate(f, x, a):
    # done. do not change me.
    if len(a) == 0:
        return x
    else:
        return iterate(f, f(x, a[0]), a[1:])

# search an unordered list L for a key x using reduce
# return True or False
def rsearch(L, x): #done
    found = lambda a,b: x==a or x==b or a is True or b is True
    return ureduce(found, False, L)
    #return reduce(found, False, L)

def reduce(f, id_, a):
    #print(a)
    # done. do not change me.
    if len(a) == 0:
        return id_
    elif len(a) == 1:
        return a[0]
    else:
        # can call these in parallel
        #print(reduce(f, id_, a[:len(a)//2]))
        #print(reduce(f, id_, a[len(a)//2:]))
        res = f(reduce(f, id_, a[:len(a)//2]),
                 reduce(f, id_, a[len(a)//2:]))
        #print(f"res={res} for reduce f={f}, id_={id_}, a={a}")
        return res

def ureduce(f, id_, a): #base case added
    if len(a) == 0:
        return id_
    elif len(a) == 1:
        return a[0]
    elif len(a) == 2:
        return f(a[0], a[1])
    else:
        # can call these in parallel
        res = f(ureduce(f, id_, a[:len(a)//3]),
                 ureduce(f, id_, a[len(a)//3:]))
        return res

    #ureduce(func, False, [1, 2, 3, 4, 5]) (looking for 3)
    #res = func(ureduce(func, False, [1]), ureduce(func, False, [2, 3, 4, 5]))
    #res = func(1, res=func(ureduce(func, False, [2]), ureduce(func, False, [3, 4, 5])))
    #res = func(1, res=func(2, res=func(ureduce(func, False, [3]), ureduce(func, False, [4, 5]))))
    ####res = func(1, res=func(2, res=func(3, res=func(ureduce(func, False, []), ureduce(func, False, [2, 3]))))) #this list will never be less than 2 if the lenghth = 5 so maximum recursion reached... need to add anohter base case
    #res = func(1, res=func(2, res=func(ureduce(func, False, [3]), ureduce(func, False, [4, 5]))))
    #res = func(1, res=func(2, res=func(3, 4==3 or 5==3 or 4 is True or 5 is True)))
    #res = func(1, res=func(2, res=func(3, False)))
    #res = func(1, res=func(2, 3==3 or False==3 or 3 is True or False is True))
    #res = func(1, res=func(2, True))
    #res = func(1, 2==3 or True==3 or True is True or 2 is True)
    #res = func(1, True)
    #res = 1==3 or True==3 or 1 is True or True is True
    #returns True


### PART 2: DOCUMENT INDEXING

def run_map_reduce(map_f, reduce_f, docs):
    # done. do not change me.
    """    
    The main map reduce logic.
    
    Params:
      map_f......the mapping function
      reduce_f...the reduce function
      docs.......list of input records
    """
    # 1. call map_f on each element of docs and flatten the results
    # e.g., [('i', 1), ('am', 1), ('sam', 1), ('i', 1), ('am', 1), ('sam', 1), ('is', 1), ('ham', 1)]
    pairs = flatten(list(map(map_f, docs)))
    # 2. group all pairs by by their key
    # e.g., [('am', [1, 1]), ('ham', [1]), ('i', [1, 1]), ('is', [1]), ('sam', [1, 1])]
    groups = collect(pairs)
    # 3. reduce each group to the final answer
    # e.g., [('am', 2), ('ham', 1), ('i', 2), ('is', 1), ('sam', 2)]
    return [reduce_f(g) for g in groups]

def doc_index_map(doc_tuple):
    """
    Params:
      doc_tuple....a tuple (docstring, docid)
    Returns:
      a list of tuples of form (word, docid), where token is a whitespace delimited element of this string.

    Note that the returned list can contain duplicates.
    E.g.
    >>> doc_index_map('document one is cool is it', 0)
    [('document', 0), ('one', 0), ('is', 0), ('cool', 0), ('is', 0), ('it', 1)]    
    """
    ### done. do not change me.
    doc, docid = doc_tuple[0], doc_tuple[1]
    return [(token, docid) for token in doc.split()]

def dedup(a, b): #done
    """
    Return a concatenation of two lists without any duplicates.
    Assume that input lists a and b already sorted and deduplicated.
    This should be done in _constant_ time (ignoring any time to create or concatenate lists).
    e.g.
    >>> dedup([1,2,3], [3,4,5])
    [1,2,3,4,5]
    """
    if isinstance(a, int):
        a = [a]
    if isinstance(b, int):
        b = [b]

    if len(a) == 0:
        return b
    if len(b) == 0:
        return a
    
    if a[-1] == b[0]:
        return a[0:-1] + b
    else:
        return a + b
    
def doc_index_reduce(group): #done
    """
    Fix this function to instead call the reduce and dedup functions
    to return the _unique_ list of document ids that this word appears in.
    
    Params:
      group...a tuple of the form (word, list_of_docids), indicating the docids containing this word, with duplicates.
    Returns:
      tuple of form (word, list_of_docids), where duplicate docids have been removed.
      
    >>> doc_index_reduce(['is', [0,0,1,2]])
    ('is', [0,1,2])
    """
    #use dedup and reduce
    #I originally had it in a single line (see commented line below the return statment)
    #but I feel like this is easier to read and is more straight foreward
    #and it shouldn't change the time complexity (I think)
    answer = reduce(dedup, [], group[1])
    if not isinstance(answer, list):
        answer = [answer]

    return (group[0], answer)
    #return (group[0], dedup([], reduce(dedup, [], group[1])))

def collect(pairs):
    """
    Implements the collect function (see text Vol II Ch2)
    >>> collect([('i', 1), ('am', 1), ('sam', 1), ('i', 1)])
    [('am', [1]), ('i', [1, 1]), ('sam', [1])]    
    """
    ### done
    result = defaultdict(list)
    for pair in sorted(pairs):
        result[pair[0]].append(pair[1])
    return list(result.items())

def plus(x, y):
    # done. do not change me.
    return x + y
    
def flatten(sequences):
    # done. do not change me.
    return iterate(plus, [], sequences)


### PART 3: PARENTHESES MATCHING

#### Iterative solution
def parens_match_iterative(mylist): #done
    """
    Implement the iterative solution to the parens matching problem.
    This function should call `iterate` using the `parens_update` function.
    
    Params:
      mylist...a list of strings
    Returns
      True if the parenthesis are matched, False otherwise
      
    e.g.,
    >>>parens_match_iterative(['(', 'a', ')'])
    True
    >>>parens_match_iterative(['('])
    False
    """
    ### TODO
    """
    open_vs_closed_count = 0

    for item in mylist:
        if item == "(":
            open_vs_closed_count += 1
        if item ==")":
            open_vs_closed_count -= 1
        if open_vs_closed_count < 0:
            return False

    if open_vs_closed_count != 0:
        return False
    else:
        return True
    """
    #now use iterate
    open_vs_closed_count = 0
    open_vs_closed_count = iterate(parens_update, open_vs_closed_count, mylist) 
    #print(open_vs_closed_count)
    if open_vs_closed_count is False:
        return False
    else:
        return open_vs_closed_count == 0

def parens_update(current_output, next_input): #done
    """
    This function will be passed to the `iterate` function to 
    solve the balanced parenthesis problem.
    
    Like all functions used by iterate, it takes in:
    current_output....the cumulative output thus far (e.g., the running sum when doing addition)
    next_input........the next value in the input
    
    Returns:
      the updated value of `current_output`
    """
    if current_output is False: #have to have bc False +1 = 1 and once it's false (aka the sum at some point was negative), we want to just ocntinue to return false because no matter what happens after it isn't a matched parenthesis
        return False
    
    if next_input == "(":
        current_output += 1
    if next_input ==")":
        current_output -= 1
    
    if current_output < 0:
        return False
    #print(current_output)
    return current_output


#### Scan solution
def parens_match_scan(mylist): #done
    """
    Implement a solution to the parens matching problem using `scan`.
    This function should make one call each to `scan`, `map`, and `reduce`
    
    Params:
      mylist...a list of strings
    Returns
      True if the parenthesis are matched, False otherwise
      
    e.g.,
    >>>parens_match_scan(['(', 'a', ')'])
    True
    >>>parens_match_scan(['('])
    False
    
    """
    #use scan, paren_map, and min_f
    #return scan(min_f, paren_map(mylist[0]), mylist)
    #mapped_list = [paren_map(x) for x in mylist] #call map
    mapped_list = list(map(paren_map, mylist)) #same thing as commented line above
    output = scan(plus, 0, mapped_list)

    #for val in output[0]:
    #    if val < 0:
    #        return False
    min_val_in_prefixes = reduce(min_f, 0, output[0])

    if min_val_in_prefixes < 0:
        return False
    
    return output[1] == 0
    
def scan(f, id_, a):
    """
    This is a horribly inefficient implementation of scan
    only to understand what it does.
    We saw a more efficient version in class. You can assume
    the more efficient version is used for analyzing work/span.
    """
    return (
            [reduce(f, id_, a[:i+1]) for i in range(len(a))],
             reduce(f, id_, a)
           )

def paren_map(x):
    """
    Returns 1 if input is '(', -1 if ')', 0 otherwise.
    This will be used by your `parens_match_scan` function.
    
    Params:
       x....an element of the input to the parens match problem (e.g., '(' or 'a')
       
    >>>paren_map('(')
    1
    >>>paren_map(')')
    -1
    >>>paren_map('a')
    0
    """
    if x == '(':
        return 1
    elif x == ')':
        return -1
    else:
        return 0

def min_f(x,y):
    """
    Returns the min of x and y. Useful for `parens_match_scan`.
    """
    if x < y:
        return x
    return y


#### Divide and conquer solution
def parens_match_dc(mylist):
    """
    Calls parens_match_dc_helper. If the result is (0,0),
    that means there are no unmatched parentheses, so the input is valid.
    
    Returns:
      True if parens_match_dc_helper returns (0,0); otherwise False
    """
    # done.
    n_unmatched_left, n_unmatched_right = parens_match_dc_helper(mylist)
    return n_unmatched_left==0 and n_unmatched_right==0

def parens_match_dc_helper(mylist): #done
    """
    Recursive, divide and conquer solution to the parens match problem.
    
    Returns:
      tuple (R, L), where R is the number of unmatched right parentheses, and
      L is the number of unmatched left parentheses. This output is used by 
      parens_match_dc to return the final True or False value
    """
    ###TODO
    #two recursive calls, need to merge them

    #base cases:
    if len(mylist) == 0:
        return (0, 0)
    if len(mylist) == 1:
        if mylist[0] == '(':
            return (0, 1)
        if mylist[0] == ')':
            return (1, 0)
        else:
            return (0, 0)

    left_side_of_list = parens_match_dc_helper(mylist[:(len(mylist)//2)]) # = (i, j) [')'*i, '('*j]
    right_side_of_list = parens_match_dc_helper(mylist[(len(mylist)//2):]) # = (k, l) [')'*k, '('Il]
    i = left_side_of_list[0]
    j = left_side_of_list[1]
    k = right_side_of_list[0]
    l = right_side_of_list[1]

    #cancels from the inside out
    if j == k:
        return (i, l)
    else:
        if j>=k: # )))*i (((*j )*k (*l
            return (i, (j-k) + l) #all of k cancels, so only i left
        else: #k > j )))*i (*j )))*k (*l
            return ((k-j) + i, l) #all of j cancels, so only l left

    #['(',')']
    #left_side_of_list = parens_match_dc_helper(['(']) = (0, 1)
    #right_side_of_list = parens_match_dc_helper([')']) = (1, 0)
    #i = 0
    #j = 1 #on the left side of the list, there is one "open" or "left" parenthesis
    #k = 1 #on the right side of the list, there is one "closed" or "right" parenthesis
    #l = 0

    #['(','(',')'')']
    #left_side_of_list = parens_match_dc_helper(['(', '(']) = left_side_2 = (0, 1), right_side_2 = (0, 1)
    #i = 0
    #j = 1 #on the left side of the list, there is one "open" or "left" or "(" parenthesis there is open stuff on the left side
    #k = 0 #on the right side of the list, there is one "closed" or "right" or ")" parenthesis
    #l = 1 #there is open stuff on the right side
    #returns: since j>=k: (0, 2)
    #left_side_of_list = (0, 2)

    #right_side_of_list = parens_match_dc_helper([')', ')']) = left_side_3 = (1, 0), right_side_3 = (1, 0)
    #i = 1
    #j = 0
    #k = 1
    #l = 0
    #since j < k: returns: (1-0+1, 0) = (2, 0)
    #right_side_of_list = (2,0)

    #i = 0
    #j = 2
    #k = 2
    #l = 0
    #returns since j >=k returns: (0, 2-2+0) = (0,0)
    #returns false




#below is all my personal testing/work


#print(rsearch([1, 2, 3], 3))
# = reduce(myFunc, False, [1, 2, 3])
# = res = myFunc(1, reduce(myFunc, False, [2, 3])) #so this is 3==1 or 3==true
#reduce(myFunc, False, [2, 3]) = myFunc(2, 3) this is true

#print(rsearch([1, 2, 3], 4))
# = reduce(myFunc, False, [1, 2, 3])
# = myFunc(1, reduce(myFunc, False, [2, 3])) = myFunc(1, myFunc(reduce(myFunc, False, [2]), reduce(myFunc, False, [3])))
#reduce(myFunc, False, [2]) == 2
#reduce(myFunc, False, [3]) == 3
#myFunc(reduce(myFunc, False, [2]), reduce(myFunc, False, [3])) = myFunc(2, 3) = 4==2 or 4==3 or 2==True or 3==True = false or false or false or false = flase
#myFunc(1, false) = 1==3 or false==3 or 1==true or false==true = false or true or false or false = false??
#so the one is why it's not working...

#print(isearch([1, 2, 3], 4))
#print(isearch([1, 3, 5, 2, 9, 7], 10))

#print(rsearch([1, 2, 3], 4))
#print(3==True)
#print(False==True)
#print(True==True)
#print(1==True) #this is the issue


#x = 3
#print(list(x))

#print(parens_match_iterative(['(']))
#print(parens_match_scan(['(','(','(',')',')',')'])) #should be: True
#print(parens_match_scan(['(', '(', ')'])) #should be: False
#print(parens_match_scan([')', '(', ')', '('])) #should be: False

#print(parens_match_iterative([')','(', ')']))
#print(False + 1)