class Solution:

  def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
    conjunto1 = set(nums1)
    resultado = set()

    for x in nums2:
      if x in conjunto1:
        resultado.add(x)

    return list(resultado)
