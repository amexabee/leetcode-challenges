"""
function quickselect(A[ℓ . . . r] : array of integer, k : integer) : integer
begin
  if ℓ = r then return A[ℓ]
  else
    p := random(ℓ, r);
    m := partition(A[ℓ . . . r], p);
    k′ := (m − ℓ + 1);
    if k = k′ then return A[m]
    elsif k < k′ then return quickselect(A[ℓ . . . m − 1], k)
    else return quickselect(A[m + 1 . . . r], k − k′)
    endif
  endif
endfunction
"""

"""
helper function -- finding a median from a group of five
a b c d e
1. Compare a and b. Relabel them if necessary so that a <= b.
2. Compare c and d. Relabel them if necessary so that c <= d.
3. Compare c and a. Relabel them if necessary so that a <= c.
4. discard a and then

compare b and e
if e <= b,   
    compare c and e
    if e <= c compare c and b
        if b <= c the median is b (6 comparisons)
        else the median is c (6 comparisons)
   else compare d and e
        if e <= d   the median is e (6 comparisons)
        else d    the median is d (6 comparisons)
else compare b and c
    if b <= c compare c and e
        if c <= e the median is c (6 comparisons)
        else the median is e (6 comparisons)
    else compare b and d
        if d <= b the median is d (6 comparisons)
        else  the median is b (6 comparisons)
"""
