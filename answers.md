# CMPS 2200 Assignment 3
## Answers

**Name:** Taylor Blumberg


Place all written answers from `assignment-03.md` here for easier grading.


**1: Searching Unsorted Lists**

- **1b.** Work and span of `isearch` implementation  

Since the lambda function I created is just constant time, same with returning something, the work and span of `isearch` is the same as the work and span of `iterate`, which is $W(n) \in O(n)$ and $S(n) \in O(n)$ because the work of `iterate` is the sum of the function at each step, and the function is constant, and we sum it for n items in the list. Since we cannot parallelize it, the span is the same (there is only one recursive call).


- **1d.** Work and span of `rsearch` implementation  

Following the similar logic to `isearch`, `rsearch` has the same work and span as `reduce` becuase the function we are passing in/create is a constant time function. The work for `reduce` is the same as `iterate`: $W(n) \in O(n)$, but the span is different. The Span is the max of an input to the function * lgn because it can be done in parallel. In this case, the max is just constant time, and so $S(n) \in O(\lg n)$.  

I used the slides to determine the above, but I got curious and solved the following recurrence:  
$W(n) = 2W(n/2) + O(1)$ and $S(n) = S(n/2) + O(1)$ [see picture uploaded]


- **1e.** Work and span of `rsearch` using `ureduce`  

Using `ureduce` is similar, but slightly different since we aren't splitting the list evenly but now into 1/3 and 2/3. The work will be the same becuase we are still using the same sized list and performing the same amount of work across all the items: $W(n) \in O(n)$. The Span, even though the max would be the 2/3 side, that work is still just O(1)*lgn, so the span is the same, actually: $S(n) \in O(\log n)$ (not lg because not splitting in half, but no matter the log base that's still in $O(\lg n)$ as with $O(\lg n) \in O(\log n)$).  

Same as before, used the slides to determine the above, but got curious and so I solved the recurrence.
W(n) = W(n/3) + W(2n/3) + O(1) [see picture uploaded]
and got:   
$S(n) \in O(log_{\frac{3}{2}} n)\in O(\log n)
$

**3: Parenthesis Matching**

- **3b.** Recurrences and Big-Oh solutions for `parens_match_iterative`  

$W(n) = W(\text{iterate}) + W(\text{parens update})$  
`parens_update`: $W(n) \in O(1)$ [constant time operations]  
`iterate`: $W(n) = W(n-1) + O(1)$
as determined before, `iterate`: W(n) = sum of function passed in and again it's constant time, so it's $W(n) \in O(n)$.

Therefore the recurrence for `parens_match_iterative` is:  
$W(n) = W(n-1) + O(1)  $  
$W(n) = O(1) + O(n) + O(1) + O(1)  $
Therefore, $W(n) \in O(n)$ for `parens_match_iterative`.  

Span: $S(n) \in O(n)$ because it just the same as `iterate` plus some constant time operations, which can be dropped since they're a lower order.
$S(n) = S(n-1) + O(1)$


- **3d.** Work and Span for `parens_match_scan`  
$W(n) = W(\text{list}) + W(\text{map}) + W(\text{scan}) + W(\text{reduce}) + O(1)$

W(`map`) = sum of work of f(x) and paren map is constant, so O(n)  
W(`scan`) = O(n) (slides)  
W(`reduce`) = O(n) (previously determined and slides because passing in a constant time function)  

$W(n) = O(n) + O(n) + O(n) + O(n) + O(1)  $
Therefore, the work of `parens_match_scan` is $W(n) \in O(n)$

Span: S(map) + S(scan) + S(reduce)  
S(`map`) = max of single problem, so O(1)  
S(`scan`) = O(lgn) (slides)  
S(`reduce`) = O(lgn) (slides and previously determined)  

Therefore, the span of `parens_match_scan` is $S(n) \in O(\lg n)$

- **3f.** Recurrences and Big-Oh solutions for `parens_match_dc_helper`  

$W(n) = 2W(n/2) + O(1)$  
$S(n) = S(n/2) + O(1)$

Therefore, the work of `parens_match_dc_helper` is $W(n) \in O(n)$.  
Therefore, the span of parens-`match_dc_helper` is $S(n) \in O(\lg n)$.  
This is confirmed by the same reccurences that I drew out on paper and uploaded for a previous problem.