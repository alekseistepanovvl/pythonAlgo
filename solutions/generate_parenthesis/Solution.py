from typing import List


class Solution:
  def generateParenthesis(self, n: int) -> List[str]:
      res: List[str] = []
      def generate(s:str, l: int, r: int):
         if l==0 and r==0:
            res.append(s)
            return
         if l>0:
            generate(s+"(",l-1,r)
         if l<r:
            generate(s+")",l,r-1)
      generate("(",n-1,n)
      return res
