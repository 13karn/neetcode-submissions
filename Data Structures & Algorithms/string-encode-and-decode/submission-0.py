class Solution:

    def encode(self, strs: List[str]) -> str:
        scan=str()
        for i in strs:
            n= str(len(i))
            scan+= n+"#"+i
        return scan

    def decode(self, s: str) -> List[str]:
        scans=[]
        m= len(s)
        i=0
        while i < m:
            j = s.find('#',i)
            length= int(s[i:j])
            k= s[j+1:j+length+1]
            scans.append(k)
            i=j+1+length
        return scans