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
