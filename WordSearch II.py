class TrieNode:
    def __init__(self):
        self.children={} #'''to save nodes here like parent node and child node architecture '''
        self.word=None
        # self.children=[None]*26
class Solution:
    def WordSearch(self,board:list[list[str]],words:list[str])->list[str]:
        root=self.BuildTrie(words) #entire root gonna be stored here that means entire Trie architecture gonna be store here
        result=[]
        for i in range(len(board)):
            for j in range(len(board[0])):

                self.Solve(board,root,i,j,len(board),len(board[0]),result)
        return result
    def Solve(self,board,root,i,j,row,col,result):
        if i <0 or i>=row or j<0 or j>=col:
            return
        character=board[i][j]
        if character not in root.children or board[i][j]=="$":
            return
        CurrentNode=root.children[character]
        if CurrentNode.word is not None:
            result.append(CurrentNode.word)
            CurrentNode.word=None
            
        board[i][j]="$"
        self.Solve(board,CurrentNode,i+1,j,row,col,result)
        self.Solve(board,CurrentNode,i-1,j,row,col,result)
        self.Solve(board,CurrentNode,i,j+1,row,col,result)
        self.Solve(board,CurrentNode,i,j-1,row,col,result)
        board[i][j]=character
    def BuildTrie(self,words):
        root=TrieNode()
        for w in words:
            temp=root
            for character in w:
                if character not in temp.children:
                    temp.children[character]=TrieNode()
                temp=temp.children[character]
            temp.word=w
        return root #returns the entire trie that means entire tree architecture of word present in the word list
s=Solution()
board = [["o","a","a","n"],
["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]
words = ["oath","pea","eat","rain"]

board2= [["a","b"],["c","d"]]
word2=["abcb"]
print(s.WordSearch(board2,word2))


[["o","a","a","n"]
,["e","t","a","e"]
,["i","h","k","r"]
,["i","f","l","v"]]